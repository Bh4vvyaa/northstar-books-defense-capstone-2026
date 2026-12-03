#!/usr/bin/env python3
"""Combine the capstone report and supporting lab files into one PDF."""
from pathlib import Path
import re
import textwrap
from xml.sax.saxutils import escape

from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted, PageBreak, KeepTogether

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports" / "capstone-report.pdf"
APPENDIX = ROOT / "reports" / "whole-lab-appendix.pdf"
OUTPUT = ROOT / "reports" / "whole-lab-submission.pdf"
NAVY = colors.HexColor("#12304A")
TEAL = colors.HexColor("#087E8B")
INK = colors.HexColor("#243746")

source_files = [
    ("Project README", ROOT / "README.md", "text"),
    ("Project design and plan", ROOT / "docs" / "plan.md", "text"),
    ("Local lab instructions", ROOT / "lab" / "README.md", "text"),
    ("Lab setup evidence", ROOT / "evidence" / "setup-summary.txt", "code"),
    ("Local DVWA test record", ROOT / "evidence" / "test-results.md", "text"),
    ("Evidence log", ROOT / "evidence" / "evidence-log.csv", "code"),
    ("Reviewed container startup log", ROOT / "evidence" / "dvwa-compose-20261203T102747Z.log", "code"),
    ("Editable capstone report source", ROOT / "reports" / "capstone-report.md", "text"),
    ("Report generator source", ROOT / "scripts" / "generate_report.py", "code"),
    ("Whole-lab PDF generator source", ROOT / "scripts" / "generate_whole_lab_pdf.py", "code"),
    ("Start lab script", ROOT / "scripts" / "start-lab.sh", "code"),
    ("Stop lab script", ROOT / "scripts" / "stop-lab.sh", "code"),
    ("Docker CLI helper", ROOT / "scripts" / "docker-cli.sh", "code"),
    ("Capture lab logs script", ROOT / "scripts" / "capture-lab-logs.sh", "code"),
    ("PDF dependency list", ROOT / "requirements.txt", "code"),
]

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="AppendixTitleX", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=21, leading=27, textColor=NAVY, spaceAfter=15))
styles.add(ParagraphStyle(name="FileTitleX", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=15, leading=19, textColor=TEAL, spaceBefore=8, spaceAfter=8, keepWithNext=True))
styles.add(ParagraphStyle(name="TextX", parent=styles["BodyText"], fontName="Helvetica", fontSize=8.7, leading=12, textColor=INK, spaceAfter=5, splitLongWords=1))
styles.add(ParagraphStyle(name="CodeX", parent=styles["Code"], fontName="Courier", fontSize=7.2, leading=9.1, textColor=INK, leftIndent=4, rightIndent=4, borderColor=colors.HexColor("#D3E1E8"), borderWidth=0.4, borderPadding=5, backColor=colors.HexColor("#F3F7F9"), spaceAfter=5))


def inline(text):
    text = escape(text.strip())
    text = re.sub(r"`([^`]+)`", r'<font name="Courier" color="#075985">\1</font>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return text


def text_blocks(text):
    blocks = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            heading = line.lstrip("# ")
            blocks.append(Paragraph(inline(heading), styles["Heading3"]))
        elif line.startswith("- "):
            blocks.append(Paragraph("&#8226; " + inline(line[2:]), styles["TextX"]))
        elif re.match(r"^\d+\.\s", line):
            blocks.append(Paragraph(inline(line), styles["TextX"]))
        elif line.startswith("|"):
            # Preserve concise tables verbatim so the complete source stays readable.
            blocks.append(Preformatted(textwrap.fill(line, 105, subsequent_indent="  "), styles["CodeX"]))
        else:
            blocks.append(Paragraph(inline(line), styles["TextX"]))
    return blocks


def page_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#D7E2E8"))
    canvas.line(0.65*inch, 0.55*inch, 7.85*inch, 0.55*inch)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#607987"))
    canvas.drawString(0.67*inch, 0.37*inch, "Whole-lab supporting files")
    canvas.drawRightString(7.83*inch, 0.37*inch, f"Appendix page {doc.page}")
    canvas.restoreState()


def build_appendix():
    doc = SimpleDocTemplate(str(APPENDIX), pagesize=letter, leftMargin=0.67*inch, rightMargin=0.67*inch, topMargin=0.68*inch, bottomMargin=0.72*inch, title="Whole Lab Supporting Files")
    story = [Spacer(1, 0.45*inch), Paragraph("Project Files and Lab Evidence", styles["AppendixTitleX"]),
             Paragraph("Supporting materials for the Small Business Network Defense Capstone", styles["TextX"]),
             Spacer(1, 10), Paragraph("This appendix combines the project guide, design plan, local lab instructions, actual setup and test evidence, evidence log, and scripts. The upstream DVWA application is a separate open-source dependency fetched by the start script; the project does not copy its full source into this document.", styles["TextX"]), PageBreak()]
    for title, path, kind in source_files:
        if not path.exists():
            continue
        story.append(Paragraph(title, styles["FileTitleX"]))
        story.append(Paragraph(f"Project file: {escape(path.relative_to(ROOT).as_posix())}", styles["TextX"]))
        content = path.read_text(encoding="utf-8").strip()
        if kind == "code":
            wrapped_lines = []
            for line in content.splitlines():
                wrapped_lines.extend(textwrap.wrap(line, width=100, subsequent_indent="  ", replace_whitespace=False, drop_whitespace=False) if len(line) > 100 else [line])
            wrapped = "\n".join(wrapped_lines)
            story.append(Preformatted(wrapped, styles["CodeX"]))
        else:
            story.extend(text_blocks(content))
        story.append(Spacer(1, 7))
    doc.build(story, onFirstPage=page_footer, onLaterPages=page_footer)
    writer = PdfWriter()
    for source in (REPORT, APPENDIX):
        if not source.exists():
            raise FileNotFoundError(source)
        for page in PdfReader(str(source)).pages:
            writer.add_page(page)
    writer.add_metadata({"/Title": "Small Business Network Defense - Whole Lab Submission", "/Author": "Student project"})
    with OUTPUT.open("wb") as f:
        writer.write(f)
    APPENDIX.unlink(missing_ok=True)
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    build_appendix()
