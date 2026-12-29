"""Rebuild both static, actual-size workshop sheets with Python and ReportLab."""
from pathlib import Path
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4, letter
from reportlab.lib.units import mm
from reportlab.pdfgen.canvas import Canvas

PRINT = Path(__file__).resolve().parent / "print"
INK = HexColor("#113c39")
RUST = HexColor("#a13b23")
SUB = HexColor("#425852")
FAINT = HexColor("#b0bcb3")
SANS, BOLD, SERIF = "Helvetica", "Helvetica-Bold", "Times-Roman"


def build(paper, size, suffix):
    width, height = size
    page = Canvas(str(PRINT / f"print-check-{suffix}.pdf"), pagesize=size,
                  invariant=1, pageCompression=1)
    page.setTitle("Kinusaiga Print Check - " + paper)
    page.setAuthor("Light-City for KinuMaker")
    # Work in a common 174 x 248 mm area, centred on both paper formats.
    page.translate((width - 174 * mm) / 2, (height - 248 * mm) / 2)

    def y(top):
        return (248 - top) * mm

    def text(x, top, value, font=SANS, points=11, colour=INK, align="left"):
        page.setFont(font, points)
        page.setFillColor(colour)
        draw = {"left": page.drawString, "right": page.drawRightString,
                "centre": page.drawCentredString}[align]
        draw(x * mm, y(top), value)

    def line(x1, y1, x2, y2, colour=INK, wt=0.55):
        page.setStrokeColor(colour)
        page.setLineWidth(wt)
        page.line(x1 * mm, y(y1), x2 * mm, y(y2))

    def rule(top):
        line(0, top, 174, top, FAINT, 0.5)

    def label(top, title):
        text(0, top, title, BOLD, 9, RUST)

    label(5, "KINUSAIGA     /     PRINT CHECK")
    text(174, 5, f"{paper}    /    1 of 1", BOLD, 9, SUB, "right")
    rule(10)
    text(0, 24, "Check the scale before you cut.", SERIF, 28)
    text(0, 33, "Print on " + paper + " at Actual size (100%). Turn off Fit to page. Use a separate ruler.", BOLD, 11)
    rule(41)

    label(51, "01     /     MEASURE BOTH SIDES")
    text(0, 62, "Is the square 25 mm each way?", SERIF, 19)
    text(0, 72, "Measure from the centre of one line to the centre of the opposite line.", SANS, 11, SUB)
    text(0, 79, "A 24 mm side means the print is at 96% on that axis.", SANS, 11, SUB)
    text(0, 86, "Check the paper setting and reprint if the size is off.", SANS, 11, SUB)
    text(0, 98, "Width", BOLD, 10)
    line(13, 99, 35, 99, SUB)
    text(37, 98, "mm", SANS, 10)
    text(59, 98, "Height", BOLD, 10)
    line(73, 99, 95, 99, SUB)
    text(97, 98, "mm", SANS, 10)
    page.setStrokeColor(INK)
    page.setLineWidth(.55)
    page.rect(136 * mm, y(86), 25 * mm, 25 * mm, stroke=1, fill=0)
    text(148.5, 75, "25 mm", BOLD, 11, INK, "centre")
    text(148.5, 94, "1 inch = 25.4 mm", SANS, 9, SUB, "centre")
    rule(107)

    label(117, "02     /     CHECK A LONGER SPAN")
    text(0, 128, "Check the full 100 mm.", SERIF, 19)
    text(0, 136, "Measure from the first tick to the last.", SANS, 11, SUB)
    line(3, 144, 103, 144)
    for i in range(101):
        length = 6 if i % 10 == 0 else 4 if i % 5 == 0 else 2
        line(3 + i, 144, 3 + i, 144 + length)
        if i % 10 == 0:
            text(3 + i, 155, str(i), SANS, 8.5, INK, "centre")
    text(127, 128, "Measured length", BOLD, 10)
    line(127, 142, 153, 142, SUB)
    text(155, 141, "mm", SANS, 10)
    text(127, 153, "Target 100 mm", SANS, 10, SUB)
    rule(164)

    label(174, "03     /     TRY A FABRIC DETAIL")
    text(0, 185, "How narrow can you tuck this fabric?", SERIF, 19)
    text(0, 193, "Trace one outline on spare foam. Test a scrap with your usual extra fabric around the edges.", SANS, 11, SUB)
    text(0, 200, "These widths are examples. Try a wider shape if the fabric bunches or the foam gives way.", SANS, 11, SUB)
    for offset, span in enumerate([4, 6, 8, 10]):
        start = 2 + 44 * offset
        page.setStrokeColor(INK)
        page.setLineWidth(.55)
        page.rect(start * mm, y(213 + span / 2), 36 * mm, span * mm, stroke=1, fill=0)
        text(start + 18, 225, f"{span} mm", BOLD, 10, INK, "centre")
    rule(232)
    text(0, 240, "Check the pattern size online", BOLD, 10)
    text(0, 246, "light-city.github.io/kinusaiga-print-check/", SANS, 9, SUB)
    text(174, 240, "Try the cat pattern", BOLD, 10, RUST, "right")
    text(174, 246, "KinuMaker.com", SANS, 9, SUB, "right")
    page.linkURL("https://light-city.github.io/kinusaiga-print-check/",
                 (0, y(248), 83 * mm, y(235)), relative=1, thickness=0)
    page.linkURL("https://kinumaker.com/guides/kinusaiga-pattern-from-photo/"
                 "?utm_source=github_pdf&utm_medium=referral&utm_campaign=print_check"
                 "&utm_content=" + suffix, (132 * mm, y(248), 174 * mm, y(235)),
                 relative=1, thickness=0)
    page.showPage()
    page.save()


if __name__ == "__main__":
    PRINT.mkdir(exist_ok=True)
    build("A4", A4, "a4")
    build("US Letter", letter, "letter")
