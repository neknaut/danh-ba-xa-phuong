import { fold } from "./search.js";
import { apiDocs } from "./apidocs.js";

const base = "api/v1/";
async function get(path) {
  const response = await fetch(base + path);
  if (!response.ok) throw Error(response.status);
  return response.json();
}

const pages = {
  thon: "Tìm thôn, tổ dân phố", bando: "Bản đồ",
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
      await apiDocs(body, el, code, base);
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
      const ns = "http://www.w3.org/2000/svg";
      const svg = document.createElementNS(ns,"svg");
      const xy = ([lng,lat]) => [lng*96, -lat*100];
      let left=Infinity, top=Infinity, right=-Infinity, bottom=-Infinity;
      // Mỗi đa giác: các vòng đã đổi toạ độ và khung bao, để nhận ra đảo nhỏ.
      const shapes = geo.features.map(({geometry:g, properties:p}) => {
        const polys = (g.type === "Polygon" ? [g.coordinates] : g.coordinates).map(poly => {
          const rings = poly.map(ring => ring.map(xy));
          const xs = rings[0].map(c => c[0]), ys = rings[0].map(c => c[1]);
          const box = [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)];
          left=Math.min(left,box[0]); top=Math.min(top,box[1]); right=Math.max(right,box[2]); bottom=Math.max(bottom,box[3]);
          return {rings, box};
        });
        return {p, polys};
      });
      const span = Math.max(right-left, bottom-top);
      const d = polys => polys.flatMap(x => x.rings).map(r => "M"+r.map(c => c[0].toFixed(3)+","+c[1].toFixed(3)).join("L")+"Z").join("");
      const labels = [];
      for (const {p, polys} of shapes) {
        const name = p.unit_full_name || p.province_full_name || p.province_name;
        const shape = document.createElementNS(ns, "g");
        const fill = document.createElementNS(ns, "path");
        fill.setAttribute("d", d(polys));
        shape.append(fill);
        // Đảo nhỏ hơn ~0,6% khung bản đồ: viền dày cùng màu để vẫn thấy, giữ đúng vị trí và dáng.
        // Đảo là phần tách khỏi phần lớn nhất của đơn vị, hoặc cả đặc khu (phường nhỏ trong đất liền thì không).
        const extent = x => Math.max(x.box[2]-x.box[0], x.box[3]-x.box[1]);
        const main = polys.reduce((a, b) => extent(b) > extent(a) ? b : a);
        const islets = polys.filter(x => extent(x) < span*0.006 && (x !== main || p.unit_type === "Đặc khu"));
        if (islets.length) {
          const dots = document.createElementNS(ns, "path");
          dots.setAttribute("d", d(islets));
          dots.setAttribute("class", "islet");
          shape.append(dots);
        }
        // Đơn vị lấy hình từ nguồn bổ sung (quần đảo xa bờ) có nhãn tên trên bản đồ.
        if (p.geometry_source && p.bbox) labels.push({name:p.map_label || name, bbox:p.bbox, point:[(p.bbox[0]+p.bbox[2])/2, (p.bbox[1]+p.bbox[3])/2]});
        for (const l of p.label_points || []) labels.push(l);
        shape.setAttribute("tabindex","0");
        shape.setAttribute("role","link");
        shape.setAttribute("aria-label",name);
        shape.onfocus = shape.onpointerenter = () => label.textContent = name;
        shape.onclick = () => { if (!dragged) location.hash = pc ? pc+"-"+p.unit_code : "bando/"+p.province_code; };
        shape.onkeydown = e => { if (e.key === "Enter") shape.onclick(); };
        svg.append(shape);
      }
      // Nhãn quần đảo: cỡ chữ theo mức phóng để luôn đọc được.
      const texts = labels.map(l => {
        const text = document.createElementNS(ns, "text");
        text.setAttribute("text-anchor", "middle");
        text.setAttribute("aria-hidden", "true");
        text.textContent = l.name;
        svg.append(text);
        return {l, text, at: xy(l.point)};
      });
      const size0 = span*0.022;
      for (const {l, at:[x, y]} of texts) {
        const half = size0*l.name.length*0.3;
        top = Math.min(top, y - size0*2.6); left = Math.min(left, x - half); right = Math.max(right, x + half);
      }
      const pad = span*0.02;
      const full = [left-pad, top-pad, right-left+2*pad, bottom-top+2*pad];
      let view = [...full];
      // Phóng to, thu nhỏ bằng nút (cả bàn phím và màn hình cảm ứng), nhấp đúp; kéo chuột để di chuyển.
      const setView = v => {
        const zoom = Math.max(1, full[2]/v[2]);
        view = v;
        svg.setAttribute("viewBox", v.map(n => n.toFixed(3)).join(" "));
        svg.style.setProperty("--islet", Math.max(0.6, 3/Math.sqrt(zoom)) + "px");
        const size = size0/zoom;
        for (const {text, at:[x, y]} of texts) {
          text.setAttribute("x", x.toFixed(3));
          text.setAttribute("y", (y - size*1.4).toFixed(3));
          text.setAttribute("font-size", size.toFixed(4));
        }
        out.disabled = v[2] >= full[2];
      };
      const zoomBy = (f, cx = view[0]+view[2]/2, cy = view[1]+view[3]/2) => {
        const w = Math.min(full[2], view[2]/f), h = Math.min(full[3], view[3]/f);
        setView([cx - (cx-view[0])*w/view[2], cy - (cy-view[1])*h/view[3], w, h]);
      };
      const fit = ([x1, y1, x2, y2]) => {
        const [a, b] = xy([x1, y2]), [c, e] = xy([x2, y1]);
        const m = Math.max(c-a, e-b)*0.12 + span*0.004;
        const w = c-a+2*m, h = e-b+2*m, k = Math.max(w/full[2], h/full[3]);
        setView([(a+c)/2 - full[2]*k/2, (b+e)/2 - full[3]*k/2, full[2]*k, full[3]*k]);
      };
      const button = (text, onclick, attrs = {}) => el("button", {type:"button", class:"btn sm", onclick, ...attrs}, text);
      const out = button("−", () => zoomBy(1/1.6), {"aria-label":"Thu nhỏ bản đồ"});
      const tools = el("div", {class:"map-tools", role:"toolbar", "aria-label":"Điều khiển bản đồ"},
        button("+", () => zoomBy(1.6), {"aria-label":"Phóng to bản đồ"}), out,
        button("Toàn cảnh", () => setView([...full])),
        ...texts.filter(t => t.l.bbox).map(t => button(t.l.name, () => fit(t.l.bbox))));
      const toSvg = e => { const m = svg.getScreenCTM().inverse(); return [m.a*e.clientX + m.c*e.clientY + m.e, m.b*e.clientX + m.d*e.clientY + m.f]; };
      svg.ondblclick = e => { e.preventDefault(); zoomBy(2, ...toSvg(e)); };
      let drag = null, dragged = false;
      svg.onpointerdown = e => { if (e.pointerType === "mouse" && e.button === 0) { drag = {x:e.clientX, y:e.clientY, v:view, k:svg.getScreenCTM().a}; dragged = false; } };
      svg.onpointermove = e => {
        if (!drag) return;
        const dx = e.clientX-drag.x, dy = e.clientY-drag.y;
        if (!dragged && Math.hypot(dx, dy) < 4) return;
        dragged = true;
        svg.classList.add("dragging");
        setView([drag.v[0] - dx/drag.k, drag.v[1] - dy/drag.k, drag.v[2], drag.v[3]]);
      };
      const stop = () => { drag = null; svg.classList.remove("dragging"); setTimeout(() => dragged = false); };
      svg.onpointerup = svg.onpointerleave = stop;
      setView(view);
      svg.setAttribute("role","group");
      svg.setAttribute("aria-label", pc ? "Bản đồ xã, phường của " + (data.pByCode.get(pc)?.full || pc) : "Bản đồ 34 tỉnh, thành phố");
      body.append(tools);
      body.append(svg, note("Ranh giới tham khảo · © OpenStreetMap contributors · ODbL 1.0. Có thể thiếu hình học."),
        link("https://www.openstreetmap.org/copyright","Giấy phép bản đồ"));
      return;
    }
    const input = el("input", {type:"search", class:"filter", placeholder:"Ví dụ: Đồng Bình", "aria-label":pages[key]});
    const checked = el("input", {type:"checkbox"});
    const list = el("div");
    const entries = [];
    for (const r of await get("search/villages.json")) {
      const c = data.cByCode.get(r.code);
      entries.push({pc:c.p,title:r.name,detail:c.full+", "+data.pByCode.get(c.p).full+
        (r.provisional ? " · Dùng tạm" : ""), provisional:r.provisional,href:"#"+c.p+"-"+r.code});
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
    body.replaceChildren(note("Tìm theo tên có hoặc không dấu. Tên dùng tạm cần đối chiếu văn bản."),
      el("div",{class:"controls"},input,select), el("label",{},checked," Ẩn tên từ bảng tổng hợp"),list);
    draw();
  }
  render().catch(() => body.replaceChildren(note("Không tải được dữ liệu. Kiểm tra kết nối và thử lại.")));
  return true;
}
