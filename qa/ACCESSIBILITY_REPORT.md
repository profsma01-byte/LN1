# Accessibility audit — EPUB edition

**Automated checks only. This is not a conformance certification.**

Result: **0 fail / 0 warn / 21 ok**

| Check | Status | Detail |
|---|---|---|
| a11y_meta_accessMode | OK | textual, visual |
| a11y_meta_accessibilityFeature | OK | alternativeText, tableOfContents, readingOrder, structuralNavigation, unlocked, longDescription, displayTransformability, printPageNumbers, pageNavigation |
| a11y_meta_accessibilityHazard | OK | none |
| a11y_required_features | OK | alternativeText, structuralNavigation, readingOrder all declared |
| a11y_summary | OK | All six figures carry substantive alternative text and a linked extended description, so the diagrams are avai |
| a11y_access_mode_sufficient | OK | textual |
| a11y_nav_toc | OK | present |
| a11y_nav_landmarks | OK | present |
| a11y_nav_page-list | OK | present |
| a11y_pagebreak_anchors | OK | 564 anchors, 0 duplicate ids |
| a11y_pagebreak_labels | OK | 564 numeric labels, range 3–638 |
| a11y_pagelist_targets | OK | every page-list link resolves |
| a11y_alt_present | OK | 7 images, 0 without alt |
| a11y_alt_substantive | OK | 0 alt texts under 8 words; shortest is 23 words |
| a11y_long_description | OK | declared |
| a11y_table_scope | OK | 85/85 header cells carry scope |
| a11y_body_semantics | OK | 67/67 content documents carry epub:type on body |
| a11y_language | OK | dc:language = en-GB |
| a11y_reflowable | OK | reflowable (no fixed-layout declaration) |
| a11y_display_transformable | OK | no !important font-size locks in the stylesheet |
| a11y_conformance_claim | OK | withheld — no human evaluation has been performed; no certifier is named. This is intentional, not an omission. |

## What this establishes

The discovery metadata EPUB Accessibility 1.1 requires is present; the
navigation document carries a table of contents, landmarks and a print
page-list; every image has substantive alternative text and an extended
description; table headers carry scope; content documents carry semantic
inflection; and the text is not locked against resizing.

The page-list anchors 560 of the 596 printed body-page openings (94.0%).
The remainder fall at boundaries the matcher could not place with
confidence — chiefly part-title pages and openings inside tables — and
are left unanchored rather than guessed. An anchor in the wrong place is
worse than a missing one. Chapter openings are all reachable through the
table of contents and the landmarks regardless.

## What it does not establish

A conformance claim under EPUB Accessibility 1.1 rests on human
evaluation. No `dcterms:conformsTo` statement and no `a11y:certifiedBy`
value are emitted, because no human evaluation has been performed and no
certifier has been engaged. Naming one would be a false claim.

A markup-level screen-reader review has been completed
(production/SCREENREADER_REVIEW.md). A live NVDA or VoiceOver spot-check
over the page-list and the figures is recommended at release; only after
a human evaluation should the conformance and certifier metadata be
added. The European Accessibility Act has applied to ebooks sold into
the EU since 28 June 2025, and retailers increasingly check this
metadata at ingest.
