import { fold } from "./search.js";

const base = "api/v1/";
async function get(path) {
  const response = await fetch(base + path);
  if (!response.ok) throw Error(response.status);
  return response.json();
}

const pages = {
  thon: "Tìm thôn, tổ dân phố", lichsu: "Địa danh cũ", bando: "Bản đồ",
  chatluong: "Chất lượng dữ liệu", api: "API mở", downloads: "Tải dữ liệu toàn quốc"
};

export function explore(view, path, data, el) {
  const [key, code] = path.split("/");
  if (!Object.hasOwn(pages, key)) return false;
  document.querySelector("#crumbs").hidden = true;
  document.title = pages[key] + " · VietAdminData";
  const panel = el("section", {class:"explorer"}, el("h1", {}, pages[key]));
  view.append(panel);
  const link = (href, title) => el("a", {href}, title);
  const note = text => el("p", {class:"muted"}, text);
  const result = (href, title, detail) => el("a", {href, class:"hit"},
    el("b", {}, title), el("span", {}, detail));
  const select = el("select", {"aria-label":"Tỉnh, thành phố"},
    el("option", {value:""}, "Toàn quốc"),
    data.provinces.map(p => el("option", {value:p.code}, p.full)));
  if (data.pByCode.has(code)) select.value = code;
  const body = el("div", {}, note("Đang tải…"));
  panel.append(body);

  async function render() {
    if (key === "downloads") {
      const res = await fetch("downloads/downloads.json");
      if (!res.ok) throw Error(res.status);
      const files = await res.json();
      const titles = {excel:"Excel",sqlite:"SQLite",postgresql:"PostgreSQL",mysql:"MySQL / MariaDB",
        sqlserver:"SQL Server",mongodb:"MongoDB",parquet:"Parquet",postgis:"PostGIS"};
      const cards = el("div", {class:"download-grid"});
      for (const [format, title] of Object.entries(titles)) {
        const f = files[format];
        const size = (f.bytes / 1048576).toLocaleString("vi-VN",{maximumFractionDigits:2});
        cards.append(el("a", {class:"package",href:"downloads/"+f.file,download:f.file},
          el("strong",{},title),el("span",{},format==="postgis" ? "Ranh giới · ODbL" :
            format==="excel" ? "9 trang tính · CC BY 4.0" : "9 bảng · CC BY 4.0"),
          el("b",{},"↓ ZIP · "+size+" MB")));
      }
      body.replaceChildren(note("Chọn Excel để xem ngay hoặc SQLite để truy vấn trên máy. Mỗi gói có giấy phép và số dòng từng bảng."),
        cards, note("Tên thôn có source_kind = compiled_list còn chờ đối chiếu. Dân số và diện tích theo nghị quyết năm 2025."),
        link("https://github.com/neknaut/vietnam-administrative-database/blob/main/docs/downloads.md","Cách nhập dữ liệu"),
        " · ",link("downloads/downloads.json","Kiểm tra SHA-256")," · ",link("#chatluong","Xem độ phủ"));
      return;
    }
    if (key === "api") {
      const list = await get("index.json");
      const input = el("select", {"aria-label":"Chọn tài nguyên"});
      for (const [name, path] of Object.entries(list.links)) {
        const sample = path.replaceAll("{province}", "01").replace("{commune}", "00004")
          .replace("{office}", "00004-cong_an-1").replace("{type}", "ubnd")
          .replace("{code}", name === "postal" ? "11120" : "00004");
        if (sample.endsWith(".json")) input.append(el("option", {value:sample}, path));
      }
      const output = el("pre"), url = link("", ""), info = el("p", {class:"note"});
      const full = el("button", {type:"button"}, "Hiện toàn bộ");
      let counter = 0, last = null;
      function show(all) {
        const sample = !all && Array.isArray(last) ? last.slice(0, 2) : last;
        const raw = JSON.stringify(sample, null, 2);
        const cut = !all && raw.length > 5000;
        output.textContent = cut ? raw.slice(0, 5000) + "\n…" : raw;
        const total = Array.isArray(last) ? last.length.toLocaleString("vi-VN") + " phần tử. " : "";
        const partial = cut || (!all && Array.isArray(last) && last.length > 2);
        info.textContent = total + (partial ? "Đang xem trước một phần; dữ liệu đầy đủ ở liên kết trên." : "Đang hiện toàn bộ.");
        full.hidden = !partial;
      }
      full.onclick = () => show(true);
      async function run() {
        const id = ++counter;
        url.href = base + input.value;
        url.textContent = url.href;
        output.textContent = "Đang tải…";
        info.textContent = ""; full.hidden = true;
        try {
          const response = await get(input.value);
          if (counter !== id) return;
          last = response;
          show(false);
        } catch { if (counter === id) output.textContent = "Không tải được tài nguyên."; }
      }
      input.value = "health.json";
      input.onchange = run;
      body.replaceChildren(note("GET · JSON tĩnh · Không cần khóa. Mặc định xem trước 2 phần tử hoặc 5.000 ký tự; bấm Hiện toàn bộ để xem đủ."),
        input, el("p", {}, url), info, full, output, link(base+"openapi.json", "OpenAPI 3.1"), " · ",
        link(base+"index.json", "Danh mục API"));
      await run();
      return;
    }
    if (key === "chatluong") {
      const [quality, coverage] = await Promise.all([get("quality.json"), get("coverage.json")]);
      const stats = el("ul", {class:"stats"});
      for (const [n, label] of [[quality.village_rows,"tên thôn, tổ dân phố"],
        [quality.compiled_list,"tên còn chờ đối chiếu"], [quality.different_totals,"tỉnh lệch tổng"],
        [quality.no_reference,"tỉnh thiếu tổng tham chiếu"]]) {
        stats.append(el("li", {}, el("strong", {}, n.toLocaleString("vi-VN")), el("span", {}, label)));
      }
      const rows = el("tbody");
      const labels = ["Tỉnh, thành","Xã có địa chỉ","Mã bưu chính","Tên thôn","Chờ đối chiếu","Chênh lệch","Mốc so sánh"];
      const table = el("table", {"aria-label":"Độ phủ từng tỉnh"}, el("thead", {}, el("tr", {},
        labels.map(t => el("th", {scope:"col"}, t)))), rows);
      function draw() {
        rows.replaceChildren();
        for (const item of coverage) {
          const c = item.province_code;
          if (select.value && select.value !== c) continue;
          const r = quality.provinces.find(x => x.province_code === c);
          rows.append(el("tr", {}, [link("#"+c,item.name), item.communes_with_address+"/"+item.communes,
            item.postal+"/"+item.communes,r.rows,r.compiled_list,r.difference === "" ? "—" : r.difference,
            r.status ? (r.status === "plan" ? "Phương án " : "Hoàn thành ") + r.as_of : "Chưa có"]
            .map((t, i) => el("td", {}, i ? el("span", {class:"metric-label","aria-hidden":"true"}, labels[i]) : null, el("span", {}, t)))));
        }
      }
      select.onchange = draw;
      body.replaceChildren(stats, note("Chênh lệch = số tên trong danh mục trừ tổng tham chiếu. Khớp số lượng chưa xác nhận từng tên."),
        select, el("div", {class:"scroll"}, table), link(base+"quality.json", "Tải báo cáo JSON"));
      draw();
      return;
    }
    if (key === "bando") {
      const pc = select.value;
      select.onchange = () => location.hash = "bando/" + select.value;
      const label = note("Chọn một vùng để xem chi tiết.");
      body.replaceChildren(select, label);
      const geo = await get(pc ? "geo/provinces/"+pc+"/communes.geojson" : "geo/provinces.geojson");
      const svg = document.createElementNS("http://www.w3.org/2000/svg","svg");
      let left=Infinity, top=Infinity, right=-Infinity, bottom=-Infinity;
      for (const feature of geo.features) {
        const {geometry:g, properties:p} = feature;
        const rings = g.type === "Polygon" ? g.coordinates : g.coordinates.flat();
        const shape = document.createElementNS(svg.namespaceURI, "path");
        const name = p.unit_full_name || p.province_full_name || p.province_name;
        shape.setAttribute("d", rings.map(ring => "M" + ring.map(([lng,lat]) => {
          const x=lng*96, y=-lat*100;
          left=Math.min(left,x); right=Math.max(right,x); top=Math.min(top,y); bottom=Math.max(bottom,y);
          return x.toFixed(3)+","+y.toFixed(3);
        }).join("L")+"Z").join(""));
        shape.setAttribute("tabindex","0");
        shape.setAttribute("role","link");
        shape.setAttribute("aria-label",name);
        shape.onfocus = shape.onpointerenter = () => label.textContent = name;
        shape.onclick = () => location.hash = pc ? pc+"-"+p.unit_code : "bando/"+p.province_code;
        shape.onkeydown = e => { if (e.key === "Enter") shape.onclick(); };
        svg.append(shape);
      }
      svg.setAttribute("viewBox",[left-1,top-1,right-left+2,bottom-top+2].join(" "));
      body.append(svg, note("Ranh giới tham khảo · © OpenStreetMap contributors · ODbL 1.0. Có thể thiếu hình học."),
        link("https://www.openstreetmap.org/copyright","Giấy phép bản đồ"));
      return;
    }
    const historic = key === "lichsu";
    const input = el("input", {type:"search", class:"filter", placeholder:historic ?
      "Tên tỉnh cũ hoặc xã đã đổi loại…" : "Ví dụ: Đồng Bình", "aria-label":pages[key]});
    const checked = el("input", {type:"checkbox"});
    const list = el("div");
    const entries = [];
    if (historic) {
      const [history, changes] = await Promise.all([get("historical/provinces-2025-07-01.json"),get("changes.json")]);
      for (const r of history.province_mapping) {
        const p = data.pByCode.get(r.province_code);
        entries.push({pc:p.code, title:r.old_province_name, detail:p.full+" · 01/07/2025", href:"#"+p.code});
      }
      for (const r of changes.filter(r=>r.field.endsWith("full_name"))) {
        const c = data.cByCode.get(r.code);
        const pc = c?.p || r.code;
        entries.push({pc,title:r.old_value,detail:r.new_value+" · "+r.effective_date,href:"#"+(c ? pc+"-"+c.code : pc)});
      }
    } else {
      for (const r of await get("search/villages.json")) {
        const c = data.cByCode.get(r.code);
        entries.push({pc:c.p,title:r.name,detail:c.full+", "+data.pByCode.get(c.p).full+
          (r.provisional ? " · Dùng tạm" : ""), provisional:r.provisional,href:"#"+c.p+"-"+r.code});
      }
    }
    for (const e of entries) e.text = fold(e.title+" "+e.detail);
    function draw() {
      const q = fold(input.value);
      const matches = entries.filter(e => (!checked.checked || !e.provisional) &&
        (!select.value || select.value===e.pc) && e.text.includes(q));
      list.replaceChildren(note(matches.length.toLocaleString("vi-VN")+" kết quả"+(matches.length>100 ? " · Hiển thị 100 mục đầu" : "")),
        ...matches.slice(0,100).map(e=>result(e.href,e.title,e.detail)));
    }
    select.onchange = checked.onchange = input.oninput = draw;
    body.replaceChildren(note(historic ? "63 tên cấp tỉnh trước sáp nhập và thay đổi có văn bản từ 01/07/2025. Chưa quy đổi toàn bộ xã cũ." :
      "Tìm theo tên có hoặc không dấu. Tên dùng tạm cần đối chiếu văn bản."),
      el("div",{class:"controls"},input,select), historic ? "" : el("label",{},checked," Ẩn tên từ bảng tổng hợp"),list);
    draw();
  }
  render().catch(() => body.replaceChildren(note("Không tải được dữ liệu. Kiểm tra kết nối và thử lại.")));
  return true;
}
