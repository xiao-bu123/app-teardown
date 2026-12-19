# -*- coding: utf-8 -*-
"""Renderer for App page-tree research reports.

Consumes a *data module* (see report_data.example.py) and emits:
  * <slug>.html          single-file report, screenshots embedded as base64 JPEG
  * <slug>.md            Markdown backup, images referenced from ./shots
  * feishu_<slug>.md     same content but with @./shots/... image paths (lark-cli)

Data module contract (module-level names):
  SLUG        str            file stem, e.g. "waixingzai"
  TITLE       str
  SUB         str
  META        [(label, value_html)]
  CONCLUSIONS [(headline, paragraph)]
  TREE        str            ASCII page tree (will be escaped)
  SECTIONS    [{id,num,title,intro,pages:[PAGE]}]
  PAGE        {code,name,path,kind,img,desc,points[],next,limit}
  CLEAN       [row]          first row is the header (页面路径/类型/...)
  TECH        [(dimension, conclusion)]
  OBSERVE     [(title, paragraph)]
  METHOD      [str]
"""
import base64
import html as H
import json
import os
import re
import tempfile
from pathlib import Path

_cache = {}

_WINDOWS_RESERVED = {"CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$"}
_WINDOWS_RESERVED.update(f"COM{i}" for i in range(1, 10))
_WINDOWS_RESERVED.update(f"LPT{i}" for i in range(1, 10))


def resolve_project_root(root):
    try:
        resolved = Path(root).resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        raise ValueError(f"cannot resolve project root {root!s}: {exc}") from exc
    if not resolved.is_dir():
        raise ValueError(f"project root is not a directory: {resolved}")
    return resolved


def _within(path, root):
    try:
        return os.path.normcase(os.path.commonpath([str(path), str(root)])) == os.path.normcase(str(root))
    except ValueError:
        return False


def resolve_project_path(root, value, label, *, must_exist=False, expect_directory=False):
    root = resolve_project_root(root)
    if not isinstance(value, (str, os.PathLike)) or not os.fspath(value).strip():
        raise ValueError(f"{label} must be a non-empty path")
    raw = Path(value)
    if ".." in raw.parts:
        raise ValueError(f"{label} must not contain '..' path components: {value}")
    candidate = raw if raw.is_absolute() else root / raw
    try:
        resolved = candidate.resolve(strict=must_exist)
    except (OSError, RuntimeError) as exc:
        raise ValueError(f"cannot resolve {label} {value!s}: {exc}") from exc
    if not _within(resolved, root):
        raise ValueError(f"{label} resolves outside the project directory: {value}")
    if must_exist:
        if expect_directory and not resolved.is_dir():
            raise ValueError(f"{label} is not a directory: {value}")
        if not expect_directory and not resolved.is_file():
            raise ValueError(f"{label} is not a file: {value}")
    return resolved


def _safe_component(value, label, *, html_id=False):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a non-empty string")
    component = value.strip()
    if component in {".", ".."} or "/" in component or "\\" in component:
        raise ValueError(f"{label} must be a single safe filename/identifier: {value!r}")
    if any(ord(char) < 32 or char in '<>:"|?*' for char in component):
        raise ValueError(f"{label} contains an invalid filename character: {value!r}")
    if component.endswith((".", " ")):
        raise ValueError(f"{label} must not end in a dot or space: {value!r}")
    if component.split(".", 1)[0].upper() in _WINDOWS_RESERVED:
        raise ValueError(f"{label} is reserved by Windows: {value!r}")
    if html_id and not re.fullmatch(r"[A-Za-z0-9_-]+", component):
        raise ValueError(f"{label} must contain only ASCII letters, digits, '_' or '-': {value!r}")
    return component


def _preflight_outputs(paths, overwrite, *, log_overwrite=True):
    seen = set()
    existing = []
    for path in paths:
        key = os.path.normcase(str(path))
        if key in seen:
            raise ValueError(f"multiple report outputs resolve to the same file: {path}")
        seen.add(key)
        if os.path.lexists(str(path)):
            if path.is_dir():
                raise ValueError(f"report output target is a directory: {path}")
            if not overwrite:
                existing.append(path)
    if existing:
        listing = ", ".join(str(path) for path in existing)
        raise FileExistsError(f"report output already exists; pass --overwrite to replace: {listing}")
    if log_overwrite and overwrite and any(os.path.lexists(str(path)) for path in paths):
        print("--overwrite enabled; existing report output file(s) will be replaced.")


def _write_outputs(root, contents, overwrite):
    targets = [resolve_project_path(root, path, "report output") for path in contents]
    _preflight_outputs(targets, overwrite)
    for target in targets:
        target.parent.mkdir(parents=True, exist_ok=True)
        resolve_project_path(root, target, "report output")
    with tempfile.TemporaryDirectory(prefix=".report-stage-", dir=root) as stage_name:
        stage = Path(stage_name)
        staged = []
        for index, (target, content) in enumerate(zip(targets, contents.values())):
            staged_path = stage / f"{index:04d}.tmp"
            with staged_path.open("w", encoding="utf-8", newline="\n") as stream:
                stream.write(content)
            staged.append(staged_path)
        _preflight_outputs(targets, overwrite, log_overwrite=False)
        for staged_path, target in zip(staged, targets):
            os.replace(staged_path, target)
    return targets


def _b64(root, img_dir, name):
    key = (root, img_dir, name)
    if key not in _cache:
        image_path = resolve_project_path(root, Path(img_dir) / (name + ".jpg"), "report image", must_exist=True)
        with image_path.open("rb") as f:
            _cache[key] = base64.b64encode(f.read()).decode()
    return _cache[key]


def _esc(s):
    return H.escape(str(s), quote=False)


def _img(root, img_dir, name, alt, cls="shot"):
    return (f'<img class="{cls}" loading="lazy" src="data:image/jpeg;base64,'
            f'{_b64(root, img_dir, name)}" alt="{_esc(alt)}">')


HTML_SHELL = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  :root {{
    --bg:#0b0b10; --panel:#14141c; --panel2:#1b1b26; --line:#2a2a3a; --txt:#e8e8f2; --dim:#9a9ab0;
    --accent:#a06bff; --accent2:#7c4dff; --red:#ff5c5c; --green:#3ddc97; --amber:#ffb020;
  }}
  * {{ box-sizing:border-box; }}
  html {{ scroll-behavior:smooth; }}
  body {{ margin:0; background:radial-gradient(1200px 600px at 70% -10%, #241a3d 0%, var(--bg) 55%) no-repeat, var(--bg);
         color:var(--txt); font:15px/1.7 "PingFang SC","Microsoft YaHei",system-ui,-apple-system,sans-serif; }}
  a {{ color:var(--accent); text-decoration:none; }}
  .wrap {{ display:flex; }}
  aside {{ position:sticky; top:0; align-self:flex-start; width:280px; height:100vh; overflow:auto;
           padding:22px 14px 40px; border-right:1px solid var(--line); background:rgba(10,10,16,.85); backdrop-filter:blur(8px); }}
  aside .brand {{ font-weight:700; font-size:15px; margin:0 8px 4px; }}
  aside .brand small {{ display:block; color:var(--dim); font-weight:400; font-size:12px; margin-top:4px; }}
  .nav-sec {{ display:block; margin:16px 8px 4px; font-size:13px; color:var(--amber); font-weight:600; }}
  .nav-page {{ display:block; margin:1px 8px; padding:3px 8px; font-size:12.5px; color:var(--dim); border-radius:6px; }}
  .nav-page:hover {{ background:var(--panel2); color:var(--txt); }}
  main {{ flex:1; min-width:0; padding:40px 48px 100px; max-width:1180px; }}
  header.hero h1 {{ font-size:30px; line-height:1.35; margin:0 0 8px; letter-spacing:.5px; }}
  header.hero .sub {{ color:var(--dim); font-size:14px; }}
  .stats {{ display:flex; gap:14px; margin:26px 0 6px; flex-wrap:wrap; }}
  .stat {{ flex:1; min-width:130px; background:linear-gradient(160deg,#1d1630,#14141c); border:1px solid var(--line);
           border-radius:14px; padding:14px 16px; }}
  .stat b {{ display:block; font-size:26px; color:var(--accent); }}
  .stat span {{ color:var(--dim); font-size:12.5px; }}
  h2 {{ font-size:21px; margin:0; }}
  .sec {{ margin-top:56px; scroll-margin-top:20px; }}
  .sec-head {{ display:flex; align-items:center; gap:12px; border-bottom:1px solid var(--line); padding-bottom:10px; }}
  .sec-num {{ display:inline-flex; width:32px; height:32px; align-items:center; justify-content:center; border-radius:9px;
             background:linear-gradient(160deg,var(--accent),var(--accent2)); font-weight:700; }}
  .intro {{ color:var(--dim); margin:14px 0 22px; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(330px,1fr)); gap:20px; }}
  .card {{ background:var(--panel); border:1px solid var(--line); border-radius:16px; padding:16px; scroll-margin-top:20px;
           transition:border-color .2s; }}
  .card:hover {{ border-color:#3d3260; }}
  .card-head {{ display:flex; align-items:baseline; gap:8px; flex-wrap:wrap; }}
  .card-head h3 {{ margin:0; font-size:15.5px; }}
  .code {{ font:600 11px/1 ui-monospace,Consolas,monospace; color:#0b0b10; background:var(--accent);
           padding:4px 6px; border-radius:5px; }}
  .kind {{ font-size:11.5px; color:var(--amber); border:1px solid #3a2f16; background:#1c1709; padding:2px 6px; border-radius:5px; }}
  .path {{ color:var(--dim); font-size:12px; margin:6px 0 12px; }}
  figure {{ margin:0 0 12px; }}
  .shot {{ width:100%; height:auto; border-radius:10px; border:1px solid #26263a; cursor:zoom-in; display:block; }}
  figcaption {{ color:#6f6f88; font-size:11.5px; margin-top:6px; text-align:center; }}
  .desc {{ margin:0 0 10px; font-size:14px; color:#d6d6e6; }}
  .pts {{ margin:0 0 12px; padding-left:18px; color:#c9c9dc; font-size:13.4px; }}
  .pts li {{ margin:5px 0; }}
  .io {{ font-size:12.6px; color:var(--dim); border-top:1px dashed #262637; padding-top:7px; margin-top:7px; }}
  .io .lbl {{ display:inline-block; color:var(--txt); background:#23233a; border-radius:4px; padding:0 6px; margin-right:8px; font-size:11.5px; }}
  .concl-wrap {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(330px,1fr)); gap:16px; margin-top:18px; }}
  .concl {{ background:linear-gradient(160deg,#1a1428,#111119); border:1px solid #2f2745; border-radius:14px; padding:14px 16px; }}
  .concl h3 {{ margin:0 0 6px; font-size:14.5px; color:#cbb6ff; }}
  .concl p {{ margin:0; font-size:13.4px; color:#c6c6d8; }}
  table {{ width:100%; border-collapse:collapse; font-size:13px; margin-top:14px; }}
  th, td {{ border:1px solid var(--line); padding:8px 10px; text-align:left; vertical-align:top; }}
  thead th {{ background:#1c1c2a; color:#cfc4ff; font-weight:600; }}
  tbody tr:nth-child(even) {{ background:#111119; }}
  table.meta th {{ width:96px; color:var(--dim); font-weight:500; background:#14141e; }}
  pre.tree {{ background:#0f0f16; border:1px solid var(--line); border-radius:14px; padding:18px; overflow:auto;
              font:12.6px/1.75 ui-monospace,Consolas,"Cascadia Mono",monospace; color:#cfd0e6; }}
  .note {{ border-left:3px solid var(--accent); background:#151222; padding:12px 16px; border-radius:0 10px 10px 0; color:#cfc8e6; font-size:13.5px; }}
  .no-shot {{ min-height:120px; display:flex; align-items:center; justify-content:center; border:1px dashed var(--line); border-radius:10px; color:var(--dim); font-size:13px; }}
  footer {{ margin-top:60px; color:#5f5f78; font-size:12px; border-top:1px solid var(--line); padding-top:18px; }}
  #lb {{ position:fixed; inset:0; background:rgba(0,0,0,.92); display:none; align-items:center; justify-content:center; z-index:99; cursor:zoom-out; }}
  #lb img {{ max-width:92vw; max-height:92vh; border-radius:10px; }}
  @media (max-width:900px) {{ aside {{ display:none; }} main {{ padding:24px 16px 80px; }} .grid {{ grid-template-columns:1fr; }} }}
  @media print {{
    aside, #lb {{ display:none !important; }}
    body {{ background:#fff; color:#111; }}
    .card, .concl, .stat {{ break-inside:avoid; background:#fff; border-color:#ddd; }}
    .shot {{ max-width:60%; }}
  }}
</style>
</head>
<body>
<div class="wrap">
<aside>
  <div class="brand">{brand}<small>{brand_sub}</small></div>
  <a class="nav-sec" href="#top">概览与结论</a>
  <a class="nav-page" href="#tree">页面层级树（全图）</a>
  <a class="nav-page" href="#index">页面索引表</a>
  {nav}
  <a class="nav-sec" href="#clean">功能清单表</a>
  <a class="nav-sec" href="#tech">技术观察</a>
  <a class="nav-sec" href="#observe">产品判断</a>
  <a class="nav-sec" href="#method">方法与边界</a>
</aside>
<main id="top">
  <header class="hero">
    <h1>{title}</h1>
    <div class="sub">{sub}</div>
    <div class="stats">{stats}</div>
  </header>

  <section class="sec" id="meta">
    <div class="sec-head"><span class="sec-num">i</span><h2>调研对象与基本盘</h2></div>
    <table class="meta">{meta_rows}</table>
  </section>

  <section class="sec" id="concl">
    <div class="sec-head"><span class="sec-num">✳</span><h2>先看结论</h2></div>
    <div class="concl-wrap">{concl}</div>
  </section>

  <section class="sec" id="tree">
    <div class="sec-head"><span class="sec-num">⌘</span><h2>页面层级树（全图）</h2></div>
    <p class="intro">括号内为层级（L0 一级 / L1 二级 / L2 三级）；箭头表示点击后的跳转。</p>
    <pre class="tree">{tree}</pre>
  </section>

  <section class="sec" id="index">
    <div class="sec-head"><span class="sec-num">≡</span><h2>页面索引（{page_count} 个页面/状态）</h2></div>
    <table>
      <thead><tr><th>编号</th><th>页面</th><th>路径</th><th>类型</th><th>一句话</th></tr></thead>
      <tbody>{index_rows}</tbody>
    </table>
  </section>
  {sections}

  <section class="sec" id="clean">
    <div class="sec-head"><span class="sec-num">▤</span><h2>功能清单表</h2></div>
    <table>
      <thead><tr>{clean_head}</tr></thead>
      <tbody>{clean_rows}</tbody>
    </table>
  </section>

  <section class="sec" id="tech">
    <div class="sec-head"><span class="sec-num">⚙</span><h2>技术观察</h2></div>
    <table class="meta">{tech_rows}</table>
  </section>

  <section class="sec" id="observe">
    <div class="sec-head"><span class="sec-num">◎</span><h2>产品判断</h2></div>
    <div class="concl-wrap">{observe}</div>
  </section>

  <section class="sec" id="method">
    <div class="sec-head"><span class="sec-num">✓</span><h2>调研方法与安全边界</h2></div>
    <ul class="pts">{method}</ul>
    <p class="note">{note}</p>
  </section>

  <footer>{footer}</footer>
</main>
</div>
<div id="lb"><img alt=""></div>
<script>
  const lb = document.getElementById('lb'), lbImg = lb.querySelector('img');
  document.querySelectorAll('.shot').forEach(el => el.addEventListener('click', () => {{
    lbImg.src = el.src; lb.style.display = 'flex';
  }}));
  lb.addEventListener('click', () => {{ lb.style.display = 'none'; }});
  document.addEventListener('keydown', e => {{ if (e.key === 'Escape') lb.style.display = 'none'; }});
</script>
</body>
</html>"""


def _validate_report_data(data):
    required = ("SLUG", "TITLE", "SUB", "META", "CONCLUSIONS", "TREE", "SECTIONS", "CLEAN", "TECH", "OBSERVE", "METHOD")
    missing = [name for name in required if not hasattr(data, name)]
    if missing:
        raise ValueError("report JSON missing required field(s): " + ", ".join(missing))
    slug = _safe_component(data.SLUG, "SLUG", html_id=True)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}", slug):
        raise ValueError("SLUG must start with a letter/digit and contain only ASCII letters, digits, '_' or '-'")
    if not isinstance(data.SECTIONS, list):
        raise ValueError("SECTIONS must be a JSON array")
    for field in ("META", "CONCLUSIONS", "CLEAN", "TECH", "OBSERVE", "METHOD"):
        if not isinstance(getattr(data, field), list):
            raise ValueError(f"{field} must be a JSON array")
    for section_index, section in enumerate(data.SECTIONS, 1):
        section_fields = ("id", "num", "title", "intro", "pages")
        if not isinstance(section, dict) or any(field not in section for field in section_fields) or not isinstance(section.get("pages"), list):
            raise ValueError(f"SECTIONS item {section_index} must include id, num, title, intro and a pages array")
        _safe_component(section.get("id"), f"SECTIONS[{section_index}].id", html_id=True)
        for page_index, page in enumerate(section["pages"], 1):
            if not isinstance(page, dict):
                raise ValueError(f"SECTIONS[{section_index}].pages[{page_index}] must be an object")
            for field in ("code", "name", "path", "kind", "desc", "points", "next", "limit"):
                if field not in page:
                    raise ValueError(f"SECTIONS[{section_index}].pages[{page_index}] requires '{field}'")
            _safe_component(page["code"], f"SECTIONS[{section_index}].pages[{page_index}].code", html_id=True)
            if not isinstance(page["points"], list):
                raise ValueError(f"SECTIONS[{section_index}].pages[{page_index}].points must be a JSON array")
            image_name = page.get("img")
            if image_name not in (None, ""):
                image_name = _safe_component(image_name, f"SECTIONS[{section_index}].pages[{page_index}].img")
                if image_name.casefold().endswith(".jpg"):
                    raise ValueError("page img values are filename stems; omit the .jpg suffix")
                page["img"] = image_name
    if not isinstance(data.CLEAN, list) or not data.CLEAN or not isinstance(data.CLEAN[0], list):
        raise ValueError("CLEAN must be a non-empty array of table rows")
    return [page for section in data.SECTIONS for page in section["pages"]]


def _prepare_image_dir(data, root, pages, img_dir):
    raw_dir = getattr(data, "IMG_DIR", "shots") if img_dir is None else img_dir
    if not isinstance(raw_dir, (str, os.PathLike)) or not os.fspath(raw_dir).strip():
        raise ValueError("image directory must be a non-empty project-local path")
    has_images = any(page.get("img") for page in pages)
    folder_path = resolve_project_path(
        root, raw_dir, "image directory", must_exist=has_images, expect_directory=has_images
    )
    if has_images:
        for page in pages:
            if page.get("img"):
                resolve_project_path(root, folder_path / (page["img"] + ".jpg"), "report image", must_exist=True)
    return folder_path.relative_to(root).as_posix()


def _render_html(data, root, img_dir=None):
    pages = [p for s in data.SECTIONS for p in s["pages"]]

    nav = []
    for s in data.SECTIONS:
        nav.append(f'<a class="nav-sec" href="#{s["id"]}">{s["num"]}. {_esc(s["title"])}</a>')
        for p in s["pages"]:
            nav.append(f'<a class="nav-page" href="#{p["code"]}">{p["code"]} {_esc(p["name"])}</a>')

    stats = getattr(data, "HERO_STATS", None)
    if not stats:
        tabs = getattr(data, "TAB_COUNT", "")
        stats = [(str(len(pages)), "页面 / 状态"), (tabs, "底部 Tab"), (str(sum(bool(p.get("img")) for p in pages)), "张真机截图")]

    meta_rows = "".join(f"<tr><th>{_esc(k)}</th><td>{v}</td></tr>" for k, v in data.META)
    concl = "".join(f'<div class="concl"><h3>{_esc(c)}</h3><p>{_esc(t)}</p></div>' for c, t in data.CONCLUSIONS)

    index_rows = "".join(
        f'<tr><td><a href="#{p["code"]}">{p["code"]}</a></td><td>{_esc(p["name"])}</td>'
        f'<td>{_esc(p["path"])}</td><td>{_esc(p["kind"])}</td><td>{_esc(p["desc"][:46])}…</td></tr>'
        for p in pages)

    sections = []
    for s in data.SECTIONS:
        cards = []
        for p in s["pages"]:
            pts = "".join(f"<li>{_esc(x)}</li>" for x in p["points"])
            image = (
                f'<figure>{_img(root, img_dir, p["img"], p["name"])}<figcaption>{_esc(p["name"])} · 实机截图</figcaption></figure>'
                if p.get("img")
                else '<div class="no-shot">未提供截图</div>'
            )
            cards.append(f"""
      <article class="card" id="{p['code']}">
        <div class="card-head">
          <span class="code">{p['code']}</span>
          <h3>{_esc(p['name'])}</h3>
          <span class="kind">{_esc(p['kind'])}</span>
        </div>
        <div class="path">{_esc(p['path'])}</div>
        {image}
        <p class="desc">{_esc(p['desc'])}</p>
        <ul class="pts">{pts}</ul>
        <div class="io"><span class="lbl">跳转</span>{_esc(p['next'])}</div>
        <div class="io"><span class="lbl">限制</span>{_esc(p['limit'])}</div>
      </article>""")
        sections.append(f"""
    <section class="sec" id="{s['id']}">
      <div class="sec-head"><span class="sec-num">{s['num']}</span><h2>{_esc(s['title'])}</h2></div>
      <p class="intro">{_esc(s['intro'])}</p>
      <div class="grid">{''.join(cards)}</div>
    </section>""")

    clean_head = "".join(f"<th>{_esc(c)}</th>" for c in data.CLEAN[0])
    clean_rows = "".join("<tr>" + "".join(f"<td>{_esc(c)}</td>" for c in row) + "</tr>" for row in data.CLEAN[1:])
    tech_rows = "".join(f"<tr><th>{_esc(k)}</th><td>{_esc(v)}</td></tr>" for k, v in data.TECH)
    observe = "".join(f'<div class="concl"><h3>{_esc(t)}</h3><p>{_esc(d)}</p></div>' for t, d in data.OBSERVE)
    method = "".join(f"<li>{_esc(m)}</li>" for m in data.METHOD)

    html = HTML_SHELL.format(
        title=_esc(data.TITLE), sub=_esc(data.SUB), brand=_esc(getattr(data, "BRAND", data.TITLE[:12])),
        brand_sub=_esc(getattr(data, "BRAND_SUB", "")),
        stats="".join(f'<div class="stat"><b>{_esc(v)}</b><span>{_esc(k)}</span></div>' for v, k in stats),
        meta_rows=meta_rows, concl=concl, tree=_esc(data.TREE), nav="".join(nav),
        page_count=len(pages), index_rows=index_rows, sections="".join(sections),
        clean_head=clean_head, clean_rows=clean_rows, tech_rows=tech_rows,
        observe=observe, method=method,
        note=_esc(getattr(data, "NOTE", "")),
        footer=_esc(getattr(data, "FOOTER", "")),
    )

    return html


def build_html(data, root, img_dir=None, out_html=None, overwrite=False):
    root = resolve_project_root(root)
    pages = _validate_report_data(data)
    folder = _prepare_image_dir(data, root, pages, img_dir)
    html_text = _render_html(data, str(root), folder)
    candidate = root / (data.SLUG + ".html") if out_html is None else out_html
    target = resolve_project_path(root, candidate, "HTML output")
    if target.suffix.casefold() != ".html":
        raise ValueError("HTML output filename must use the .html extension")
    _write_outputs(root, {target: html_text}, overwrite)
    return str(target)


def _render_md(data, root, prefix, out_name):
    plain = lambda s: re.sub(r"<[^>]+>", "", str(s))
    pages = [p for s in data.SECTIONS for p in s["pages"]]
    L = []
    A = L.append
    A(f"# {data.TITLE}")
    A("")
    A(f"> {data.SUB}")
    A("")
    A("## 一、调研对象与基本盘")
    A("")
    A("| 项目 | 内容 |")
    A("|---|---|")
    for k, v in data.META:
        A(f"| {k} | {plain(v)} |")
    A("")
    A("## 二、先看结论")
    A("")
    for c, t in data.CONCLUSIONS:
        A(f"**{c}**")
        A("")
        A(t)
        A("")
    A("## 三、页面层级树（全图）")
    A("")
    A("```text")
    A(data.TREE)
    A("```")
    A("")
    A(f"## 四、页面索引（{len(pages)} 个页面/状态）")
    A("")
    A("| 编号 | 页面 | 路径 | 类型 | 一句话 |")
    A("|---|---|---|---|---|")
    for p in pages:
        A(f"| {p['code']} | {p['name']} | {p['path']} | {p['kind']} | {p['desc'].replace('|', chr(92)+'|')} |")
    A("")
    A("## 五、逐页拆解")
    A("")
    for s in data.SECTIONS:
        A(f"### {s['num']}. {s['title']}")
        A("")
        A(s["intro"])
        A("")
        for p in s["pages"]:
            A(f"#### {p['code']} · {p['name']}")
            A("")
            A(f"- **路径**：{p['path']}")
            A(f"- **类型**：{p['kind']}")
            A("")
            if p.get("img"):
                A(f"![{p['name']}]({prefix}{p['img']}.jpg)")
                A("")
                A(f"*{p['name']} · 实机截图*")
            else:
                A("*未提供截图*")
            A("")
            A(f"**页面说明**：{p['desc']}")
            A("")
            A("**要点**：")
            A("")
            for x in p["points"]:
                A(f"- {x}")
            A("")
            A(f"**跳转**：{p['next']}　　**限制**：{p['limit']}")
            A("")
    A("## 六、功能清单表")
    A("")
    A("| " + " | ".join(data.CLEAN[0]) + " |")
    A("|" + "---|" * len(data.CLEAN[0]))
    for row in data.CLEAN[1:]:
        A("| " + " | ".join(c.replace("|", "\\|") for c in row) + " |")
    A("")
    A("## 七、技术观察")
    A("")
    A("| 维度 | 结论 |")
    A("|---|---|")
    for k, v in data.TECH:
        A(f"| {k} | {v.replace('|', chr(92)+'|')} |")
    A("")
    A("## 八、产品判断")
    A("")
    for t, d in data.OBSERVE:
        A(f"### {t}")
        A("")
        A(d)
        A("")
    A("## 九、调研方法与安全边界")
    A("")
    for m in data.METHOD:
        A(f"- {m}")
    A("")
    A(f"> {getattr(data, 'NOTE', '')}")
    A("")
    A("---")
    A(getattr(data, "FOOTER", ""))

    return "\n".join(L)


def build_md(data, root, prefix, out_name, overwrite=False):
    root = resolve_project_root(root)
    _validate_report_data(data)
    target = resolve_project_path(root, out_name, "Markdown output")
    if target.suffix.casefold() != ".md":
        raise ValueError("Markdown output filename must use the .md extension")
    content = _render_md(data, root, prefix, target.name)
    _write_outputs(root, {target: content}, overwrite)
    return str(target)


def build(data, root=".", out_html=None, img_dir=None, overwrite=False):
    root = resolve_project_root(root)
    pages = _validate_report_data(data)
    folder = _prepare_image_dir(data, root, pages, img_dir)

    html_candidate = root / (data.SLUG + ".html") if out_html is None else out_html
    html_target = resolve_project_path(root, html_candidate, "HTML output")
    if html_target.suffix.casefold() != ".html":
        raise ValueError("HTML output filename must use the .html extension")
    _safe_component(html_target.name, "HTML output filename")
    md_target = resolve_project_path(root, root / (data.SLUG + ".md"), "Markdown output")
    feishu_target = resolve_project_path(root, root / "feishu_doc.md", "Feishu Markdown output")
    targets = [html_target, md_target, feishu_target]
    md_prefix = "" if folder == "." else folder.rstrip("/") + "/"
    feishu_prefix = "@./" if folder == "." else "@./" + folder.rstrip("/") + "/"
    contents = {
        html_target: _render_html(data, str(root), folder),
        md_target: _render_md(data, root, md_prefix, md_target.name),
        feishu_target: _render_md(data, root, feishu_prefix, feishu_target.name),
    }
    written = _write_outputs(root, contents, overwrite)
    for path in written:
        print(f"{path}  {path.stat().st_size / 1048576:.2f} MB")
    return tuple(str(path) for path in written)
