#!/usr/bin/env python3
"""Build the capstone PDF from its Markdown source using ReportLab."""
from pathlib import Path
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Preformatted, KeepTogether,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "reports" / "capstone-report.md"
OUTPUT = ROOT / "reports" / "capstone-report.pdf"
NAVY = colors.HexColor("#12304A")
TEAL = colors.HexColor("#087E8B")
PALE = colors.HexColor("#EAF2F6")
INK = colors.HexColor("#243746")


def inline_markup(text):
    code_spans = []
    def hold_code(match):
        code_spans.append(match.group(1))
        return f"CODEPLACEHOLDER{len(code_spans)-1}END"
    text = re.sub(r"`([^`]+)`", hold_code, text.strip())
    text = escape(text)
    text = re.sub(r"(https?://[^\s,;]+)", r'<link href="\1" color="#087E8B">\1</link>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", text)
    for index, code in enumerate(code_spans):
        markup = f'<font name="Courier" color="#075985">{escape(code)}</font>'
        text = text.replace(f"CODEPLACEHOLDER{index}END", markup)
    return text


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=27, leading=33, textColor=NAVY, alignment=TA_CENTER, spaceAfter=22))
styles.add(ParagraphStyle(name="CoverSub", parent=styles["Normal"], fontSize=14, leading=20, textColor=TEAL, alignment=TA_CENTER, spaceAfter=16))
styles.add(ParagraphStyle(name="Meta", parent=styles["Normal"], fontSize=10, leading=16, textColor=INK, alignment=TA_CENTER))
styles.add(ParagraphStyle(name="H1x", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=18, leading=23, textColor=NAVY, spaceBefore=13, spaceAfter=8, keepWithNext=True))
styles.add(ParagraphStyle(name="H2x", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=13, leading=17, textColor=TEAL, spaceBefore=10, spaceAfter=5, keepWithNext=True))
styles.add(ParagraphStyle(name="H3x", parent=styles["Heading3"], fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=NAVY, spaceBefore=8, spaceAfter=4, keepWithNext=True))
styles.add(ParagraphStyle(name="Bodyx", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.2, leading=13.2, textColor=INK, spaceAfter=6, splitLongWords=1, allowWidows=0, allowOrphans=0))
styles.add(ParagraphStyle(name="Bulletx", parent=styles["Bodyx"], leftIndent=14, firstLineIndent=-8, bulletIndent=2, spaceAfter=3))
styles.add(ParagraphStyle(name="Cell", parent=styles["BodyText"], fontName="Helvetica", fontSize=7.5, leading=10, textColor=INK, splitLongWords=1))
styles.add(ParagraphStyle(name="CellHead", parent=styles["Cell"], fontName="Helvetica-Bold", textColor=colors.white))
styles.add(ParagraphStyle(name="CodeBox", parent=styles["Code"], fontName="Courier", fontSize=8, leading=11, leftIndent=8, rightIndent=8, borderColor=colors.HexColor("#D3E1E8"), borderWidth=0.5, borderPadding=7, backColor=PALE, spaceBefore=4, spaceAfter=9))


def page_chrome(canvas, doc):
    canvas.saveState()
    w, h = letter
    canvas.setStrokeColor(colors.HexColor("#D7E2E8"))
    canvas.line(0.65 * inch, 0.55 * inch, w - 0.65 * inch, 0.55 * inch)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#607987"))
    canvas.drawString(0.67 * inch, 0.37 * inch, "Northstar Books | Cybersecurity Capstone")
    canvas.drawRightString(w - 0.67 * inch, 0.37 * inch, f"Page {doc.page}")
    if doc.page > 1:
        canvas.setFont("Helvetica-Bold", 8)
        canvas.setFillColor(TEAL)
        canvas.drawString(0.67 * inch, h - 0.43 * inch, "SMALL BUSINESS NETWORK DEFENSE")
    canvas.restoreState()


class ReportDoc(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(str(filename), pagesize=letter, rightMargin=0.67*inch, leftMargin=0.67*inch, topMargin=0.7*inch, bottomMargin=0.72*inch, title="Small Business Network Defense Capstone", author="Student project")
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="normal", leftPadding=0, rightPadding=0, topPadding=0.05*inch, bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="main", frames=frame, onPage=page_chrome)])


def is_table_separator(line):
    cells = [x.strip() for x in line.strip().strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", x) for x in cells)


def parse_markdown(text):
    lines = text.splitlines()
    story = []
    i = 0
    cover = True
    in_code = False
    code = []
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            if in_code:
                story.append(Preformatted("\n".join(code), styles["CodeBox"]))
                code, in_code = [], False
            else:
                in_code = True
            i += 1
            continue
        if in_code:
            code.append(line)
            i += 1
            continue
        if not line.strip():
            i += 1
            continue
        if line.strip() == "---":
            story.append(Spacer(1, 5))
            i += 1
            continue
        if line.startswith("|") and i + 1 < len(lines) and is_table_separator(lines[i+1]):
            raw = [line]
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                raw.append(lines[i]); i += 1
            parsed = [[x.strip() for x in row.strip().strip("|").split("|")] for row in raw]
            n = max(map(len, parsed))
            data = []
            for ri, row in enumerate(parsed):
                row += [""] * (n-len(row))
                style = "CellHead" if ri == 0 else "Cell"
                data.append([Paragraph(inline_markup(x), styles[style]) for x in row])
            usable = letter[0] - 1.34*inch
            widths = [usable/n]*n
            if n == 2:
                widths = [usable*0.30, usable*0.70]
            elif n == 3:
                widths = [usable*0.22, usable*0.24, usable*0.54]
            elif n == 4:
                widths = [usable*0.19, usable*0.18, usable*0.28, usable*0.35]
            tab = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
            tab.setStyle(TableStyle([
                ("BACKGROUND", (0,0), (-1,0), NAVY),
                ("BACKGROUND", (0,1), (-1,-1), colors.white),
                ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, PALE]),
                ("GRID", (0,0), (-1,-1), 0.35, colors.HexColor("#C6D5DC")),
                ("VALIGN", (0,0), (-1,-1), "TOP"),
                ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5),
                ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4),
            ]))
            story += [Spacer(1, 3), tab, Spacer(1, 7)]
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", line)
        if m:
            level, title = len(m.group(1)), m.group(2)
            if cover and level == 1:
                story.extend([Spacer(1, 1.35*inch), Paragraph(inline_markup(title), styles["CoverTitle"])])
            else:
                story.append(Paragraph(inline_markup(title), styles[{1:"H1x",2:"H2x",3:"H3x"}[level]]))
            i += 1
            continue
        if line.startswith("**") and line.endswith("**"):
            txt = re.sub(r"\*\*", "", line)
            if cover:
                story.append(Paragraph(inline_markup(txt), styles["CoverSub"]))
            else:
                story.append(Paragraph(inline_markup(txt), styles["Bodyx"]))
            i += 1
            continue
        if line.startswith("- "):
            story.append(Paragraph("&#8226; " + inline_markup(line[2:]), styles["Bulletx"]))
            i += 1
            continue
        if re.match(r"^\d+\.\s", line):
            story.append(Paragraph(inline_markup(line), styles["Bodyx"]))
            i += 1
            continue
        if line.startswith("**") or line.startswith("_"):
            pass
        story.append(Paragraph(inline_markup(line), styles["Meta"] if cover else styles["Bodyx"]))
        if cover and ("Prepared:" in line or "Project repository:" in line):
            if "Project repository:" in line:
                story.append(Spacer(1, 0.55*inch))
                story.append(Paragraph("Prepared for course review", styles["Meta"]))
                story.append(PageBreak())
                cover = False
        i += 1
    return story


def main():
    source = SOURCE.read_text(encoding="utf-8")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    ReportDoc(OUTPUT).build(parse_markdown(source))
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    main()
