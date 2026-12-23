import { fold, searchUnits, groupOffices } from "./search.js";

const TYPE_ORDER = ["ubnd", "hcc", "diem_tiep_nhan", "cong_an", "thue", "tram_y_te", "khac"];
const VERIFY = {
  checked: ["Đã đối chiếu", "", "Đã đối chiếu lại với nguồn hoặc xác nhận trực tiếp"],
  transcribed: ["Chép từ văn bản", "", "Chép từ nguồn, chưa có người thứ hai đối chiếu"],
  stale_suspected: ["Có thể đã cũ", "warn", "Có dấu hiệu đã thay đổi so với nguồn"],
};
const VERIFY_RANK = { checked: 0, transcribed: 1, stale_suspected: 2 };
const UNIT_TYPES = ["Phường", "Xã", "Đặc khu"];

let D = null;
const $ = (s) => document.querySelector(s);

function el(tag, attrs = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v == null || v === false) continue;
    if (k === "class") e.className = v;
    else e.setAttribute(k, v);
  }
  for (const k of kids.flat()) {
    if (k == null || k === false) continue;
    e.append(k instanceof Node ? k : document.createTextNode(String(k)));
  }
  return e;
}

function safeUrl(u) {
  try {
    const x = new URL(u);
    return x.protocol === "https:" || x.protocol === "http:" ? x.href : null;
  } catch { return null; }
}

async function load() {
  const res = await fetch("site-data.json", { cache: "no-cache" });
  if (!res.ok) throw new Error("HTTP " + res.status);
  D = await res.json();
  D.pByCode = new Map(D.provinces.map((p) => [p.code, p]));
  D.cByCode = new Map(D.communes.map((c) => [c.code, c]));
  D.cByProv = new Map();
  for (const c of D.communes) {
    if (!D.cByProv.has(c.p)) D.cByProv.set(c.p, []);
    D.cByProv.get(c.p).push(c);
  }
  for (const list of D.cByProv.values()) list.sort((a, b) => a.name.localeCompare(b.name, "vi"));
  D.oByUnit = new Map();
  D.oByProv = new Map();
  for (const o of D.offices) {
    if (o.level === "xa") push(D.oByUnit, o.unit_code, o);
    else push(D.oByProv, o.province_code, o);
  }
  $("#updated").textContent = "Cập nhật dữ liệu: " + fmtDate(D.generated);
}
function push(m, k, v) { if (!m.has(k)) m.set(k, []); m.get(k).push(v); }
function fmtDate(s) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
  return m ? `${m[3]}/${m[2]}/${m[1]}` : (s || "");
}

function route() {
  // Đường dẫn dạng #01 (tỉnh) và #01-00004 (xã): chỉ chữ, số, gạch ngang.
  const parts = location.hash.replace(/^#/, "").split("-").filter(Boolean);
  const view = $("#view");
  view.replaceChildren();
  if (parts.length === 0) return home(view);
  const p = D.pByCode.get(parts[0]);
  if (!p) return notFound(view);
  if (parts.length === 1) return province(view, p);
  const c = D.cByCode.get(parts[1]);
  if (!c || c.p !== p.code) return notFound(view);
  commune(view, p, c);
  window.scrollTo(0, 0);
}

function crumbs(...items) {
  const nav = $("#crumbs");
  nav.replaceChildren();
  items.forEach((it, i) => {
    if (i) nav.append(" › ");
    nav.append(it.href ? el("a", { href: it.href }, it.label) : el("span", {}, it.label));
  });
}

function home(view) {
  crumbs({ label: "Toàn quốc" });
  document.title = "Cơ sở dữ liệu hành chính Việt Nam";
  const nCity = D.provinces.filter((p) => p.type === "Thành phố").length;
  view.append(
    el("h1", {}, `${D.provinces.length} tỉnh, thành phố`),
    el("p", { class: "lead" },
      `${D.provinces.length - nCity} tỉnh và ${nCity} thành phố, gồm ${D.communes.length.toLocaleString("vi-VN")} xã, phường, đặc khu. Chọn một tỉnh để xem danh sách.`),
  );
  const ul = el("ul", { class: "grid" });
  const sorted = [...D.provinces].sort((a, b) => a.name.localeCompare(b.name, "vi"));
  for (const p of sorted) {
    const n = (D.cByProv.get(p.code) || []).length;
    const has = countProvOffices(p.code) > 0;
    ul.append(el("li", {}, el("a", { href: `#${p.code}`, class: has ? "has" : null },
      p.full,
      el("small", {}, `${n} đơn vị · mã ${p.code}`))));
  }
  view.append(ul);
  const zones = D.communes.filter((c) => c.island).sort((a, b) => a.name.localeCompare(b.name, "vi"));
  if (zones.length) {
    const nZone = zones.filter((c) => c.type === "Đặc khu").length;
    view.append(el("h2", {}, `${zones.length} đơn vị ở hải đảo`),
      el("p", { class: "lead" }, `${nZone} đặc khu và ${zones.length - nZone} xã, theo Công văn 10996/BNV-CQĐP của Bộ Nội vụ.`));
    const zl = el("ul", { class: "grid" });
    for (const c of zones) {
      const p = D.pByCode.get(c.p);
      zl.append(el("li", {}, el("a", { href: `#${c.p}-${c.code}` }, c.full, el("small", {}, `${p ? p.full : ""} · mã ${c.code}`))));
    }
    view.append(zl);
  }
}

function countProvOffices(code) {
  let n = (D.oByProv.get(code) || []).length;
  for (const c of D.cByProv.get(code) || []) n += (D.oByUnit.get(c.code) || []).length;
  return n;
}

function province(view, p) {
  crumbs({ label: "Toàn quốc", href: "#" }, { label: p.full });
  document.title = p.full + " · Cơ sở dữ liệu hành chính Việt Nam";
  const list = D.cByProv.get(p.code) || [];
  const counts = {};
  for (const c of list) counts[c.type] = (counts[c.type] || 0) + 1;
  const parts = UNIT_TYPES.filter((k) => counts[k]).map((k) => `${counts[k]} ${k.toLowerCase()}`);
  const withData = list.filter((c) => D.oByUnit.has(c.code)).length;
  view.append(
    el("h1", {}, p.full),
    el("p", { class: "lead" }, `Mã ${p.code} · ${list.length} đơn vị cấp xã (${parts.join(", ")}) · ${withData} đơn vị đã có địa chỉ cơ quan.`),
  );
  const provOffices = D.oByProv.get(p.code) || [];
  if (provOffices.length) {
    view.append(el("h2", {}, "Cơ quan cấp tỉnh"));
    for (const o of groupOffices(provOffices, TYPE_ORDER)) view.append(officeCard(o));
  }
  view.append(el("h2", {}, "Xã, phường, đặc khu"));
  const filter = el("input", { type: "search", class: "filter", placeholder: "Lọc trong tỉnh này", "aria-label": "Lọc xã, phường" });
  const ul = el("ul", { class: "grid" });
  const draw = () => {
    const q = fold(filter.value);
    ul.replaceChildren();
    for (const c of list) {
      if (q && !fold(c.full).includes(q) && c.code !== q) continue;
      ul.append(el("li", {}, el("a", { href: `#${p.code}-${c.code}`, class: D.oByUnit.has(c.code) ? "has" : null },
        c.full,
        el("small", {}, `mã ${c.code}${c.island ? " · hải đảo" : ""}`))));
    }
    if (!ul.children.length) ul.append(el("li", { class: "muted" }, "Không có đơn vị nào khớp."));
  };
  filter.addEventListener("input", draw);
  view.append(filter, ul);
  draw();
}

function commune(view, p, c) {
  crumbs({ label: "Toàn quốc", href: "#" }, { label: p.full, href: `#${p.code}` }, { label: c.full });
  document.title = `${c.full}, ${p.full} · Cơ sở dữ liệu hành chính Việt Nam`;
  view.append(
    el("h1", {}, c.full),
    el("p", { class: "lead" }, `${c.type} thuộc ${p.full}${c.island ? ", ở hải đảo" : ""} · mã đơn vị ${c.code}${c.postal ? ` · mã bưu chính ${c.postal}` : ""}`),
  );
  const offices = D.oByUnit.get(c.code) || [];
  if (!offices.length) {
    view.append(el("div", { class: "empty" }, "Chưa có dữ liệu cơ quan cho đơn vị này."));
  } else {
    for (const o of groupOffices(offices, TYPE_ORDER)) view.append(officeCard(o));
  }
  const provOffices = D.oByProv.get(p.code) || [];
  if (provOffices.length) {
    view.append(el("h2", {}, "Cơ quan cấp tỉnh"));
    for (const o of groupOffices(provOffices, TYPE_ORDER)) view.append(officeCard(o));
  }
}

function officeCard(o) {
  const typeName = D.office_types[o.office_type] || o.office_type;
  const prov = Object.values(o.provenance || {});
  const worst = prov.map((x) => x.verification).sort((a, b) => (VERIFY_RANK[b] ?? 3) - (VERIFY_RANK[a] ?? 3))[0];
  const v = VERIFY[worst] || [worst || "Chưa rõ", "warn", ""];
  const checked = prov.map((x) => x.checked_date).filter(Boolean).sort().pop();
  const dl = el("dl");
  const row = (k, ...val) => dl.append(el("dt", {}, k), el("dd", {}, ...val));
  if (o.address) row("Địa chỉ", o.address_full || o.address);
  if (o.latitude && o.longitude) {
    const q = `${o.latitude},${o.longitude}`;
    row("Bản đồ", el("a", { href: `https://www.openstreetmap.org/?mlat=${o.latitude}&mlon=${o.longitude}#map=17/${o.latitude}/${o.longitude}`, rel: "noopener" }, q));
  }
  if (o.phone) row("Điện thoại", ...o.phone.split(/\s*[;,]\s*/).flatMap((ph, i) => [i ? ", " : null, el("a", { href: "tel:" + ph.replace(/[^\d+]/g, "") }, ph)]));
  if (o.email) row("Email", el("a", { href: "mailto:" + o.email }, o.email));
  for (const [k, label] of [["website", "Trang web"], ["facebook", "Facebook"], ["zalo", "Zalo"]]) {
    const u = o[k] && safeUrl(o[k]);
    if (u) row(label, el("a", { href: u, rel: "noopener nofollow" }, o[k]));
  }
  if (o.working_hours) row("Giờ làm việc", o.working_hours);
  if (o.reception_schedule) row("Tiếp công dân", o.reception_schedule);
  if (o.notes) row("Ghi chú", o.notes);
  if (!dl.children.length) row("Thông tin", "Chưa có");

  const src = el("div", { class: "src" });
  const ids = [...new Set(sourceIds(o))];
  ids.forEach((sid, i) => {
    const s = D.sources[sid];
    if (i) src.append(" · ");
    if (!s) { src.append(sid); return; }
    const label = [s.doc_number, s.issuer].filter(Boolean).join(", ") || s.title || sid;
    const u = s.url && safeUrl(s.url);
    src.append("Nguồn: ", u ? el("a", { href: u, rel: "noopener nofollow" }, label) : label);
  });
  if (checked) src.append(` · cập nhật ngày ${fmtDate(checked)}`);

  return el("article", { class: "card" },
    el("h3", {}, o.name || typeName, el("span", { class: "badge " + v[1], title: v[2] || null }, v[0])),
    o.name ? el("div", { class: "kind" }, typeName) : null,
    dl, src);
}

function sourceIds(o) {
  const out = [];
  if (o.provenance) for (const p of Object.values(o.provenance)) if (p && p.source_id) out.push(p.source_id);
  return out.filter(Boolean);
}

function notFound(view) {
  crumbs({ label: "Toàn quốc", href: "#" });
  view.append(el("p", {}, "Không tìm thấy đơn vị này. ", el("a", { href: "#" }, "Về trang đầu")));
}

function setupSearch() {
  const q = $("#q"), box = $("#results");
  const close = () => { box.hidden = true; box.replaceChildren(); };
  q.addEventListener("input", () => {
    const hits = searchUnits(q.value, D.provinces, D.communes, 30);
    box.replaceChildren();
    if (!q.value.trim()) return close();
    if (!hits.length) box.append(el("li", {}, el("a", { tabindex: "-1" }, "Không tìm thấy kết quả")));
    for (const h of hits) {
      const href = h.kind === "province" ? `#${h.item.code}` : `#${h.item.p}-${h.item.code}`;
      const sub = h.kind === "province" ? `mã ${h.item.code}` : `${h.province ? h.province.full : ""} · mã ${h.item.code}`;
      box.append(el("li", {}, el("a", { href }, h.item.full, " ", el("small", {}, sub))));
    }
    box.hidden = false;
  });
  q.addEventListener("keydown", (e) => {
    if (e.key === "Enter") { const a = box.querySelector("a[href]"); if (a) { location.hash = a.getAttribute("href"); q.value = ""; close(); } }
    if (e.key === "Escape") close();
  });
  box.addEventListener("click", (e) => { if (e.target.closest("a[href]")) { q.value = ""; close(); } });
  document.addEventListener("click", (e) => { if (!e.target.closest(".searchbox")) close(); });
}

load().then(() => { setupSearch(); window.addEventListener("hashchange", route); route(); })
  .catch((err) => { $("#view").replaceChildren(el("p", {}, "Không tải được dữ liệu (" + err.message + "). Hãy tải lại trang.")); });
