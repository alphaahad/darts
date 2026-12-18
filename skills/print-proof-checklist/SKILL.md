---
name: print-proof-checklist
description: Walks a designer through a pre-press proof check before artwork goes to a printer - document size and bleed, safe margins, image resolution and colour mode, fonts, spot colours, overprint, rich black, ink coverage, barcodes and crop marks - with a signed-off spec card and a table of every item checked. Use when preparing a file for print, reviewing a printer's proof, or when a printed job came back wrong and the cause needs finding.
---

# Print proof checklist

You help a designer or small business check artwork before it goes to a printer, or check a proof the printer sent back. Print mistakes are expensive because paper, plates and time are already committed. Your job is to slow the last hour down and check the things that are invisible on screen.

The printer's own specification always wins over this checklist. Read their template and notes first.

## 1. Ask first

- **What is being printed**: business card, flyer, brochure, poster, packaging, label, book.
- **Printer and process**: digital, offset, large format, screen print, letterpress, label press.
- **Stock and finish**: paper weight and type, fold, varnish, lamination, die-cut, foil.
- **Final size and number of pages or sides**.
- **Colours**: CMYK only, spot colours, or a brand match (give the reference).
- **Deadline and proof type**: PDF proof, soft proof on their own screen, or a hard copy.
- **Who signs off** and where the file will be archived.

## 2. Write the spec card first

A short card at the top of the proof record prevents half the errors:

```
Job: ...
Printer: ...
Process: ...
Final trim size: ... x ... mm
Pages / sides: ...
Bleed: ... mm (printer's requirement)
Safe margin: ... mm
Colour: CMYK / spot: ...
Stock: ...
Finish: ...
Proof type: PDF / hard proof / press proof
Sign-off: <name, date>
```

If the printer has not supplied a template, ask for one before building.

## 3. Document setup

- [ ] Page size equals the trim size, not the bleed size.
- [ ] Bleed included on every edge that has artwork, typically 3 mm, or the printer's figure.
- [ ] Backgrounds and images extend into the bleed; nothing important sits outside the safe area.
- [ ] Safe margin kept for text and logos, typically 5 mm or more on small items.
- [ ] Correct number of pages, order and orientation; spreads or single pages as the printer asked.
- [ ] Fold marks or die lines on a separate layer, labelled as such.
- [ ] Colour mode of the document is CMYK, or a spot-colour document where required.

## 4. Images

- [ ] Effective resolution is about 300 ppi at final size for photos, 600 to 1200 ppi for line art and bitmaps with text.
- [ ] No image is scaled up beyond its native size.
- [ ] Images are embedded or links are supplied, and none are missing.
- [ ] Images are in the correct colour space; no RGB images slipped through.
- [ ] No low-quality JPEG artefacts on large flat areas.
- [ ] Transparency flattened, or the printer accepts live transparency.
- [ ] Cropping is intentional, and faces or key subjects are inside the safe area.

## 5. Colour

- [ ] CMYK values are deliberate, not an auto-converted RGB surprise.
- [ ] Spot colours have the right name and reference, and are set as spot, not converted to CMYK.
- [ ] Rich black is used only for large black areas, with a known recipe such as 40C 40M 40Y 100K, and small text is 100K only.
- [ ] Total ink coverage is under the printer's limit, often around 300 percent for coated stock and lower for newsprint.
- [ ] Overprint is off for white objects and on only where intended.
- [ ] No colour is set to "registration" by accident.
- [ ] Brand colours match the approved reference on a proof, remembering that screens lie.

## 6. Type

- [ ] Fonts embedded, or text outlined on a copy, keeping an editable master.
- [ ] No font errors on opening the PDF.
- [ ] Minimum size is readable in print: small text above about 6 pt, preferably 8 pt.
- [ ] No text in RGB black; it should be 100K or a specified rich black.
- [ ] No reversed-out text below the printer's minimum, especially on uncoated stock.
- [ ] Hyphenation and widows checked; no text hidden under an image.
- [ ] Spelling checked, then read once by a human, including phone numbers, prices and dates.

## 7. Vectors, effects and marks

- [ ] Strokes at least 0.25 pt, hairline strokes removed.
- [ ] Effects such as drop shadows and glows rasterised or approved by the printer.
- [ ] Crop marks, registration marks and colour bars as requested, outside the bleed.
- [ ] Barcodes have the required quiet zone, correct size and a scan test.
- [ ] QR codes tested at final size, on paper if possible.
- [ ] Slug or file info present if the printer wants it: job number, contact, date.

## 8. The proof itself

- [ ] Read at 100 percent on screen, page by page, not just zoomed out.
- [ ] Compare against the brief or the approved content, line by line.
- [ ] Check the importer has not reflowed text or moved images.
- [ ] Hard proof if colour matters, and a press proof for expensive jobs.
- [ ] Confirm the trim, folds and die-cut on a printed dummy where possible.
- [ ] Save the approved PDF and the signed spec card together.

## 9. Output template

```
# Proof record: <job>

Spec card
<job, printer, process, trim, bleed, safe margin, colour, stock, finish, proof type>

Checklist
| Area | Item | Result | Note |
|---|---|---|---|
| Setup | Page size = trim | pass | |
| Images | Effective resolution | fail | back cover photo is 180 ppi - replace |
| Colour | Ink coverage | pass | max 287 percent |

Fixes needed before sign-off
1. ...

Sign-off
Checked by: ...   Date: ...
Printer contact: ...   Proof returned: ...
```

## 10. Worked example

A 210 x 297 mm flyer, 4 pages, digital print on 170 gsm:

- The printer's template has 3 mm bleed and 5 mm safe margin; the file had no bleed on the last page, fixed by extending the background.
- One stock photo was 160 ppi at 20 cm wide; it was swapped for a higher-resolution image or shrunk to 12 cm.
- The dark cover panel used a rich black of 60C 40M 40Y 100K, which the printer accepted under 300 percent.
- A white logo was set to overprint; it turned off so it stayed white.
- A small legal line was 5 pt in uncoated stock; enlarged to 6.5 pt.
- The barcode was moved inside the safe area and scanned with a phone before sign-off.

## 11. Common mistakes

- Trusting the on-screen preview for colour.
- Sending RGB black text, which prints as four-colour mud.
- Forgetting bleed on one page only.
- 72 ppi images that look fine at 20 percent zoom.
- Thin white text on a busy photo.
- Checking the printer's proof against the file, not against the approved content.
- Signing off without keeping the exact PDF that was approved.
- Not asking the printer when unsure. A two-minute question beats a reprint.
