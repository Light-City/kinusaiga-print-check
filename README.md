# Kinusaiga Print Check

A one-page printer test and two small calculators for no-sew fabric art. Check whether a PDF printed at its intended size and how wide a detail will be on a different board.

[**Open the calculators**](https://light-city.github.io/kinusaiga-print-check/) · [A4 test sheet](print/print-check-a4.pdf) · [US Letter test sheet](print/print-check-letter.pdf)

![Two sample fabric eyes at the relative sizes of 180 mm and 320 mm boards](sample.svg)

## At the worktable

1. Print the PDF that matches your paper at **Actual size (100%)**. Disable Fit to page. Measure the printed square in both directions with a ruler. The target is 25 × 25 mm. Check the 100 mm line too.
2. If the square is 24 mm wide, the horizontal scale is 24 ÷ 25, or **96%**. Check the paper and printer settings, then reprint. If the axes differ, a single scaling percentage cannot fix the distortion.
3. Trace a 4, 6, 8 or 10 mm test shape on spare foam. Test it with the fabric you intend to use. There is no universal minimum width.
4. Measure your actual pattern too. A different PDF viewer or paper setting can change the print scale.

## Worked example

A narrow detail measures 4.69 mm on a 180 mm board. With the same crop and proportions on a 320 mm board, its width is 4.69 × 320 ÷ 180 ≈ **8.34 mm**. The extra fabric to tuck into each groove is a separate allowance.

Try the [KinuMaker photo pattern tutorial](https://kinumaker.com/guides/kinusaiga-pattern-from-photo/?utm_source=github&utm_medium=referral&utm_campaign=print_check&utm_content=readme). In the original 23-piece cat example, the eyes are 14 and 15. Try printing one eye first. To see how simplifying a different part changes the picture, merge 9 into 8 in the ear and use Undo.

## Local use and checks

Open `index.html` in a browser. Both calculators work offline. The page has no third-party dependencies, analytics scripts, build step or upload service. Measurements stay in the browser.

The JavaScript tests need Node.js 18 or later. The optional PDF generator and geometry checks use Python 3 with ReportLab and pypdf. The generated PDFs are included.

```sh
node --test test/sizes.test.cjs
python3 -m pip install reportlab pypdf
python3 make_prints.py
python3 test/check_prints.py
```

The PDF checks read the page boxes, transformations, square, ruler, swatches and links. They cannot test the behaviour of your physical printer.

Built by [Light-City](https://github.com/Light-City) for KinuMaker.
