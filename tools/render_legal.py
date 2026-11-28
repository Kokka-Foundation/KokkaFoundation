"""Render a legal/*.md file into a branded Word document using the Foundation governance template.
usage: render_legal.py TEMPLATE.docx IN.md OUT.docx FOOTER_LABEL [compact] [KEY=VALUE ...]"""
import re, sys, zipfile
from xml.sax.saxutils import escape
TPL, MD, OUT, FOOTER = sys.argv[1:5]
rest = sys.argv[5:]
COMPACT = "compact" in rest
SUBS = dict(a.split("=", 1) for a in rest if "=" in a)
G, D, B, M = "2B6035", "1B3320", "374151", "6B7280"
SZ = 19 if COMPACT else 20
LINE = 264 if COMPACT else 288

zin = zipfile.ZipFile(TPL)
doc = zin.read("word/document.xml").decode()

def run(t, color=B, bold=False, ital=False, sz=SZ):
    rpr = ("<w:b/><w:bCs/>" if bold else "") + ("<w:i/><w:iCs/>" if ital else "") + f'<w:color w:val="{color}"/><w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>'
    return f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(t)}</w:t></w:r>'

def inline(t, color=B, sz=SZ, bold=False):
    out = []
    for tok in re.split(r"(\*\*.+?\*\*|\*[^*\s][^*]*?\*)", t):
        if not tok: continue
        if tok.startswith("**"): out.append(run(tok[2:-2], G, True, sz=sz))
        elif tok.startswith("*") and len(tok) > 2: out.append(run(tok[1:-1], color, bold, True, sz))
        else: out.append(run(tok, color, bold, sz=sz))
    return "".join(out)

def para(style, runs, ppr=""):
    return f'<w:p><w:pPr><w:pStyle w:val="{style}"/>{ppr}</w:pPr>{runs}</w:p>'

def body_p(text, ppr=""):
    return para("KokkaBody", inline(text), f'<w:spacing w:after="{90 if COMPACT else 140}" w:line="{LINE}"/>{ppr}')

def table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows if not re.match(r"^\|[\s|:]*-[\s|:-]*\|$", r.strip())]
    ncol = len(cells[0])
    sig = any("____" in c for r in cells for c in r) and ncol == 2 and not cells[0][0] == ""
    form = all(c == "" for c in cells[0])  # label/value form rows
    if form: cells = cells[1:]
    width = 9000
    if ncol == 4: widths = [500, 7300, 600, 600]
    elif form: widths = [3000, 6000]
    else: widths = [width // ncol] * ncol
    b = "nil" if (sig or form) else "single"
    borders = "".join(f'<w:{s} w:val="{b}" w:sz="4" w:color="D1D5DB"/>' for s in ["top", "left", "bottom", "right", "insideH", "insideV"])
    xml = [f'<w:tbl><w:tblPr><w:tblW w:w="{sum(widths)}" w:type="dxa"/><w:tblBorders>{borders}</w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>' + "".join(f'<w:gridCol w:w="{w}"/>' for w in widths) + "</w:tblGrid>"]
    for i, r in enumerate(cells):
        head = (i == 0 and not form) or (ncol == 4 and r[0] == "#")
        before = 260 if (sig and r[0].startswith("Signature")) else (40 if form else 30)
        xml.append('<w:tr><w:trPr><w:cantSplit/></w:trPr>')
        for j, c in enumerate(r):
            shade = '<w:shd w:val="clear" w:color="auto" w:fill="EEF5EF"/>' if head and not sig else ""
            jc = '<w:jc w:val="center"/>' if ncol == 4 and j >= 2 else ""
            txt = c.replace("**", "")
            runs = inline(c, sz=SZ) if not head else run(txt, G, True, sz=SZ)
            if form and j == 0: runs = run(txt, D, True, sz=SZ)
            xml.append(f'<w:tc><w:tcPr><w:tcW w:w="{widths[j]}" w:type="dxa"/>{shade}<w:vAlign w:val="center"/></w:tcPr><w:p><w:pPr><w:pStyle w:val="KokkaBody"/><w:spacing w:before="{before}" w:after="30" w:line="252"/>{jc}</w:pPr>{runs}</w:p></w:tc>')
        xml.append("</w:tr>")
    xml.append("</w:tbl>")
    return "".join(xml) + para("KokkaBody", "", '<w:spacing w:after="40" w:line="200"/>')

src = open(MD).read()
for k, v in SUBS.items(): src = src.replace(f"[{k}]", v)
src = re.sub(r"\[(Director name|Foundation signer)\]", "______________________", src)
lines = src.splitlines()

out = []
logo = re.search(r'<w:p><w:pPr><w:spacing w:after="320"/>.*?</w:p>', doc).group(0)
out.append(logo.replace("The Kokka Foundation", "Kokka Foundation").replace('w:after="320"', 'w:after="120"').replace('cx="1524000" cy="600075"', 'cx="1143000" cy="450056"'))
i = 0
while i < len(lines):
    l = lines[i]; s = l.strip()
    if not s: i += 1; continue
    if s.startswith("# "):
        title = s[2:]
        eyebrow = None
        j = i + 1
        while j < len(lines) and not lines[j].strip(): j += 1
        if j < len(lines) and re.fullmatch(r"\*[^*].*\*", lines[j].strip()):
            eyebrow = lines[j].strip()[1:-1]; i = j
        if eyebrow: out.append(para("KokkaEyebrow", run(eyebrow, "439458", sz=15), '<w:jc w:val="center"/>'))
        tsz = 40 if len(title) > 45 else 48
        out.append(para("KokkaTitle", run(title, D, sz=tsz), f'<w:spacing w:after="200" w:line="{tsz*11}"/><w:jc w:val="center"/>'))
        i += 1; continue
    if s.startswith("## "):
        out.append(para("KokkaHeading1", run(s[3:], G, sz=26 if COMPACT else 30), f'<w:spacing w:before="{180 if COMPACT else 300}" w:after="80"/>')); i += 1; continue
    if s.startswith("### "):
        out.append(para("KokkaHeading2", run(s[4:], G, sz=22 if COMPACT else 24), '<w:spacing w:before="200" w:after="60"/>')); i += 1; continue
    if s == "---":
        out.append('<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:color="E5E7EB" w:sz="4" w:space="1"/></w:pBdr><w:spacing w:after="120" w:before="60"/></w:pPr></w:p>'); i += 1; continue
    if s.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"): rows.append(lines[i]); i += 1
        out.append(table(rows)); continue
    m = re.match(r"^(\s*)[*-]\s+(.*)", l)
    if m:
        lvl = len(m.group(1).expandtabs(4)) // 4
        left = 360 * (lvl + 1)
        out.append(para("KokkaBody", run("•\t", G, sz=SZ) + inline(m.group(2)),
            f'<w:tabs><w:tab w:val="left" w:pos="{left}"/></w:tabs><w:spacing w:after="50" w:line="{LINE}"/><w:ind w:left="{left}" w:hanging="240"/>'))
        i += 1; continue
    buf = [s]; i += 1
    while i < len(lines) and lines[i].strip() and not re.match(r"^(\s*[*-]\s|#|\||---)", lines[i]):
        buf.append(lines[i].strip()); i += 1
    out.append(body_p(" ".join(buf), '<w:jc w:val="both"/>' if COMPACT else ""))

sect = re.search(r"<w:sectPr>.*?</w:sectPr>", doc).group(0)
if COMPACT: sect = sect.replace('w:top="1440"', 'w:top="1000"').replace('w:bottom="1440"', 'w:bottom="1100"')
doc = doc[:doc.find("<w:body>")] + "<w:body>" + "".join(out) + sect + "</w:body></w:document>"
foot = zin.read("word/footer1.xml").decode().replace("Governing document", escape(FOOTER)).replace("The Kokka Foundation", "Kokka Foundation")
title = re.search(r"^# (.+)$", src, re.M).group(1)
z = zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    data = zin.read(it.filename)
    if it.filename == "word/document.xml": data = doc.encode()
    elif it.filename == "word/footer1.xml": data = foot.encode()
    elif it.filename == "docProps/core.xml":
        c = data.decode()
        c = re.sub(r"<dc:creator>.*?</dc:creator>", f"<dc:title>{escape(title)}</dc:title><dc:creator>Kokka Foundation</dc:creator>", c)
        c = re.sub(r"<cp:lastModifiedBy>.*?</cp:lastModifiedBy>", "<cp:lastModifiedBy>Kokka Foundation</cp:lastModifiedBy>", c)
        data = c.encode()
    z.writestr(it, data)
z.close()
