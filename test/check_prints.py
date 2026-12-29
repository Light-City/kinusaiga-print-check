"""Inspect physical PDF geometry and workshop links. Run with Python and pypdf."""
from pathlib import Path

from pypdf import PdfReader
from pypdf.generic import ContentStream

PRINT = Path(__file__).resolve().parents[1] / "print"
POINTS_PER_MM = 72 / 25.4


def almost(actual, expected):
    assert abs(actual / POINTS_PER_MM - expected) < .001, (actual, expected)


def check(suffix, width, height):
    doc = PdfReader(PRINT / f"print-check-{suffix}.pdf")
    assert len(doc.pages) == 1
    page = doc.pages[0]
    almost(float(page.mediabox.width), width)
    almost(float(page.mediabox.height), height)
    commands = ContentStream(page.get_contents(), doc).operations
    rectangles = []
    lengths = []
    for values, name in commands:
        if name == b"cm":
            assert values[:4] == [1, 0, 0, 1], "unexpected scaling or rotation"
        elif name == b"re":
            rectangles.append(tuple(map(float, values[2:])))
        elif name == b"m":
            start_x, start_y = map(float, values)
        elif name == b"l":
            end_x, end_y = map(float, values)
            if start_y == end_y:
                lengths.append(end_x - start_x)
    assert len(rectangles) == 5
    for (w, h), (expected_w, expected_h) in zip(
            rectangles, [(25, 25), (36, 4), (36, 6), (36, 8), (36, 10)]):
        almost(w, expected_w)
        almost(h, expected_h)
    almost(min(lengths, key=lambda n: abs(n - 100 * POINTS_PER_MM)), 100)
    links = [a.get_object()["/A"]["/URI"] for a in page["/Annots"]]
    assert len(links) == 2
    assert links[0] == "https://light-city.github.io/kinusaiga-print-check/"
    assert links[1].startswith("https://kinumaker.com/guides/kinusaiga-pattern-from-photo/")
    print(f"{suffix} OK | {width} x {height} mm | 25 mm square | 100 mm ruler | 4 swatches | 2 links")


if __name__ == "__main__":
    check("a4", 210, 297)
    check("letter", 215.9, 279.4)
