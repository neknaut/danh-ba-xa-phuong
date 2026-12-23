// Hàm thuần, dùng chung cho trang và kiểm thử (node).
export function fold(s) {
  return (s || "")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/đ/g, "d")
    .replace(/Đ/g, "D")
    .toLowerCase()
    .replace(/\s+/g, " ")
    .trim();
}

// Tìm theo tên (có hoặc không dấu) hoặc mã. Kết quả khớp đầu tên được xếp trước.
export function searchUnits(query, provinces, communes, limit = 30) {
  const q = fold(query);
  if (!q) return [];
  const byCode = new Map(provinces.map((p) => [p.code, p]));
  const out = [];
  for (const p of provinces) {
    const s = score(q, p.code, p.name, p.full);
    if (s) out.push({ kind: "province", score: s + 1 + exact(query, p), item: p });
  }
  for (const c of communes) {
    const s = score(q, c.code, c.name, c.full);
    if (s) out.push({ kind: "commune", score: s + exact(query, c), item: c, province: byCode.get(c.p) });
  }
  out.sort((a, b) => b.score - a.score || a.item.name.localeCompare(b.item.name, "vi"));
  return out.slice(0, limit);
}

// Người gõ có dấu: ưu tiên tên khớp đúng dấu.
function exact(query, u) {
  const q = query.normalize("NFC").toLowerCase().trim();
  return q && u.full.normalize("NFC").toLowerCase().includes(q) ? 5 : 0;
}

function score(q, code, name, full) {
  if (code === q) return 100;
  const n = fold(name);
  const f = fold(full);
  if (n === q || f === q) return 90;
  if (n.startsWith(q) || f.startsWith(q)) return 70;
  if (n.includes(q) || f.includes(q)) return 40;
  return 0;
}

export function groupOffices(offices, typeOrder) {
  const order = new Map(typeOrder.map((t, i) => [t, i]));
  return [...offices].sort(
    (a, b) => (order.get(a.office_type) ?? 99) - (order.get(b.office_type) ?? 99) ||
      a.office_id.localeCompare(b.office_id)
  );
}
