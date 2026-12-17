# Print specification

**Status: PRODUCTION SPECIFICATION — the cover is a proof, not a submission file.**
Prepared 30 November 2026 for *The Patterns We Carry*, Dr. Doddy Abili (PhD).

---

## 1. Interior

| Item | Value |
|---|---|
| Trim | 6 × 9 in (432 × 648 pt) |
| Pages as built | 694 |
| Pages the printer will use | **694** — already even; KDP rounds an odd count up |
| Body words | 150,003 across 40 chapters |
| Inner margin | 64 pt (0.889 in) |
| Outer margin | 52 pt (0.722 in) |
| Top / bottom | 62 pt (0.861 in) |
| Text block | 316 × 524 pt |
| Body type | Source Serif 4, 10.6 / 15.5 pt |
| Fonts | Source Serif 4 and Source Sans 3, subsets embedded |
| Bleed | none required — the interior has no full-bleed elements |
| Chapter openings | recto throughout; 37 blind folios on blank versos and part titles |
| Encryption | none |
| Widows / orphans | 0 measured across 694 pages |
| Stranded headings | 0 measured |
| Overfull lines | 0 (one 1.8 pt italic overhang, within optical tolerance) |

The interior is **designed in colour**: forest headings, tinted evidence and
practice boxes, amber and gold rules, six colour diagrams. That is a print-route
decision, not a detail — see section 4.

## 2. Cover geometry

Amazon KDP's formulas, from its own help page *Create a Paperback Cover*
(G201953020), checked 30 November 2026:

```
spine        = page count × paper thickness
cover width  = bleed + back + spine + front + bleed
cover height = bleed + trim height + bleed
bleed        = 0.125 in, top, bottom and outside edges only
```

There is no bleed at the folds. Adding bleed between panels is the common error
that pushes the spine off centre.

Paper thickness per page:

| Interior | Per page |
|---|---|
| Black and white, white paper | 0.002252 in |
| Black and white, cream paper | 0.0025 in |
| Standard colour, white paper | 0.002252 in |
| Premium colour, white paper | 0.002347 in |

Computed for this book at **694 pages**:

| Stock | Spine | Full wrap | File |
|---|---|---|---|
| Cream, B&W | 1.7350 in | 13.985 × 9.250 in | `Cover_Wrap_cream.pdf` |
| White, B&W | 1.5629 in | 13.813 × 9.250 in | `Cover_Wrap_white.pdf` |
| Standard colour | 1.5629 in | 13.813 × 9.250 in | same geometry as white |
| Premium colour | 1.6288 in | 13.879 × 9.250 in | `Cover_Wrap_premium-colour.pdf` |

**Choose the paper before the cover is finalised.** The same book on cream and
white differs by 0.17 in of spine — more than the clearance KDP asks for around
spine text. Change the page count or the stock and the wrap must be rebuilt:

```
.venv/bin/python scripts/wrap.py --stock cream
.venv/bin/python scripts/wrap.py --stock premium-colour
```

## 3. Cover rules applied

- One continuous forest ground across back, spine and front, so no hard colour
  edge sits on a fold. KDP allows about 0.0625 in of binding drift.
- Spine lettering kept 0.125 in inside each fold; title reads top to bottom;
  15 pt title, 9.5 pt author, both above KDP's 7 pt minimum. At 694 pages the
  spine is far above the 79-page threshold for spine text.
- Front and back text kept well inside the 0.125 in safe zone.
- A 2 × 1.2 in white barcode reserve sits bottom-right of the back cover, clear
  of the trim. No ISBN is invented; the box is labelled RESERVED in the proof
  and is left blank in a clean build.
- Back-cover copy is fitted to the space above the reserve rather than allowed
  to run into it.
- The `*_GUIDES.pdf` file carries trim, fold and safe-zone overlays. **It is a
  checking aid and must never be uploaded to a printer.** KDP rejects files
  containing guides or template marks.
- Every proof carries a `PROOF · NOT FOR PUBLICATION` slug. `--clean` removes it,
  and should be used only once the cover and the back-copy are approved.

## 4. Colour or black and white — a decision, with numbers

The interior uses colour to separate evidence classes and box kinds. Converted
to greyscale, those separations behave like this:

| Token | Hex | Greyscale value |
|---|---|---|
| forest | #1F3D2E | 50 |
| charcoal (body text) | #2B2B29 | 43 |
| ink_soft | #56564F | 85 |
| amber | #C2761C | 130 |
| gold | #B4975A | 153 |
| rule | #D9CDAE | 205 |
| forest_tint | #E9EFE9 | 237 |
| amber_tint | #F7EEDF | 239 |
| gold_tint | #F3EDDF | 237 |

Two consequences:

1. **The three box tints collapse.** 237, 239 and 237 are indistinguishable in
   monochrome, and amber and gold sit only 23 levels apart.
2. **Meaning does not depend on colour, and this was checked.** Every evidence
   box states its classification in words — "is established", "is a contested
   theoretical position" — so a monochrome edition loses the visual cue, not the
   information. The same is true for a reader with a colour-vision deficiency.

**The monochrome pass is built, not just recommended.** `The_Patterns_We_Carry_MONO.pdf`
is a deliberate black-and-white edition, produced by `TPWC_MONO=1`:

```
TPWC_MONO=1 .venv/bin/python scripts/build.py --format pdf
```

It does not desaturate the colour file. It substitutes a monochrome scheme in
which box kinds are separated twice over:

| Box kind | Fill | Left rule |
|---|---|---|
| Framework | #E0E0E0 | 3.2 pt |
| Evidence note | #CCCCCC | 4.2 pt |
| Case illustration | #F2F2F2 | 1.6 pt |
| A note on care | #F2F2F2 | 4.2 pt |
| Practice | #FFFFFF | 2.4 pt |
| Reflection | #F7F7F7 | 1.0 pt |
| Note | #FFFFFF | 1.0 pt |

Every box also carries its kind in words, as it does in the colour edition, and
every evidence box states its classification in prose. The diagrams are redrawn
in greys with distinguishable fills and stroke weights; the feedback arc stays
dashed and its label stays knocked out of the line.

Verified by the integrity audit: **694 pages in both editions, zero pages differ
in text, and the largest RGB channel spread across fifteen sampled pages is 0**
— it is genuinely grey, not a colour file a printer will convert.

Recommendation: print in colour if the budget allows, because the diagrams and
the evidence boxes were designed for it. If printing black and white, use the
monochrome edition rather than letting the printer convert the colour one.

## 5. Submission checklist

- [ ] Stock chosen; spine rebuilt for that stock and the final page count
- [ ] Colour or monochrome decided; if B&W, upload `..._MONO.pdf`, not the colour file
- [ ] Front cover approved; back-cover copy approved
- [ ] ISBN assigned and barcode placed in the reserve
- [ ] `--clean` build; PROOF slug gone; no guides in the file
- [ ] Single PDF, fonts embedded, 300 dpi for any raster, transparencies flattened
- [ ] File under the printer's size recommendation (KDP suggests 40 MB)
- [ ] Checked in the printer's own previewer, not only locally
- [ ] Page count within the printer's binding limit for the chosen stock

## 6. Sources

Spine, bleed, safe-zone and spine-text rules: Amazon KDP Help, *Create a
Paperback Cover*, https://kdp.amazon.com/en_US/help/topic/G201953020, read
30 November 2026. Figures are re-checkable there; KDP revises them, and the
cover must be rebuilt if they change.
