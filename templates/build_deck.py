"""Portfolio deck builder (16:9 HTML -> PDF).

usage:  python build_deck.py <content.json> <out_dir> [--font-dir DIR]

content.json 형식은 samples/sample_ko.json 을 참고하세요.
페이지 type: cover, toc_axes, toc_row, divider, cards3, structure, screen,
             definition, verify, closing, appendix
다른 페이지 id 를 {id} 로 쓰면 그 페이지의 쪽 번호로 바뀝니다.
"""
import json, pathlib, re, subprocess, sys

from playwright.sync_api import sync_playwright

FONT_CDN = "https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/woff2/"


def font_css(font_dir=None):
    base = (pathlib.Path(font_dir).resolve().as_uri() + "/") if font_dir else FONT_CDN
    faces = [("Regular", 400), ("Medium", 500), ("SemiBold", 600), ("Bold", 700), ("ExtraBold", 800), ("Black", 900)]
    css = "".join(f"@font-face{{font-family:'PT';src:url('{base}Pretendard-{n}.woff2') format('woff2');font-weight:{w};}}" for n, w in faces)
    return css + "*{font-family:'PT','Pretendard',sans-serif;word-break:keep-all;}"


CSS = """
@page { size:338.67mm 190.5mm; margin:0; }
* { box-sizing:border-box; margin:0; padding:0; }
html, body { overflow:hidden; }
:root { --accent:#2F6FE0; --accent-soft:#E9F0FD; --accent-ink:#11439B; --ink:#15171A; --body:#44484F;
  --muted:#787D86; --line:#E2E6EB; --surface:#F4F6F9; }
body { width:338.67mm; height:189.5mm; color:var(--ink); background:#fff; padding:13mm 20mm 12mm;
  position:relative; display:flex; flex-direction:column; }
a { color:inherit; }
.eyebrow { display:flex; align-items:center; gap:3mm; font-size:11pt; font-weight:800; }
.eyebrow i { width:4mm; height:4mm; background:var(--accent); border-radius:.8mm; }
h1 { font-size:25pt; font-weight:800; line-height:1.28; letter-spacing:-.03em; margin-top:6mm; }
h1 em { font-style:normal; color:var(--accent); }
.lead { font-size:12pt; line-height:1.55; color:var(--body); margin-top:4mm; }
.stage { flex:1 1 auto; min-height:0; margin-top:8mm; margin-bottom:6mm; }
.judge { margin-top:auto; display:grid; grid-template-columns:24mm 1fr; gap:6mm; background:var(--accent-soft);
  border-radius:3mm; padding:5.5mm 7mm; }
.judge .k { font-size:11pt; font-weight:800; color:var(--accent); }
.judge .v { font-size:13pt; line-height:1.55; color:#2A2E34; }
.judge .v b { color:var(--ink); font-weight:800; }
.pn { position:absolute; right:20mm; bottom:8mm; font-size:10pt; font-weight:700; color:var(--muted); }
.lab { font-size:11pt; font-weight:800; color:var(--muted); letter-spacing:.06em; }

/* cover */
.cover .eyebrow { color:var(--muted); letter-spacing:.14em; } .cover .eyebrow i { display:none; }
.cover h1 { font-size:50pt; line-height:1.28; letter-spacing:-.04em; margin-top:30mm; }
.cover .sub { font-size:15pt; color:var(--body); margin-top:7mm; }
.cover .foot { margin-top:auto; display:flex; gap:10mm; border-top:1px solid var(--line); padding-top:6mm; font-size:12pt; color:var(--body); }
.cover .foot b { color:var(--ink); font-weight:800; }

/* toc */
.axes { display:grid; grid-template-columns:1fr 1fr; gap:8mm; }
.axes .ax { font-size:17pt; font-weight:800; padding-bottom:3mm; border-bottom:1.5px solid var(--ink); }
.axes .ax small { display:block; font-size:11pt; font-weight:400; color:var(--muted); margin-top:1.2mm; }
.pj { display:grid; grid-template-columns:14mm 1fr 18mm; gap:4mm; padding:4.5mm 0; border-bottom:1px solid var(--line); }
.pj .no { font-size:20pt; font-weight:900; color:var(--accent); line-height:1; }
.pj b { display:block; font-size:14pt; font-weight:800; }
.pj span { display:block; font-size:11.5pt; color:var(--body); margin-top:1.4mm; line-height:1.5; }
.pj ul { margin:2.5mm 0 0 4.5mm; } .pj li { font-size:11.5pt; color:var(--body); line-height:1.7; }
.pj .pg { text-align:right; font-size:11pt; font-weight:700; color:var(--muted); padding-top:1mm; }
.tocfoot { margin-top:auto; font-size:11pt; color:var(--muted); }
.rowcards { display:grid; gap:6mm; }
.rc { border:1px solid var(--line); border-radius:3mm; padding:7mm 6mm; display:flex; flex-direction:column; }
.rc .no { font-size:24pt; font-weight:900; color:var(--accent); line-height:1; }
.rc b { font-size:15pt; font-weight:800; margin-top:5mm; } .rc small { font-size:11pt; color:var(--muted); margin-top:1.5mm; }
.rc span { font-size:12pt; color:var(--body); line-height:1.55; margin-top:4mm; }
.rc .pg { margin-top:auto; padding-top:5mm; font-size:11pt; font-weight:700; color:var(--muted); }

/* divider */
body.dv { background:var(--accent); color:#fff; padding-top:16mm; }
.dv .pnum { font-size:30pt; font-weight:900; color:rgba(255,255,255,.55); line-height:1; margin-bottom:5mm; }
.dv .eyebrow { color:rgba(255,255,255,.85); } .dv .eyebrow i { display:none; }
.dv .pname { font-size:46pt; font-weight:900; letter-spacing:-.035em; line-height:1.15; margin-top:3mm; }
.dv h1 { color:#fff; font-size:19pt; font-weight:700; margin-top:5mm; }
.dv .grid { margin-top:8mm; display:grid; grid-template-columns:1fr 104mm; gap:12mm; }
.dv .t { font-size:11pt; font-weight:800; color:rgba(255,255,255,.7); margin-bottom:2.5mm; }
.dv .i { display:grid; grid-template-columns:8mm 1fr; padding:4mm 0; border-top:1px solid rgba(255,255,255,.3); }
.dv .i i { font-style:normal; font-size:11pt; font-weight:800; color:rgba(255,255,255,.7); padding-top:1mm; }
.dv .i b { font-size:15pt; font-weight:800; line-height:1.4; }
.dv .i small { display:block; font-size:11pt; color:rgba(255,255,255,.8); margin-top:1.2mm; font-weight:400; }
.dv .did { background:rgba(255,255,255,.12); border-radius:3mm; padding:6mm 6.5mm; align-self:start; }
.dv .did .x { font-size:11.5pt; color:rgba(255,255,255,.9); line-height:1.55; padding:1.6mm 0; }
.dv .meta { margin-top:auto; font-size:11pt; color:rgba(255,255,255,.8); line-height:1.7; }
.dv .meta b { color:#fff; } .dv .pn { color:rgba(255,255,255,.7); }

/* cards3 */
.c3 { display:grid; grid-template-columns:repeat(3,1fr); gap:6mm; }
.card { border:1px solid var(--line); border-radius:3mm; padding:6mm; }
.card.end { border:1.4px solid var(--accent); } .card.end .lab { color:var(--accent); }
.card b.t { display:block; font-size:14.5pt; font-weight:800; line-height:1.3; margin:2.5mm 0 3.5mm; }
.card .x { font-size:11pt; color:var(--body); line-height:1.55; padding:1.4mm 0; }
.card .x b { color:var(--ink); font-weight:700; }
.card .num { font-size:30pt; font-weight:900; color:var(--accent); line-height:1.1; margin-top:2mm; }

/* structure */
.st { display:grid; grid-template-columns:30mm 1fr; gap:3mm 4mm; }
.st .who b { display:block; font-size:12pt; font-weight:800; } .st .who span { font-size:11pt; color:var(--muted); }
.st .cells { display:grid; gap:3mm; }
.cell { background:var(--surface); border-radius:2mm; padding:3mm 3.5mm; }
.cell.mine { background:#fff; box-shadow:inset 0 0 0 1.4px var(--accent); }
.cell b { display:block; font-size:11.5pt; font-weight:800; } .cell span { display:block; font-size:11pt; color:var(--body); margin-top:1mm; line-height:1.4; }
.stnote { font-size:11pt; color:var(--muted); margin-top:3mm; }

/* screen */
.scr { display:grid; grid-template-columns:62% 1fr; gap:8mm; align-items:start; }
.scr img { width:100%; max-height:92mm; object-fit:cover; object-position:top left; border:1px solid var(--line); border-radius:2.5mm; display:block; }
.scr ul { margin-left:4.5mm; } .scr li { font-size:11.5pt; color:var(--body); line-height:1.6; margin-bottom:2.5mm; }
.scr li b { color:var(--ink); }
.stats { display:flex; gap:3mm; margin-top:4mm; }
.stats div { background:var(--surface); border-radius:2mm; padding:3mm 4mm; font-size:11pt; color:var(--body); }
.stats div b { display:block; font-size:14pt; color:var(--ink); }

/* definition */
.def .r { display:grid; grid-template-columns:12mm 50mm 1fr auto; align-items:center; gap:4mm; padding:3.2mm 0; border-bottom:1px solid var(--line); }
.def .n { font-size:11pt; font-weight:800; color:var(--muted); } .def b { font-size:14pt; font-weight:800; }
.def span { font-size:12pt; color:var(--body); }
.def code { font-family:ui-monospace,Menlo,monospace; font-size:11.5pt; font-weight:700; color:var(--accent); background:var(--accent-soft); padding:1.5mm 3mm; border-radius:1.5mm; }

/* verify */
.vf { display:grid; grid-template-columns:52mm 1fr 76mm; gap:6mm; }
.vf .col { border:1px solid var(--line); border-radius:3mm; padding:6mm; }
.vf .col.after { background:var(--accent-soft); border-color:var(--accent-soft); }
.vf .col.after .lab { color:var(--accent); }
.vf .b { font-size:12pt; font-weight:700; padding:3mm 0; }
.vf .a { display:grid; grid-template-columns:20mm 1fr; gap:3mm; padding:2.5mm 0; }
.vf .a i { font-style:normal; font-size:11pt; font-weight:800; color:var(--accent); }
.vf .a b { display:block; font-size:12.5pt; } .vf .a span { font-size:11pt; color:var(--body); }
.vf .r { padding:2mm 0; } .vf .r .k { font-size:11pt; color:var(--body); }
.vf .r .v { font-size:20pt; font-weight:900; color:var(--accent); } .vf .r .v s { font-size:12pt; font-weight:600; color:var(--muted); text-decoration:none; margin-right:2mm; }

/* closing */
.end2 { display:grid; grid-template-columns:1fr 1fr; gap:8mm; }
.end2 .c { border:1px solid var(--line); border-radius:3mm; padding:7mm; }
.end2 .ax { font-size:16pt; font-weight:800; margin-bottom:3mm; }
.end2 .x { font-size:12pt; color:var(--body); line-height:1.6; padding:2mm 0; border-top:1px solid var(--line); }
.ways { margin-top:6mm; display:grid; gap:4mm; background:var(--surface); border-radius:3mm; padding:5.5mm 7mm; }
.ways b { font-size:12.5pt; font-weight:800; } .ways span { display:block; font-size:11pt; color:var(--body); margin-top:1mm; line-height:1.45; }

/* appendix */
.ap1 { margin-top:8mm; display:grid; grid-template-columns:200mm 1fr; gap:10mm; align-items:center; }
.ap1 img { width:100%; border-radius:3mm; display:block; }
.ap1 .d { font-size:14pt; line-height:1.65; color:var(--body); }
.ap1 .lk { font-size:13pt; font-weight:800; border-top:1.5px solid var(--ink); padding-top:4mm; margin-top:7mm; }
.ap1 .lk a { display:block; font-size:11pt; font-weight:600; color:var(--accent); margin-top:1.8mm; word-break:break-all; }
.ap1 .note { font-size:11pt; color:var(--muted); line-height:1.6; margin-top:6mm; }
"""

# 11pt 바닥 + 본문 영역 자동 맞춤 (portfolio-deck-html 5장)
FIT_JS = """<script>
window.addEventListener('load', function(){
  var tw=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),n;
  while(n=tw.nextNode()){ if(!n.textContent.trim())continue; var el=n.parentElement;
    if(el.closest('.pn'))continue; if(parseFloat(getComputedStyle(el).fontSize)<14.67) el.style.fontSize='11pt'; }
  var st=document.querySelector('.stage'); if(!st) return;
  var w=document.createElement('div'); w.style.transformOrigin='top left';
  while(st.firstChild) w.appendChild(st.firstChild); st.appendChild(w);
  var H=st.clientHeight, W=st.clientWidth, lo=1, hi=1.45;
  function ok(z){ w.style.zoom=z; w.style.width=(W/z)+'px'; return w.getBoundingClientRect().height<=H+1 && w.scrollWidth<=W/z+2; }
  if(!ok(1)){ ok(1); document.body.dataset.fit='over'; return; }
  for(var i=0;i<14;i++){ var m=(lo+hi)/2; if(ok(m)) lo=m; else hi=m; }
  ok(lo); document.body.dataset.fit=lo.toFixed(2);
});
</script>"""


def esc(s):
    return s  # 콘텐츠에 간단한 <b>, <em>, <br> 를 허용합니다


def judge(j):
    return f'<div class="judge"><div class="k">{j.get("label","나의 판단")}</div><div class="v">{j["text"]}</div></div>' if j else ""


def head(p):
    out = f'<div class="eyebrow"><i></i>{p["eyebrow"]}</div><h1>{p["title"]}</h1>'
    if p.get("lead"):
        out += f'<div class="lead">{p["lead"]}</div>'
    return out


def lines(xs):
    return "".join(f'<div class="x">{x}</div>' for x in xs)


def r_cover(p):
    contacts = "".join(f"<span>{c}</span>" for c in p.get("contacts", []))
    sub = f'<div class="sub">{p["sub"]}</div>' if p.get("sub") else ""
    return "cover", f'<div class="eyebrow"><i></i>{p.get("eyebrow","PORTFOLIO")}</div><h1>{p["title"]}</h1>{sub}<div class="foot"><b>{p["name"]}</b>{contacts}</div>'


def r_toc_axes(p):
    cols = ""
    for ax in p["axes"]:
        rows = ""
        for it in ax["items"]:
            ul = "<ul>" + "".join(f"<li>{b}</li>" for b in it.get("bullets", [])) + "</ul>" if it.get("bullets") else ""
            rows += f'<div class="pj"><div class="no">{it["no"]}</div><div><b>{it["name"]}</b><span>{it["line"]}</span>{ul}</div><div class="pg">{it["pages"]}</div></div>'
        cols += f'<div><div class="ax">{ax["title"]}<small>{ax.get("desc","")}</small></div>{rows}</div>'
    foot = f'<div class="tocfoot">{p["foot"]}</div>' if p.get("foot") else ""
    return "", f'<div class="eyebrow"><i></i>{p.get("eyebrow","CONTENTS")}</div><h1>{p["title"]}</h1><div class="stage"><div class="axes">{cols}</div></div>{foot}'


def r_toc_row(p):
    n = len(p["items"])
    cards = "".join(f'<div class="rc"><div class="no">{it["no"]}</div><b>{it["name"]}</b><small>{it.get("kind","")}</small><span>{it["line"]}</span><div class="pg">{it["pages"]}</div></div>' for it in p["items"])
    foot = f'<div class="tocfoot" style="margin-top:6mm">{p["foot"]}</div>' if p.get("foot") else ""
    return "", f'<div class="eyebrow"><i></i>{p.get("eyebrow","CONTENTS")}</div><h1>{p["title"]}</h1><div class="stage"><div class="rowcards" style="grid-template-columns:repeat({n},1fr)">{cards}</div></div>{foot}'


def r_divider(p):
    chg = "".join(f'<div class="i"><i>{k+1:02d}</i><div><b>{c[0]}</b>{"<small>"+c[1]+"</small>" if len(c)>1 and c[1] else ""}</div></div>' for k, c in enumerate(p["changed"]))
    did = lines(p.get("did", []))
    return "dv", (f'<div class="pnum">{p["no"]}</div><div class="eyebrow"><i></i>PROJECT · {p["kind"]}</div>'
                  f'<div class="pname">{p["name"]}</div><h1>{p["line"]}</h1>'
                  f'<div class="grid"><div><div class="t">{p.get("changed_label","바뀐 것")}</div>{chg}</div>'
                  f'<div class="did"><div class="t">{p.get("did_label","한 일")}</div>{did}</div></div>'
                  f'<div class="meta">{p.get("meta","")}</div>')


def r_cards3(p):
    cards = ""
    for k, c in enumerate(p["cards"]):
        end = " end" if c.get("end", k == len(p["cards"]) - 1) else ""
        num = f'<div class="num">{c["num"]}</div>' if c.get("num") else ""
        cards += f'<div class="card{end}"><div class="lab">{c["label"]}</div>{num}<b class="t">{c["title"]}</b>{lines(c.get("lines", []))}</div>'
    return "", head(p) + f'<div class="stage"><div class="c3">{cards}</div></div>' + judge(p.get("judge"))


def r_structure(p):
    body = ""
    for row in p["rows"]:
        cells = "".join(f'<div class="cell{" mine" if c.get("mine") else ""}"><b>{c["t"]}</b><span>{c.get("d","")}</span></div>' for c in row["cells"])
        body += f'<div class="who"><b>{row["label"]}</b><span>{row.get("sub","")}</span></div><div class="cells" style="grid-template-columns:repeat({len(row["cells"])},1fr)">{cells}</div>'
    note = f'<div class="stnote">{p["note"]}</div>' if p.get("note") else ""
    return "", head(p) + f'<div class="stage"><div class="st">{body}</div>{note}</div>' + judge(p.get("judge"))


def r_screen(p):
    li = "".join(f"<li>{x}</li>" for x in p.get("did", []))
    stats = "<div class='stats'>" + "".join(f"<div><b>{a}</b>{b}</div>" for a, b in p.get("stats", [])) + "</div>" if p.get("stats") else ""
    return "", head(p) + f'<div class="stage"><div class="scr"><img src="{p["image"]}"><div><div class="lab" style="margin-bottom:3mm">{p.get("did_label","한 일")}</div><ul>{li}</ul>{stats}</div></div></div>' + judge(p.get("judge"))


def r_definition(p):
    rows = "".join(f'<div class="r"><div class="n">{k+1:02d}</div><b>{r[0]}</b><span>{r[1]}</span>{"<code>"+r[2]+"</code>" if len(r)>2 else ""}</div>' for k, r in enumerate(p["rows"]))
    return "", head(p) + f'<div class="stage"><div class="def">{rows}</div></div>' + judge(p.get("judge"))


def r_verify(p):
    b = "".join(f'<div class="b">{x}</div>' for x in p["before"])
    a = "".join(f'<div class="a"><i>{c[0]}</i><div><b>{c[1]}</b><span>{c[2]}</span></div></div>' for c in p["changes"])
    r = "".join(f'<div class="r"><div class="k">{x[0]}</div><div class="v"><s>{x[1]}</s>{x[2]}</div></div>' for x in p["after"])
    L = p.get("labels", ["BEFORE", "바꾼 기준", "AFTER"])
    return "", head(p) + (f'<div class="stage"><div class="vf"><div class="col"><div class="lab">{L[0]}</div>{b}</div>'
                          f'<div class="col"><div class="lab">{L[1]}</div>{a}</div><div class="col after"><div class="lab">{L[2]}</div>{r}</div></div></div>') + judge(p.get("judge"))


def r_closing(p):
    cols = "".join(f'<div class="c"><div class="ax">{ax["title"]}</div>{lines(ax["lines"])}</div>' for ax in p["axes"])
    ways = ""
    if p.get("ways"):
        ways = f'<div class="ways" style="grid-template-columns:28mm repeat({len(p["ways"])},1fr)"><div class="lab">{p.get("ways_label","일할 때<br>지키는 것")}</div>' + "".join(f"<div><b>{w[0]}</b><span>{w[1]}</span></div>" for w in p["ways"]) + "</div>"
    return "", f'<div class="eyebrow"><i></i>{p["eyebrow"]}</div><h1>{p["title"]}</h1><div class="stage" style="margin-bottom:9mm"><div class="end2">{cols}</div>{ways}</div>'


def r_appendix(p):
    return "", (f'<div class="eyebrow"><i></i>{p["eyebrow"]}</div><h1>{p["title"]}</h1>'
                f'<div class="ap1"><img src="{p["image"]}"><div><div class="d">{p["desc"]}</div>'
                f'<div class="lk">{p.get("link_title","")}<a href="{p["url"]}">{p["url"].replace("https://","")}</a></div>'
                f'<div class="note">{p.get("note","")}</div></div></div>')


RENDER = {k[2:]: v for k, v in globals().items() if k.startswith("r_")}


def build(content_path, out_dir, font_dir=None):
    data = json.loads(pathlib.Path(content_path).read_text(encoding="utf-8"))
    base = pathlib.Path(content_path).parent.resolve()
    out = pathlib.Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("p*.*"):
        f.unlink()
    pages = data["pages"]
    pos = {p.get("id", f"_{i}"): f"{i+1:02d}" for i, p in enumerate(pages)}
    fcss = font_css(font_dir)
    files = []
    for i, p in enumerate(pages):
        no = f"{i+1:02d}"
        cls, body = RENDER[p["type"]](p)
        pn = "" if p["type"] == "cover" else f'<div class="pn">{no}</div>'
        html = (f'<!doctype html><html lang="{data.get("lang","ko")}"><head><meta charset="utf-8"><base href="{base.as_uri()}/">'
                f'<style>{fcss}{CSS}</style></head><body class="{cls}">{body}{pn}{FIT_JS}</body></html>')
        for k, v in pos.items():
            html = html.replace("{" + k + "}", v)
        f = out / f"p{no}.html"; f.write_text(html, encoding="utf-8"); files.append(f)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for f in files:
            pg = b.new_page(); pg.goto(f.as_uri()); pg.wait_for_timeout(900)
            fit = pg.evaluate("document.body.dataset.fit || '-'")
            pg.pdf(path=str(f.with_suffix(".pdf")), print_background=True, prefer_css_page_size=True); pg.close()
            print(f.name, "fit", fit)
        b.close()
    bad = [f.name for f in files if "Pages:           1" not in subprocess.run(["pdfinfo", str(f.with_suffix(".pdf"))], capture_output=True, text=True).stdout]
    result = out / f'{data.get("name","deck")}_{len(files)}p.pdf'
    subprocess.run(["pdfunite", *[str(f.with_suffix(".pdf")) for f in files], str(result)], check=True)
    print("pages", len(files), "overflow", bad, "->", result)
    return result


if __name__ == "__main__":
    args = sys.argv[1:]
    fd = None
    if "--font-dir" in args:
        i = args.index("--font-dir"); fd = args[i + 1]; del args[i:i + 2]
    build(args[0], args[1], fd)
