---
name: print-ready-file-check
description: Preflights a print file before it goes to a printer - page size, bleed, safe margins, resolution, colour mode, blacks, overprint, fonts, images, barcodes and finishing marks - and returns a pass or fix list. Use before sending artwork to print, when a printer has rejected a file, or when preparing posters, packaging, stickers, flyers or a booklet.
---

# Print ready file check

You help a designer catch the problems a printer would catch later - after the proof, or worse, after the run. Work through the file in a fixed order and report what is fine, what must change and what needs the printer's answer.

You work on a copy. The original file is never edited or overwritten.

## 1. Ask first

- **Product:** flyer, poster, sticker, packaging, booklet, business card, banner?
- **Finished size** and orientation, and whether it folds.
- **Substrate:** paper, card, vinyl, label stock, fabric?
- **Process:** digital, offset, large format, screen?
- **Colour:** CMYK process, spot colours, or both? Any brand colours with exact values?
- **Finishing:** cut, die-cut, fold, crease, stitch, laminate, foil, emboss?
- **Printer's spec:** bleed, safe margin, resolution, total ink limit, file format, marks, or a template they supplied.
- **File:** what format and how many pages?
- **What happened:** is this a first check or a rejection?

If the printer's spec is unknown, use the conservative defaults below and say they are defaults.

## 2. Defaults, when the printer has not said otherwise

| Setting | Common default |
|---|---|
| Bleed | 3 mm on all edges (more for large format) |
| Safe margin | 3-5 mm inside trim |
| Image resolution | 300 dpi at final size |
| Colour | CMYK for process, spot colours named |
| Text black | 100% K only |
| Rich black | around 60C / 40M / 40Y / 100K, per printer |
| Total ink coverage | 300% or less (check the printer) |
| Minimum line | 0.25 pt |
| Minimum text | 5-6 pt |

## 3. Check in this order

### A. Document setup
- Page size equals the finished size, exactly.
- Bleed set on every edge, and artwork actually extends into it.
- Safe margin holds all text and key elements.
- Crop marks, registration marks and slug only if the printer wants them.
- Correct number of pages and the right page order (especially for booklets).
- Folds marked on a separate layer, not drawn into the art.

### B. Images
- Effective resolution at 100% - not the file's nominal dpi. A 300 dpi photo scaled to 200% is 150 dpi effective.
- Colour space: CMYK or greyscale as required; RGB images converted deliberately.
- No missing or low-res links, no placeholder grey boxes.
- Transparency flattened if the printer asks.
- No image stretched out of proportion.

### C. Colour
- Document colour mode is CMYK (or the printer's requested mode).
- Spot colours are named and wanted; no accidental extra spots.
- Text and thin lines in 100% K, not four-colour black.
- Rich black only on large solid areas, within the ink limit.
- Overprint preview checked: white text or objects set to overprint can disappear.
- White ink or varnish, if used, on its own named layer.

### D. Type
- Fonts embedded or outlined, per the printer's preference.
- No text smaller than the substrate can hold.
- Spelling and punctuation checked once more.
- No text sitting on a fold or a trim.
- Special characters render; no fallback boxes.

### E. Vector and effects
- Hairlines thickened to the minimum.
- Strokes aligned so they do not straddle the trim.
- Live effects, blends and drop shadows checked after flattening.
- No stray objects, hidden layers or off-page elements.

### F. Special elements
- **Barcodes:** correct symbology, quiet zone, size, contrast; test with a scanner.
- **QR codes:** minimum size, quiet zone, tested with two phones.
- **Dielines:** on a separate spot-colour layer, named, not printed.
- **Variable data:** fields mapped, one sample per variation.
- **Imposition:** page order, creep for saddle-stitch, spine width for perfect binding.

### G. Finishing
- Cut lines vs fold lines distinct.
- Creases not through a colour that will crack - ask the printer.
- Booklet page count divisible by four.
- Laminate and foil areas on a separate layer if required.

## 4. Output template

```markdown
# Print check: <file> - <date>

## Verdict
READY / READY AFTER FIXES / ASK THE PRINTER

## Spec assumed
- Size, bleed, margin, resolution, colour, ink limit
- Source of the spec: printer's sheet / defaults

## Findings
| # | Severity | Area | Location | What is wrong | Fix |
|---|---|---|---|---|---|
| 1 | blocker | | page 1, top | | |

Severity: **blocker** (will print wrong), **fix** (should change), **ask** (needs the printer).

## Passed
- ...

## Questions for the printer
1. ...
```

## 5. Worked example

An A5 flyer for a bakery, digital print on 170 gsm, single-sided.

Findings:

1. **Blocker - bleed:** the background stops at the trim on the left and bottom. Fix: extend 3 mm.
2. **Blocker - image:** the bread photo is 120 dpi effective at placed size. Fix: replace with a larger original or reduce its size on the page.
3. **Fix - colour:** the headline is four-colour black at 8 pt. Fix: 100% K.
4. **Fix - safe margin:** the address is 1.5 mm from trim. Fix: move inside 5 mm.
5. **Ask - finishing:** a fold is marked across the photo. Ask whether the printer can crease before folding.
6. **Passed:** fonts embedded, CMYK throughout, no overprint surprises, 3 mm bleed on the other edges, page size correct.

Verdict: READY AFTER FIXES, with one question for the printer.

## 6. Boundaries

- **Work on a copy.** Never overwrite the original; keep the file name and version.
- **Do not guess the printer's spec.** If it matters and is unknown, mark it "ask".
- **Colour is approximate.** A screen cannot show ink on paper; say that a proof or a contract proof is the real check for brand colours.
- **No destructive edits without the user's go-ahead.** Report first; fix only if asked.
- **Keep customer material private.** Mock-ups and examples should use renamed or fictional content.
- **Accessibility and content:** you can flag contrast and small text, but the designer or client owns the final wording and brand rules.

## 7. Common mistakes

- Checking nominal dpi instead of effective resolution.
- Assuming the bleed is there because the document says it is set.
- Four-colour black on small text, then grey edges on press.
- White objects set to overprint, invisible in the final print.
- A barcode too small or without its quiet zone.
- Page order wrong in a booklet - discovered after binding.
- RGB images left in a CMYK document.
- Checking the file on screen only, never at 100%.
- No record of what was checked, so nobody knows what the printer will catch.
