# Print specification

**Status: RELEASE SPECIFICATION — cover approved (`COVER_APPROVAL.md`); clean builds in `deliverables/`.**
Prepared 30 November 2026 for *The Patterns We Carry*, Dr. Doddy Abili (PhD);
rev. same date after the completion pass.

---

## 1. Interior

| Item | Value |
|---|---|
| Trim | 6 × 9 in (432 × 648 pt) |
| Pages as built | 701 |
| Pages the printer will use | **702** — 701 is odd; KDP rounds the count up and pads the final sheet |
| Body words | 150,003 across 40 chapters |
| Inner margin | 64 pt (0.889 in) |
| Outer margin | 52 pt (0.722 in) |
| Top / bottom | 62 pt (0.861 in) |
| Text block | 316 × 524 pt |
| Body type | Source Serif 4, 10.6 / 15.5 pt |
| Fonts | Source Serif 4 and Source Sans 3, subsets embedded |
| Bleed | none required — the interior has no full-bleed elements |
| Chapter openings | recto throughout; 42 blind folios on blank versos and part titles |
| Encryption | none |
| Widows / orphans | 0 measured across 701 pages |
| Stranded headings | 0 measured |
| Overfull lines | 0 (two italic side-bearing overhangs, within optical tolerance) |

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

Computed for this book at **702 pages** (the printer's count; 701 as built):

| Stock | Spine | Full wrap | File |
|---|---|---|---|
| Cream, B&W | 1.7550 in | 14.005 × 9.250 in | `Cover_Wrap_cream.pdf` |
| White, B&W | 1.5809 in | 13.831 × 9.250 in | `Cover_Wrap_white.pdf` |
| Standard colour | 1.5809 in | 13.831 × 9.250 in | same geometry as white |
| Premium colour | 1.6476 in | 13.898 × 9.250 in | `Cover_Wrap_premium-colour.pdf` |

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
  15 pt title, 9.5 pt author, both above KDP's 7 pt minimum. At 702 pages the
  spine is far above the 79-page threshold for spine text.
- Front and back text kept well inside the 0.125 in safe zone.
- A 2 × 1.2 in white barcode reserve sits bottom-right of the back cover, clear
  of the trim. **No ISBN is printed in this book, by author decision**
  (`PUBLISHING_DECISION.md`); the reserve is left blank for the distributor's
  own scannable code and is labelled only on the `*_GUIDES` checking files.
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

Recommendation, recorded as the working decision in `PUBLISHING_DECISION.md`:
**cream stock, monochrome interior** (`..._MONO.pdf`) — the genre standard for
long-form reflective non-fiction, and the monochrome edition is designed for
black ink rather than left to a printer's converter. If the author wants the
figures in colour and accepts the per-unit cost, premium-colour stock with the
colour interior is the correct route and the wrap is built for it.

## 5. Submission checklist

- [x] Stock chosen; spine rebuilt for that stock and the final page count
      (cream, 702 pp, spine 1.7550 in)
- [x] Colour or monochrome decided — monochrome on cream; upload `..._MONO.pdf`
- [x] Front cover approved (`COVER_APPROVAL.md`); back-cover copy approved
- [x] No ISBN, by author decision — the barcode reserve stays clear
      (`PUBLISHING_DECISION.md`)
- [x] `--clean` build; PROOF slug gone; no guides in the file
- [x] Single PDF, fonts embedded, no raster content, no transparencies
- [x] File under the printer's size recommendation (1.5 MB against 40 MB)
- [ ] Checked in the printer's own previewer, not only locally (at upload —
      `RELEASE_CHECKLIST.md`)
- [x] Page count within the printer's binding limit for the chosen stock
      (702 pp)

## 6. Sources

Spine, bleed, safe-zone and spine-text rules: Amazon KDP Help, *Create a
Paperback Cover*, https://kdp.amazon.com/en_US/help/topic/G201953020, read
30 November 2026. Figures are re-checkable there; KDP revises them, and the
cover must be rebuilt if they change.
