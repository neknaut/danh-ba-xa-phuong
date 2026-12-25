// Trang tài liệu API dựng từ openapi.json: mục lục theo nhóm, tham số, cấu trúc trả về, mẫu mã và thử ngay.
const MEDIA = {"application/json":"JSON","application/geo+json":"GeoJSON","text/csv":"CSV",
  "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet":"Excel"};

// Tô màu cú pháp tối giản cho shell, JavaScript, Python và JSON; dựng bằng DOM, không dùng innerHTML.
const KEYWORDS = {
  sh: /^(curl)$/, js: /^(const|let|var|await|async|function|return|new|import|from|export)$/,
  py: /^(import|from|as|def|return|with|for|in|if|else)$/, json: /^$/,
};
const TOKEN = new RegExp([
  /(https?:\/\/[^\s"']+)/,                                    // 1 URL
  /("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')(\s*:)?/,           // 2 chuỗi, 3 dấu hai chấm sau khóa JSON
  /(\/\/[^\n]*|#[^\n]*)/,                                     // 4 chú thích
  /(-?\b\d+(?:\.\d+)?(?:[eE][+-]?\d+)?\b)/,                   // 5 số
  /\b(true|false|null|None|True|False)\b/,                    // 6 hằng
  /(?<![\w/])(-{1,2}[a-zA-Z][\w-]*)/,                         // 7 cờ dòng lệnh
  /([A-Za-z_$][\w$]*)(?=\s*\()/,                              // 8 lời gọi hàm
  /([A-Za-z_$][\w$]*)/,                                       // 9 từ
].map(r => r.source).join("|"), "g");
export function highlight(text, lang, el) {
  if (!KEYWORDS[lang]) return [text];
  const out = [];
  let at = 0;
  for (const m of text.matchAll(TOKEN)) {
    const [all, url, str, colon, comment, num, lit, flag, call, word] = m;
    let cls = null;
    if (url) cls = "tk-str";
    else if (str) cls = colon && lang === "json" ? "tk-key" : "tk-str";
    else if (comment) cls = lang === "json" || (comment.startsWith("#") && lang === "js") || (comment.startsWith("//") && lang !== "js") ? null : "tk-com";
    else if (num) cls = "tk-num";
    else if (lit) cls = "tk-lit";
    else if (flag) cls = lang === "sh" ? "tk-flag" : null;
    else if (call) cls = KEYWORDS[lang]?.test(call) ? "tk-kw" : "tk-fn";
    else if (word) cls = KEYWORDS[lang]?.test(word) ? "tk-kw" : null;
    if (!cls) continue;
    if (m.index > at) out.push(text.slice(at, m.index));
    const token = str && colon ? str : all;
    out.push(el("span", {class:cls}, token));
    at = m.index + token.length;
  }
  out.push(text.slice(at));
  return out;
}

export async function apiDocs(panel, el, slug, base) {
  const res = await fetch(base + "openapi.json");
  if (!res.ok) throw Error(res.status);
  const spec = await res.json();
  const root = new URL(base, location.href).href;
  const schemas = spec.components?.schemas || {};
  const refName = ref => ref.split("/").pop();

  const copyButton = (text, label = "Chép") => {
    const b = el("button", {type:"button", class:"copy", "aria-label":label}, label);
    b.onclick = async () => {
      try { await navigator.clipboard.writeText(text()); b.textContent = "Đã chép"; }
      catch { b.textContent = "Không chép được"; }
      setTimeout(() => b.textContent = label, 1500);
    };
    return b;
  };
  const codeBox = (text, cls = "", lang = "sh") => el("div", {class:"codebox " + cls}, el("pre", {}, el("code", {}, highlight(text, lang, el))),
    copyButton(() => text));
  const pathCode = path => el("code", {class:"path"}, path.split(/({\w+})/).map(part =>
    part.startsWith("{") ? el("span", {class:"param"}, part) : part));
  const typeText = s => {
    if (!s) return "";
    if (s.$ref) return refName(s.$ref);
    if (s.enum) return "enum";
    if (s.type === "array") return (typeText(s.items) || "mục") + "[]";
    return [].concat(s.type || "object").join(" | ");
  };
  function properties(s) {
    if (s?.$ref) s = schemas[refName(s.$ref)];
    if (!s) return [[], []];
    if (s.allOf) {
      const parts = s.allOf.map(properties);
      return [parts.flatMap(p => p[0]), parts.flatMap(p => p[1])];
    }
    return [Object.entries(s.properties || {}), s.required || []];
  }
  function fieldTable(s) {
    const [props, required] = properties(s);
    if (!props.length) return null;
    return el("div", {class:"table-scroll"}, el("table", {class:"fields"},
      el("thead", {}, el("tr", {}, ["Trường","Kiểu","Mô tả"].map(t => el("th", {scope:"col"}, t)))),
      el("tbody", {}, props.map(([name, p]) => el("tr", {},
        el("td", {}, el("code", {}, name), required.includes(name) ? el("span", {class:"req"}, "bắt buộc") : null),
        el("td", {}, el("code", {class:"type"}, typeText(p))),
        el("td", {}, p.description || "", p.enum ? el("div", {class:"enum"}, p.enum.map(v => el("code", {}, v))) : null))))));
  }

  // Gom endpoint theo nhóm, giữ thứ tự nhóm trong spec.
  const groups = new Map((spec.tags || []).map(t => [t.name, {tag:t, ops:[]}]));
  for (const [path, item] of Object.entries(spec.paths)) {
    const op = item.get, name = op.tags?.[0] || "Khác";
    if (!groups.has(name)) groups.set(name, {tag:{name}, ops:[]});
    groups.get(name).ops.push({path, op, id: op.operationId || path});
  }
  for (const g of groups.values()) g.ops.sort((a, b) =>
    (a.path.match(/{/g) || []).length - (b.path.match(/{/g) || []).length || a.path.localeCompare(b.path));

  const go = (id, behavior = "smooth") => {
    const target = document.getElementById(id);
    if (!target) return;
    history.replaceState(null, "", "#api/" + id);
    target.scrollIntoView({behavior, block:"start"});
    nav.querySelectorAll("a").forEach(a => a.toggleAttribute("aria-current", a.dataset.id === id));
  };

  // Mục lục
  const filter = el("input", {type:"search", class:"filter", placeholder:"Lọc endpoint…", "aria-label":"Lọc endpoint"});
  const nav = el("nav", {class:"api-nav", "aria-label":"Endpoint"});
  const navLink = (id, ...kids) => el("a", {href:"#api/" + id, "data-id":id,
    onclick: e => { e.preventDefault(); if (matchMedia("(max-width: 900px)").matches) toc.open = false; go(id); }}, ...kids);
  nav.append(navLink("bat-dau", "Bắt đầu nhanh"));
  for (const g of groups.values()) {
    nav.append(el("div", {class:"api-nav-group"}, el("p", {}, g.tag.name),
      g.ops.map(o => navLink(o.id, el("span", {class:"get"}, "GET"), el("span", {class:"nav-path", "data-path":o.path}, o.path.split("/").flatMap((x, i) => i ? [el("wbr"), "/" + x] : [x]))))));
  }
  filter.oninput = () => {
    const q = filter.value.trim().toLowerCase();
    for (const group of nav.querySelectorAll(".api-nav-group")) {
      let any = false;
      for (const a of group.querySelectorAll("a")) {
        const op = spec.paths[a.querySelector(".nav-path")?.dataset.path]?.get;
        const hit = !q || (a.textContent + " " + (op?.summary || "")).toLowerCase().includes(q);
        a.hidden = !hit; any ||= hit;
      }
      group.hidden = !any;
    }
  };
  const toc = el("details", {class:"api-toc", open:true}, el("summary", {}, "Mục lục API"), filter, nav);

  // Giới thiệu
  const info = spec.info || {};
  const intro = el("section", {id:"bat-dau", class:"api-intro"},
    el("p", {class:"lead"}, info.description || ""),
    el("ul", {class:"facts"}, ["GET", "Không cần khóa", "JSON tĩnh, UTF-8", "OpenAPI " + spec.openapi,
      "Phiên bản " + (info.version || "v1"), "Giấy phép " + (info.license?.name || "")].map(t => el("li", {}, t))),
    el("h2", {}, "Bắt đầu nhanh"),
    el("p", {class:"label"}, "URL gốc"), codeBox(root, "inline", "url"),
    el("p", {class:"label"}, "Ví dụ: lấy 34 tỉnh, thành phố"),
    codeBox(`curl ${root}provinces.json`),
    el("ul", {class:"api-notes"},
      el("li", {}, "Mã tỉnh 2 chữ số (", el("code", {}, "01"), "), mã xã 5 chữ số (", el("code", {}, "00004"),
        "). Mã không tồn tại trả về ", el("code", {}, "404"), "."),
      el("li", {}, "Trường ", el("code", {}, "links"), " là đường dẫn tương đối với URL gốc, dùng để đi tiếp sang tài nguyên liên quan."),
      el("li", {}, "Dữ liệu dựng lại mỗi lần cập nhật kho; xem ", el("code", {}, "meta.json"), " để biết ngày và số bản ghi."),
      el("li", {}, "Cơ quan có danh sách ", el("code", {}, "sources"), ". Văn bản gốc luôn có giá trị cao hơn dữ liệu này.")),
    el("p", {}, el("a", {href:base + "openapi.json"}, "openapi.json"), " · ", el("a", {href:base + "openapi.yaml"}, "openapi.yaml"),
      " · ", el("a", {href:base + "index.json"}, "index.json"), " · ",
      el("a", {href:"https://github.com/neknaut/vietnam-administrative-database"}, "Mã nguồn")));

  const content = el("div", {class:"api-content"}, intro);
  for (const g of groups.values()) {
    content.append(el("h2", {class:"api-group"}, g.tag.name),
      g.tag.description ? el("p", {class:"muted"}, g.tag.description) : null,
      ...g.ops.map(endpoint));
  }
  panel.replaceChildren(el("div", {class:"api-layout"}, el("aside", {}, toc), content));
  if (matchMedia("(max-width: 900px)").matches) toc.open = false;
  if (slug && document.getElementById(slug)) requestAnimationFrame(() => go(slug, "auto"));

  function endpoint({path, op, id}) {
    const params = op.parameters || [];
    const ok = op.responses?.["200"] || {};
    const [media, body] = Object.entries(ok.content || {"application/json":{}})[0];
    const values = Object.fromEntries(params.map(p => [p.name, p.example ?? ""]));
    const url = () => root + path.slice(1).replace(/{(\w+)}/g, (_, n) => encodeURIComponent(values[n] || `{${n}}`));
    const binary = body?.schema?.format === "binary";

    const section = el("section", {id, class:"endpoint"});
    const line = el("div", {class:"endpoint-line"}, el("span", {class:"get"}, "GET"), pathCode(path),
      copyButton(url, "Chép URL"));
    section.append(el("h3", {}, op.summary || path), line);
    if (op.description) section.append(el("p", {}, op.description));

    if (params.length) section.append(el("h4", {}, "Tham số đường dẫn"), el("div", {class:"table-scroll"},
      el("table", {class:"fields"}, el("thead", {}, el("tr", {}, ["Tên","Kiểu","Mô tả"].map(t => el("th", {scope:"col"}, t)))),
        el("tbody", {}, params.map(p => el("tr", {},
          el("td", {}, el("code", {}, p.name), p.required ? el("span", {class:"req"}, "bắt buộc") : null),
          el("td", {}, el("code", {class:"type"}, typeText(p.schema)),
            p.schema?.pattern ? el("div", {class:"enum"}, el("code", {}, p.schema.pattern)) : null),
          el("td", {}, p.description || "", p.schema?.enum ? el("div", {class:"enum"}, p.schema.enum.map(v => el("code", {}, v))) : null,
            p.example ? el("div", {class:"muted"}, "Ví dụ: ", el("code", {}, p.example)) : null)))))));

    const schema = body?.schema;
    const fields = schema && fieldTable(schema.type === "array" ? schema.items : schema);
    const shape = schema?.type === "array" ? "Mảng " + (typeText(schema.items) === "object" ? "đối tượng" : typeText(schema.items))
      : schema?.$ref ? "Đối tượng " + refName(schema.$ref) : binary ? "Tệp" : schema?.type === "string" ? "Văn bản" : "Đối tượng";
    section.append(el("h4", {}, "Phản hồi"), el("ul", {class:"responses"},
      el("li", {}, el("span", {class:"status ok"}, "200"), " ", shape, " · ", el("code", {}, media)),
      ...Object.entries(op.responses || {}).filter(([c]) => c !== "200").map(([c, r]) =>
        el("li", {}, el("span", {class:"status err"}, c), " ", r.description || ""))));
    if (fields) section.append(el("details", {class:"schema"},
      el("summary", {}, "Cấu trúc ", schema.$ref ? refName(schema.$ref) : schema.items?.$ref ? refName(schema.items.$ref) : ""), fields));

    // Mẫu mã
    const samples = {
      "cURL": () => `curl ${binary ? "-o tep.xlsx " : ""}${url()}`,
      "JavaScript": () => media === "application/json" || media === "application/geo+json"
        ? `const res = await fetch("${url()}");\nconst data = await res.json();`
        : `const res = await fetch("${url()}");\nconst ${binary ? "blob = await res.blob()" : "text = await res.text()"};`,
      "Python": () => media === "application/json" || media === "application/geo+json"
        ? `import requests\n\ndata = requests.get("${url()}").json()`
        : `import requests\n\n${binary ? "content = requests.get(\"" + url() + "\").content" : "text = requests.get(\"" + url() + "\").text"}`,
    };
    const sampleCode = el("code", {}), tabs = el("div", {class:"code-tabs", role:"tablist"});
    let lang = "cURL";
    const drawSample = () => {
      sampleCode.replaceChildren(...highlight(samples[lang](), {"cURL":"sh", "JavaScript":"js", "Python":"py"}[lang], el));
      tabs.querySelectorAll("button").forEach(b => b.setAttribute("aria-selected", String(b.textContent === lang)));
    };
    for (const name of Object.keys(samples)) tabs.append(el("button", {type:"button", role:"tab",
      onclick: () => { lang = name; drawSample(); }}, name));
    section.append(el("h4", {}, "Ví dụ"), el("div", {class:"codebox sample"}, tabs, el("pre", {}, sampleCode),
      copyButton(() => sampleCode.textContent)));

    // Thử ngay
    const status = el("p", {class:"try-status", "aria-live":"polite"});
    const output = el("pre", {class:"try-output"});
    const whole = () => typeof last === "string" ? last : JSON.stringify(last, null, 2);
    const result = el("div", {class:"try-result", hidden:true}, output, copyButton(whole, "Chép kết quả"));
    const full = el("button", {type:"button", class:"ghost", hidden:true}, "Hiện toàn bộ");
    const inputs = params.map(p => el("label", {}, el("span", {}, p.name),
      el("input", {value: values[p.name], spellcheck:"false", autocomplete:"off", inputmode: p.name === "type" || p.name === "office" ? null : "numeric",
        oninput: e => { values[p.name] = e.target.value.trim(); drawSample(); }})));
    let last = null;
    const show = all => {
      const isArray = Array.isArray(last);
      const raw = typeof last === "string" ? last : JSON.stringify(!all && isArray ? last.slice(0, 2) : last, null, 2);
      const cut = !all && raw.length > 5000;
      const text = cut ? raw.slice(0, 5000) + "\n…" : raw;
      if (typeof last !== "string" && text.length < 300000) output.replaceChildren(...highlight(text, "json", el));
      else output.textContent = text;
      full.hidden = all || !(cut || (isArray && last.length > 2));
    };
    full.onclick = () => show(true);
    const send = el("button", {type:"button", class:"primary try-btn"}, binary ? "Tải tệp" : "Gửi yêu cầu");
    send.onclick = async () => {
      if (binary) { location.href = url(); return; }
      status.textContent = "Đang gửi…"; result.hidden = true; full.hidden = true;
      const t0 = performance.now();
      try {
        const r = await fetch(url());
        const text = await r.text();
        const ms = Math.round(performance.now() - t0);
        const size = new Blob([text]).size;
        const kb = size >= 1048576 ? (size / 1048576).toLocaleString("vi-VN", {maximumFractionDigits:1}) + " MB"
          : (size / 1024).toLocaleString("vi-VN", {maximumFractionDigits:1}) + " KB";
        if (!r.ok) { status.replaceChildren(el("span", {class:"status err"}, r.status), " Không có tài nguyên này · " + ms + " ms"); return; }
        try { last = media.includes("json") ? JSON.parse(text) : text; } catch { last = text; }
        const count = Array.isArray(last) ? last.length.toLocaleString("vi-VN") + " phần tử · "
          : last?.features ? last.features.length.toLocaleString("vi-VN") + " vùng · " : "";
        status.replaceChildren(el("span", {class:"status ok"}, r.status), " " + count + kb + " · " + ms + " ms");
        result.hidden = false; show(false);
      } catch { status.textContent = "Không kết nối được."; }
    };
    section.append(el("div", {class:"try"}, el("h4", {}, "Thử ngay"),
      el("div", {class:"try-row"}, inputs, send), status, full, result));
    drawSample();
    return section;
  }
}
