import { fold, searchUnits, groupOffices } from "./search.js";

const TYPE_ORDER = ["ubnd", "hcc", "diem_tiep_nhan", "cong_an", "thue", "tram_y_te", "khac"];
// Tên ngắn cho thẻ cơ quan và nhãn trong danh sách xã
const SHORT = {
  ubnd: ["Uỷ ban nhân dân", "UBND"],
  hcc: ["Trung tâm phục vụ hành chính công", "HCC"],
  diem_tiep_nhan: ["Điểm tiếp nhận hồ sơ", "Điểm TN"],
  cong_an: ["Công an", "CA"],
  thue: ["Cơ quan thuế", "Thuế"],
  tram_y_te: ["Trạm y tế", "Y tế"],
  khac: ["Cơ quan khác", "Khác"],
};
const TAG_TYPES = ["ubnd", "hcc", "cong_an"];
const VERIFY = {
  checked: ["Đã đối chiếu", "ok", "Đã đối chiếu lại với nguồn hoặc xác nhận trực tiếp"],
  transcribed: ["Chép từ nguồn", "", "Chép từ nguồn, chưa có người thứ hai đối chiếu"],
  stale_suspected: ["Có thể đã cũ", "warn", "Có dấu hiệu đã thay đổi so với nguồn"],
};
const VERIFY_RANK = { checked: 0, transcribed: 1, stale_suspected: 2 };
const UNIT_TYPES = ["Phường", "Xã", "Đặc khu"];
const ISSUE_URL = "https://github.com/neknaut/vietnam-administrative-database/issues/new?template=them-co-quan.yml";

let D = null;
const $ = (s) => document.querySelector(s);
const nf = (n) => n.toLocaleString("vi-VN");

function el(tag, attrs = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v == null || v === false) continue;
    if (k === "class") e.className = v;
    else if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
    else e.setAttribute(k, v === true ? "" : v);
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
  for (const c of D.communes) push(D.cByProv, c.p, c);
  for (const list of D.cByProv.values()) list.sort((a, b) => a.name.localeCompare(b.name, "vi"));
  D.oByUnit = new Map();
  D.oByProv = new Map();
  for (const o of D.offices) {
    if (o.level === "xa") push(D.oByUnit, o.unit_code, o);
    else push(D.oByProv, o.province_code, o);
  }
  $("#updated").textContent = "Cập nhật " + fmtDate(D.generated);
}
function push(m, k, v) { if (!m.has(k)) m.set(k, []); m.get(k).push(v); }
function fmtDate(s) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
  return m ? `${m[3]}/${m[2]}/${m[1]}` : (s || "");
}
function typesOf(unitCode) { return new Set((D.oByUnit.get(unitCode) || []).map((o) => o.office_type)); }

function route() {
  // Đường dẫn dạng #01 (tỉnh), #01/tinh (cơ quan cấp tỉnh) và #01-00004 (xã).
  const raw = location.hash.replace(/^#/, "");
  const [path, tab] = raw.split("/");
  const parts = path.split("-").filter(Boolean);
  const view = $("#view");
  view.replaceChildren();
  window.scrollTo(0, 0);
  if (parts.length === 0) return home(view);
  const p = D.pByCode.get(parts[0]);
  if (!p) return notFound(view);
  if (parts.length === 1) return province(view, p, tab === "tinh" ? "tinh" : "xa");
  const c = D.cByCode.get(parts[1]);
  if (!c || c.p !== p.code) return notFound(view);
  commune(view, p, c);
}

function crumbs(...items) {
  const nav = $("#crumbs");
  nav.replaceChildren();
  nav.hidden = items.length < 2;
  items.forEach((it, i) => {
    if (i) nav.append(el("span", { class: "sep", "aria-hidden": "true" }, "/"));
    nav.append(it.href ? el("a", { href: it.href }, it.label) : el("span", { "aria-current": "page" }, it.label));
  });
}

/* ---------- Trang đầu ---------- */

function home(view) {
  crumbs({ label: "Toàn quốc" });
  document.title = "Tra cứu xã, phường và trụ sở cơ quan · Cơ sở dữ liệu hành chính Việt Nam";
  const nCity = D.provinces.filter((p) => p.type === "Thành phố").length;
  const withData = D.communes.filter((c) => D.oByUnit.has(c.code)).length;
  view.append(
    el("section", { class: "hero" },
      el("h1", {}, "Tra cứu xã, phường và trụ sở cơ quan"),
      el("p", { class: "lead" }, "Theo địa giới 2 cấp từ 1/7/2025. Mỗi địa chỉ đều ghi nguồn văn bản hoặc trang chính thức."),
      el("ul", { class: "stats" },
        stat(D.provinces.length, `tỉnh, thành phố (${nCity} thành phố)`),
        stat(D.communes.length, "xã, phường, đặc khu"),
        stat(withData, "xã đã có địa chỉ cơ quan"),
        stat(D.offices.length, "cơ quan"))),
  );
  const sorted = [...D.provinces].sort((a, b) => a.name.localeCompare(b.name, "vi"));
  const ul = el("ul", { class: "plist" });
  for (const p of sorted) {
    const list = D.cByProv.get(p.code) || [];
    const done = list.filter((c) => D.oByUnit.has(c.code)).length;
    const pct = list.length ? Math.round((100 * done) / list.length) : 0;
    ul.append(el("li", {}, el("a", { href: `#${p.code}` },
      el("span", { class: "pname" }, p.name, el("small", {}, p.type === "Thành phố" ? " · thành phố" : "")),
      el("span", { class: "pmeta" }, `${list.length} đơn vị`),
      el("span", { class: "meter", title: `${done}/${list.length} xã đã có địa chỉ cơ quan`, "aria-label": `${pct}% xã đã có địa chỉ cơ quan` },
        el("span", { style: `width:${pct}%` })))));
  }
  view.append(el("h2", { class: "section" }, "Chọn tỉnh, thành phố"),
    el("p", { class: "hint" }, "Thanh màu cho biết tỉnh đã có địa chỉ cơ quan ở bao nhiêu phần xã, phường."), ul);

  const zones = D.communes.filter((c) => c.island).sort((a, b) => a.name.localeCompare(b.name, "vi"));
  if (zones.length) {
    const zl = el("ul", { class: "rows" });
    for (const c of zones) zl.append(unitRow(c, D.pByCode.get(c.p)));
    view.append(el("details", { class: "more" },
      el("summary", {}, `${zones.length} đơn vị ở hải đảo`),
      el("p", { class: "hint" }, "Theo Công văn 10996/BNV-CQĐP của Bộ Nội vụ."), zl));
  }
}
function stat(n, label) { return el("li", {}, el("strong", {}, nf(n)), el("span", {}, label)); }

/* ---------- Trang tỉnh ---------- */

function province(view, p, tab) {
  crumbs({ label: "Toàn quốc", href: "#" }, { label: p.full });
  document.title = p.full + " · Cơ sở dữ liệu hành chính Việt Nam";
  const list = D.cByProv.get(p.code) || [];
  const counts = {};
  for (const c of list) counts[c.type] = (counts[c.type] || 0) + 1;
  const provOffices = D.oByProv.get(p.code) || [];
  const withData = list.filter((c) => D.oByUnit.has(c.code)).length;

  view.append(
    el("h1", {}, p.full),
    el("ul", { class: "facts" },
      el("li", {}, "Mã ", el("b", {}, p.code)),
      ...UNIT_TYPES.filter((k) => counts[k]).map((k) => el("li", {}, el("b", {}, counts[k]), " " + k.toLowerCase())),
      el("li", {}, el("b", {}, withData), `/${list.length} xã có địa chỉ cơ quan`)),
  );

  const tabs = el("div", { class: "tabs", role: "tablist" },
    el("a", { role: "tab", href: `#${p.code}`, "aria-selected": String(tab === "xa") }, `Xã, phường (${list.length})`),
    el("a", { role: "tab", href: `#${p.code}/tinh`, "aria-selected": String(tab === "tinh") }, `Cơ quan cấp tỉnh (${groupOffices(provOffices, TYPE_ORDER).length})`));
  view.append(tabs);

  if (tab === "tinh") {
    if (!provOffices.length) view.append(empty("Chưa có địa chỉ cơ quan cấp tỉnh."));
    for (const o of groupOffices(provOffices, TYPE_ORDER)) view.append(officeCard(o));
    return;
  }

  const input = el("input", { type: "search", class: "filter", placeholder: `Lọc ${list.length} xã, phường…`, "aria-label": "Lọc xã, phường" });
  let kind = "";
  const chips = el("div", { class: "chips", role: "group", "aria-label": "Loại đơn vị" });
  const chip = (value, label) => el("button", {
    type: "button", "aria-pressed": String(kind === value),
    onclick: (e) => { kind = value; for (const b of chips.children) b.setAttribute("aria-pressed", String(b === e.currentTarget)); draw(); },
  }, label);
  chips.append(chip("", "Tất cả"), ...UNIT_TYPES.filter((k) => counts[k]).map((k) => chip(k, k)), chip("nodata", "Chưa có dữ liệu"));
  const ul = el("ul", { class: "rows" });
  const count = el("p", { class: "hint", "aria-live": "polite" });
  const draw = () => {
    const q = fold(input.value);
    ul.replaceChildren();
    let n = 0;
    for (const c of list) {
      if (kind === "nodata" ? D.oByUnit.has(c.code) : kind && c.type !== kind) continue;
      if (q && !fold(c.full).includes(q) && c.code !== q) continue;
      ul.append(unitRow(c)); n++;
    }
    count.textContent = n === list.length ? "" : `${n} kết quả`;
    if (!n) ul.append(el("li", { class: "none" }, "Không có đơn vị nào khớp."));
  };
  input.addEventListener("input", draw);
  view.append(el("div", { class: "toolbar" }, input, chips), count, ul);
  draw();
}

function unitRow(c, prov) {
  const t = typesOf(c.code);
  return el("li", {}, el("a", { href: `#${c.p}-${c.code}` },
    el("span", { class: "uname" }, c.full, prov ? el("small", {}, " · " + prov.full) : null),
    el("span", { class: "tags" },
      t.size ? TAG_TYPES.filter((k) => t.has(k)).map((k) => el("span", { class: "tag", title: SHORT[k][0] }, SHORT[k][1]))
        : el("span", { class: "tag none" }, "chưa có"))));
}

/* ---------- Trang xã ---------- */

function commune(view, p, c) {
  crumbs({ label: "Toàn quốc", href: "#" }, { label: p.full, href: `#${p.code}` }, { label: c.full });
  document.title = `${c.full}, ${p.full} · Cơ sở dữ liệu hành chính Việt Nam`;
  view.append(
    el("h1", {}, c.full),
    el("ul", { class: "facts" },
      el("li", {}, el("a", { href: `#${p.code}` }, p.full)),
      el("li", {}, "Mã ", el("b", {}, c.code)),
      c.postal ? el("li", {}, "Mã bưu chính ", el("b", {}, c.postal)) : null,
      c.island ? el("li", {}, "Hải đảo") : null),
  );
  const offices = groupOffices(D.oByUnit.get(c.code) || [], TYPE_ORDER);
  if (!offices.length) {
    view.append(empty("Chưa có địa chỉ cơ quan cho đơn vị này.", true));
  } else {
    const missing = TAG_TYPES.filter((k) => !offices.some((o) => o.office_type === k));
    for (const o of offices) view.append(officeCard(o));
    if (missing.length) view.append(el("p", { class: "hint" },
      `Chưa có: ${missing.map((k) => SHORT[k][0].toLowerCase()).join(", ")}. `,
      el("a", { href: ISSUE_URL, rel: "noopener" }, "Báo địa chỉ có nguồn")));
  }
  const provOffices = groupOffices(D.oByProv.get(p.code) || [], TYPE_ORDER);
  if (provOffices.length) {
    view.append(el("details", { class: "more" },
      el("summary", {}, `Cơ quan cấp tỉnh (${provOffices.length})`),
      ...provOffices.map(officeCard)));
  }
}

function officeCard(o) {
  const typeName = (SHORT[o.office_type] || [D.office_types[o.office_type] || o.office_type])[0];
  const prov = Object.values(o.provenance || {});
  const worst = prov.map((x) => x.verification).sort((a, b) => (VERIFY_RANK[b] ?? 3) - (VERIFY_RANK[a] ?? 3))[0];
  const v = VERIFY[worst] || [worst || "Chưa rõ", "warn", ""];
  const checked = prov.map((x) => x.checked_date).filter(Boolean).sort().pop();
  const addr = o.address_full || o.address;

  const actions = el("div", { class: "actions" });
  const phones = (o.phone || "").split(/\s*[;,]\s*/).filter(Boolean);
  for (const ph of phones) actions.append(el("a", { class: "btn primary", href: "tel:" + ph.replace(/[^\d+]/g, "") }, "Gọi " + ph));
  if (addr) {
    const q = o.latitude && o.longitude ? `${o.latitude},${o.longitude}` : addr;
    actions.append(el("a", { class: "btn", href: "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent(q), target: "_blank", rel: "noopener" }, "Chỉ đường"));
  }
  const web = o.website && safeUrl(o.website);
  if (web) actions.append(el("a", { class: "btn", href: web, target: "_blank", rel: "noopener nofollow" }, "Trang web"));

  const dl = el("dl");
  const row = (k, ...val) => dl.append(el("dt", {}, k), el("dd", {}, ...val));
  if (o.email) row("Email", el("a", { href: "mailto:" + o.email }, o.email));
  for (const [k, label] of [["facebook", "Facebook"], ["zalo", "Zalo"]]) {
    const u = o[k] && safeUrl(o[k]);
    if (u) row(label, el("a", { href: u, rel: "noopener nofollow" }, o[k]));
  }
  if (o.working_hours) row("Giờ làm việc", o.working_hours);
  if (o.reception_schedule) row("Tiếp công dân", o.reception_schedule);
  if (o.notes) row("Ghi chú", o.notes);

  const src = el("details", { class: "src" }, el("summary", {}, "Nguồn", checked ? ` · đối chiếu ${fmtDate(checked)}` : ""));
  for (const sid of new Set(prov.map((x) => x.source_id).filter(Boolean))) {
    const s = D.sources[sid];
    const label = s ? ([s.doc_number, s.issuer].filter(Boolean).join(", ") || s.title || sid) : sid;
    const u = s && s.url && safeUrl(s.url);
    src.append(el("p", {}, u ? el("a", { href: u, target: "_blank", rel: "noopener nofollow" }, label) : label,
      s && s.title && s.doc_number ? el("small", {}, " — " + s.title) : null));
  }

  return el("article", { class: "card" },
    el("header", {},
      el("h3", {}, o.name || typeName),
      el("span", { class: "badge " + v[1], title: v[2] || null }, v[0])),
    o.name && o.name !== typeName ? el("div", { class: "kind" }, typeName) : null,
    addr ? el("p", { class: "addr" }, addr) : el("p", { class: "addr muted" }, "Chưa có địa chỉ"),
    actions.children.length ? actions : null,
    dl.children.length ? dl : null,
    src);
}

function empty(text, cta) {
  return el("div", { class: "empty" }, el("p", {}, text),
    cta ? el("p", {}, "Biết văn bản hoặc trang chính thức ghi địa chỉ? ", el("a", { href: ISSUE_URL, rel: "noopener" }, "Báo cho dự án")) : null);
}

function notFound(view) {
  crumbs({ label: "Toàn quốc", href: "#" }, { label: "Không tìm thấy" });
  view.append(empty("Không tìm thấy đơn vị này."), el("p", {}, el("a", { href: "#" }, "Về trang đầu")));
}

/* ---------- Tìm kiếm ---------- */

function setupSearch() {
  const q = $("#q"), box = $("#results");
  let active = -1;
  const links = () => [...box.querySelectorAll("a[href]")];
  const close = () => { box.hidden = true; box.replaceChildren(); active = -1; q.setAttribute("aria-expanded", "false"); };
  const mark = (i) => {
    const ls = links();
    if (!ls.length) return;
    active = (i + ls.length) % ls.length;
    ls.forEach((a, k) => a.setAttribute("aria-selected", String(k === active)));
    ls[active].scrollIntoView({ block: "nearest" });
  };
  q.addEventListener("input", () => {
    if (!q.value.trim()) return close();
    const hits = searchUnits(q.value, D.provinces, D.communes, 20);
    box.replaceChildren();
    active = -1;
    if (!hits.length) box.append(el("li", { class: "none" }, "Không tìm thấy kết quả"));
    for (const h of hits) {
      const isP = h.kind === "province";
      const href = isP ? `#${h.item.code}` : `#${h.item.p}-${h.item.code}`;
      const sub = isP ? "Tỉnh, thành phố" : (h.province ? h.province.full : "");
      box.append(el("li", { role: "option" }, el("a", { href, tabindex: "-1" },
        el("span", {}, h.item.full), el("small", {}, sub))));
    }
    box.hidden = false;
    q.setAttribute("aria-expanded", "true");
  });
  q.addEventListener("keydown", (e) => {
    if (e.key === "ArrowDown") { e.preventDefault(); mark(active + 1); }
    else if (e.key === "ArrowUp") { e.preventDefault(); mark(active - 1); }
    else if (e.key === "Enter") {
      const a = links()[active < 0 ? 0 : active];
      if (a) { location.hash = a.getAttribute("href"); q.value = ""; close(); q.blur(); }
    } else if (e.key === "Escape") close();
  });
  box.addEventListener("click", (e) => { if (e.target.closest("a[href]")) { q.value = ""; close(); } });
  document.addEventListener("click", (e) => { if (!e.target.closest(".searchbox")) close(); });
  document.addEventListener("keydown", (e) => {
    if (e.key === "/" && document.activeElement !== q && !/input|textarea/i.test(document.activeElement.tagName)) { e.preventDefault(); q.focus(); }
  });
}

load().then(() => { setupSearch(); window.addEventListener("hashchange", route); route(); })
  .catch((err) => { $("#view").replaceChildren(el("p", {}, "Không tải được dữ liệu (" + err.message + "). Hãy tải lại trang.")); });
