"""EPUB 3 (reflowable, embedded fonts omitted for size) and plain-text editions."""
from __future__ import annotations

import html
import textwrap
import uuid
from pathlib import Path

from ebooklib import epub

import figures as figs
from model import ROOT, runs_to_plain
from theme import (AMBER, AMBER_TINT, CHARCOAL, FOREST, FOREST_TINT, GOLD,
                   GOLD_TINT, INK_SOFT, IVORY, NEUTRAL_TINT, ROMAN_PARTS, RULE,
                   BOX_STYLE)

TXT_W = 78


# --------------------------------------------------------------------------- shared
def inline_html(runs, nums):
    out = []
    for r in runs:
        if "cite" in r:
            out.append(f'<sup class="cite">{nums[r["cite"]]}</sup>')
            continue
        t = html.escape(r.get("text", ""))
        if r.get("b") and r.get("i"):
            t = f"<strong><em>{t}</em></strong>"
        elif r.get("b"):
            t = f"<strong>{t}</strong>"
        elif r.get("i"):
            t = f"<em>{t}</em>"
        out.append(t)
    return "".join(out)


def inline_txt(runs, nums):
    out = []
    for r in runs:
        if "cite" in r:
            out.append(str(nums[r["cite"]]))
        else:
            out.append(r.get("text", ""))
    return "".join(out)


# --------------------------------------------------------------------------- EPUB
CSS = """
@charset "utf-8";
body { font-family: Georgia, "Source Serif 4", serif; color: %(charcoal)s;
       background: %(ivory)s; line-height: 1.55; margin: 1.4em; }
h1 { font-size: 1.55em; color: %(forest)s; line-height: 1.2; margin: 0 0 .5em; }
h2 { font-size: 1.16em; color: %(forest)s; margin: 1.5em 0 .4em; }
h3 { font-size: .95em; color: %(amber)s; letter-spacing: .02em;
     text-transform: none; margin: 1.2em 0 .3em; }
p { margin: 0 0 .55em; text-align: justify; }
p.first, p.box { text-align: left; }
p.deck { font-style: italic; color: %(ink)s; text-align: left; }
p.lead-in { text-align: left; }
span.lead { font-variant: small-caps; font-weight: 600; letter-spacing: .04em; }
.label { font-family: Helvetica, Arial, sans-serif; font-size: .68em;
         letter-spacing: .16em; text-transform: uppercase; color: %(gold)s;
         margin: 0 0 .5em; text-align: left; }
.label.part { color: %(amber)s; }
hr.rule { border: 0; border-top: 1px solid %(gold)s; width: 3em;
          margin: .6em 0 1em; text-align: left; }
sup.cite { color: %(gold)s; font-size: .7em; }
blockquote { font-style: italic; color: %(ink)s; margin: .9em 1.2em;
             text-align: left; }
div.box { border-left: 3px solid %(gold)s; padding: .7em .9em; margin: 1em 0;
          background: %(goldtint)s; }
div.box p { text-align: left; font-size: .95em; }
div.box .boxtitle { font-weight: 600; color: %(forest)s; margin-bottom: .35em; }
div.case, div.care { border-left-color: %(amber)s; background: %(ambertint)s; }
div.framework { border-left-color: %(forest)s; background: %(foresttint)s; }
div.reflect, div.evidence { border-left-color: %(ink)s; background: %(neutral)s; }
div.practice { border-left-color: %(gold)s; background: %(goldtint)s; }
div.note { border-left-color: %(ink)s; background: %(goldtint)s; }
div.panel { background: %(forest)s; color: %(ivory)s; padding: 1.4em 1.2em;
            border: 1px solid %(gold)s; margin-bottom: 1.4em; }
div.panel h1 { color: %(ivory)s; }
div.panel .sub { color: %(gold)s; font-style: italic; }
div.panel .author { color: %(ivory)s; font-weight: 600; }
div.panel .label { color: %(gold)s; }
div.partpage { background: %(forest)s; color: %(ivory)s; padding: 1.6em 1.3em; }
div.partpage h1 { color: %(ivory)s; font-size: 1.8em; }
div.partpage .strap { color: %(gold)s; font-style: italic; }
div.partpage ol { list-style: none; padding-left: 0; }
div.partpage li { margin: .2em 0; }
div.partpage .n { color: %(gold)s; font-family: Helvetica, Arial, sans-serif;
                  font-size: .85em; margin-right: .6em; }
figure { margin: 1.1em 0; }
figure img { width: 100%%; height: auto; }
figcaption { font-family: Helvetica, Arial, sans-serif; font-size: .78em;
             color: %(ink)s; text-align: left; margin-top: .4em; }
table { border-collapse: collapse; width: 100%%; margin: 1em 0; font-size: .86em;
        font-family: Helvetica, Arial, sans-serif; }
th { background: %(forest)s; color: %(ivory)s; text-align: left;
     padding: .4em .5em; border-bottom: 2px solid %(gold)s; }
td { padding: .4em .5em; border: 1px solid %(rule)s; vertical-align: top;
     text-align: left; }
tr:nth-child(even) td { background: %(goldtint)s; }
ul, ol { margin: .5em 0 .8em 1.2em; padding: 0; }
li { margin-bottom: .3em; text-align: left; }
p.ref { text-align: left; font-size: .9em; padding-left: 1.4em;
        text-indent: -1.4em; }
div.break { text-align: center; color: %(gold)s; margin: 1.1em 0;
            letter-spacing: .5em; }
div.lines div { border-bottom: 1px solid %(rule)s; height: 1.5em; }
ol.toc { list-style: none; margin-left: 0; }
ol.toc li.part { font-weight: 600; color: %(forest)s; margin-top: .7em; }
ol.toc li.ch { margin-left: 1.2em; font-weight: normal; }
a { color: %(forest)s; text-decoration: none; }
p.status { font-family: Helvetica, Arial, sans-serif; font-size: .75em;
           color: %(ink)s; text-align: left; }
""" % dict(charcoal=CHARCOAL, ivory=IVORY, forest=FOREST, amber=AMBER,
           gold=GOLD, ink=INK_SOFT, rule=RULE, goldtint=GOLD_TINT,
           ambertint=AMBER_TINT, foresttint=FOREST_TINT, neutral=NEUTRAL_TINT)


def blocks_html(blocks, nums, tmp, in_box=False, opening=False, para_class=None):
    out = []
    prev = None
    for idx, b in enumerate(blocks):
        t = b["type"]
        if t == "para":
            cls = para_class
            if cls is None:
                if in_box:
                    cls = "box"
                elif prev in (None, "heading", "box", "list", "table", "figure",
                              "break", "lines"):
                    cls = "first"
                else:
                    cls = None
            attr = f' class="{cls}"' if cls else ""
            if opening and idx == 0 and not in_box and para_class is None:
                plain = runs_to_plain(b["text"])
                words = plain.split()
                lead = " ".join(words[:4])
                body = (f'<span class="lead">{html.escape(lead)}</span> '
                        f'{html.escape(plain[len(lead):].lstrip())}')
                out.append(f'<p class="lead-in">{body}</p>')
            else:
                out.append(f"<p{attr}>{inline_html(b['text'], nums)}</p>")
        elif t == "heading":
            lv = 2 if b["level"] <= 2 else 3
            out.append(f"<h{lv}>{inline_html(b['text'], nums)}</h{lv}>")
        elif t == "quote":
            out.append(f"<blockquote>{inline_html(b['text'], nums)}</blockquote>")
        elif t == "list":
            tag = "ol" if b["ordered"] else "ul"
            items = "".join(f"<li>{inline_html(i, nums)}</li>" for i in b["items"])
            out.append(f"<{tag}>{items}</{tag}>")
        elif t == "table":
            head = "".join(f'<th scope="col">{inline_html(c, nums)}</th>'
                           for c in b["header"])
            rows = []
            for row in b["rows"]:
                cells = list(row) + [[]] * (len(b["header"]) - len(row))
                rows.append("<tr>" + "".join(f"<td>{inline_html(c, nums)}</td>"
                                             for c in cells[:len(b["header"])]) + "</tr>")
            out.append(f"<table><thead><tr>{head}</tr></thead>"
                       f"<tbody>{''.join(rows)}</tbody></table>")
        elif t == "box":
            label = BOX_STYLE.get(b["kind"], ("Note",))[0]
            title = (f'<p class="boxtitle">{html.escape(b["title"])}</p>'
                     if b["title"] else "")
            out.append(f'<div class="box {b["kind"]}">'
                       f'<p class="label">{html.escape(label)}</p>{title}'
                       + blocks_html(b["blocks"], nums, tmp, in_box=True)
                       + "</div>")
        elif t == "figure":
            png = figs.draw_png(figs.spec(b["id"]), tmp / f"{b['id']}.png")
            spec = figs.spec(b["id"])
            alt = spec.get("alt") or spec["title"]
            out.append(f'<figure epub:type="figure" id="fig-{b["id"]}">'
                       f'<img src="../images/{png.name}" '
                       f'alt="{html.escape(alt)}"/>'
                       f'<figcaption><strong>Figure.</strong> '
                       f'{inline_html(b["caption"], nums)} '
                       f'<a class="desc-link" href="descriptions.xhtml#desc-{b["id"]}">'
                       f'Extended description of this figure</a></figcaption></figure>')
        elif t == "lines":
            out.append('<div class="lines">' + "<div></div>" * b["n"] + "</div>")
        elif t == "break":
            out.append('<div class="break">&#9671;</div>')
        prev = t
    return "".join(out)


def render_epub(path: Path, sections, book, refs, nums, toc_entries, tmp: Path,
                page_markers=None):
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    bk = epub.EpubBook()
    bk.set_identifier(f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, 'the-patterns-we-carry')}")
    bk.set_title(book["title"])
    bk.set_language(book.get("language", "en-GB"))
    bk.add_author(book["author"], file_as=book.get("author_sort", book["author"]))
    bk.add_metadata("DC", "publisher", "Not assigned — production build")
    bk.add_metadata("DC", "rights", "Copyright © Dr. Doddy Abili. All rights reserved.")
    # EPUB 3 requires property-based metadata; an undefined "meta" namespace
    # element (as an earlier build emitted) is not valid. The production status
    # belongs in the description, and accessibility metadata is declared with
    # the schema: prefix, which is declared on the package below.
    bk.add_metadata("DC", "description",
                    book["subtitle"] + " — " + book["status"])
    bk.prefixes = ["schema: http://schema.org/", "a11y: http://www.idpf.org/epub/vocab/package/a11y/#"]
    for prop, val in (
            ("schema:accessMode", "textual"),
            ("schema:accessMode", "visual"),
            ("schema:accessModeSufficient", "textual"),
            ("schema:accessibilityFeature", "alternativeText"),
            ("schema:accessibilityFeature", "tableOfContents"),
            ("schema:accessibilityFeature", "readingOrder"),
            ("schema:accessibilityFeature", "structuralNavigation"),
            ("schema:accessibilityFeature", "unlocked"),
            ("schema:accessibilityFeature", "longDescription"),
            ("schema:accessibilityFeature", "displayTransformability"),
            ("schema:accessibilityFeature", "printPageNumbers"),
            ("schema:accessibilityFeature", "pageNavigation"),
            ("schema:accessibilityHazard", "none"),
            ("schema:accessibilitySummary",
             "All six figures carry substantive alternative text and a linked "
             "extended description, so the diagrams are available without "
             "sight. The reading order is the spine order. The navigation "
             "document provides a table of contents, landmarks and a print "
             "page-list keyed to the 6x9 inch print edition. Tables carry "
             "scoped headers. Text is not locked and can be resized, recoloured "
             "and read aloud. Evidence classifications are stated in words, not "
             "carried by colour alone. No human screen-reader evaluation has "
             "yet been performed, so no conformance claim is made.")):
        bk.add_metadata("OPF", "meta", val, {"property": prop})
    css = epub.EpubItem(uid="style", file_name="style/main.css",
                        media_type="text/css", content=CSS.encode("utf-8"))
    bk.add_item(css)

    items, spine, toc = [], [], []
    marker_stats = []
    body_types = {}
    part_links = {}
    used_images = set()
    chapter_titles = {c["n"]: c["title"] for c in book["chapters"]}

    for s in sections:
        key, kind = s["key"], s["kind"]
        fname = f"text/{key}.xhtml"
        title = s["title"]
        if kind == "part":
            part = s["part"]
            lis = "".join(
                f'<li><span class="n">{cn:02d}</span>'
                f'<a href="ch{cn:02d}.xhtml">{html.escape(chapter_titles[cn])}</a></li>'
                for cn in part["chapters"])
            body = (f'<div class="partpage"><p class="label">Part '
                    f'{ROMAN_PARTS[part["n"]]}</p>'
                    f'<h1>{html.escape(part["title"])}</h1>'
                    f'<p class="strap">{html.escape(part.get("strapline", ""))}</p>'
                    f'<p>{html.escape(part.get("blurb", ""))}</p>'
                    f'<ol>{lis}</ol></div>')
        elif kind == "contents":
            lis = []
            for k, text, level in toc_entries:
                cls = "part" if level == 0 else "ch"
                target = f"{k}.xhtml"
                lis.append(f'<li class="{cls}"><a href="{target}">'
                           f'{html.escape(text)}</a></li>')
            body = ('<p class="label">Contents</p><h1>Contents</h1>'
                    '<p class="status">This edition reflows; the PDF is the '
                    'paginated record.</p>'
                    f'<ol class="toc">{"".join(lis)}</ol>')
        elif kind == "chapter":
            part = s["part"]
            head = (f'<p class="label">Part {ROMAN_PARTS[part["n"]]} &#183; '
                    f'{html.escape(part["title"])}</p>'
                    f'<p class="label part">Chapter {s["n"]}</p>'
                    f'<h1>{html.escape(s["title"])}</h1><hr class="rule"/>')
            if s.get("deck"):
                head += f'<p class="deck">{html.escape(s["deck"])}</p>'
            body = head + blocks_html(s["blocks"], nums, tmp, opening=True)
        elif key == "fm01_title":
            body = (f'<div class="panel"><p class="label">{html.escape(book.get("edition", "First edition").upper())}'
                    f'</p><h1>{html.escape(book["title"])}</h1>'
                    f'<p class="sub">{html.escape(book["subtitle"])}</p>'
                    f'<p class="author">{html.escape(book["author"])}</p>'
                    f'<p class="label">Typeset in Source Serif 4 &amp; Source '
                    f'Sans 3</p></div>'
                    + blocks_html(s["blocks"], nums, tmp))
        else:
            label = "Front matter" if kind == "front" else "Back matter"
            body = (f'<p class="label">{label}</p><h1>{html.escape(title)}</h1>'
                    f'<hr class="rule"/>'
                    + blocks_html(s["blocks"], nums, tmp,
                                  para_class=("ref" if key in ("references", "index_subject")
                                              else None)))
        # semantic inflection: a screen reader can announce what kind of
        # section this is, rather than presenting an undifferentiated stream
        sem = {"part": "part", "chapter": "chapter", "front": "frontmatter",
               "back": "backmatter"}.get(kind, "bodymatter")
        if key == "references":
            sem = "backmatter bibliography"
        elif key.startswith("index"):
            sem = "backmatter index"
        n_matched = n_total = 0
        if kind == "chapter" and page_markers:
            import a11y
            body, n_matched, n_total = a11y.insert_pagebreaks(
                body, page_markers.get(s["n"], []))
            marker_stats.append((s["n"], n_matched, n_total))
        body_types[fname.split("/")[-1]] = sem
        it = epub.EpubHtml(title=title, file_name=fname, lang=book.get("language", "en-GB"))
        it.content = (f'<?xml version="1.0" encoding="utf-8"?>'
                      f'<html xmlns="http://www.w3.org/1999/xhtml" '
                      f'xmlns:epub="http://www.idpf.org/2007/ops">'
                      f'<head><title>{html.escape(title)}</title>'
                      f'<link rel="stylesheet" type="text/css" href="../style/main.css"/>'
                      f'</head><body epub:type="{sem}">{body}</body></html>')
        it.add_item(css)
        bk.add_item(it)
        items.append(it)
        spine.append(it)
        for fid in figs.SPECS:
            if f'images/{fid}.png' in it.content:
                used_images.add(fid)
        link = epub.Link(fname, title, key)
        if kind == "part":
            part_links[key] = (link, [])
            toc.append(part_links[key])
        elif kind == "chapter" and part_links:
            last = list(part_links.values())[-1]
            last[1].append(link)
        else:
            toc.append(link)

    for fid in sorted(used_images):
        png = tmp / f"{fid}.png"
        if not png.exists():
            figs.draw_png(figs.spec(fid), png)
        bk.add_item(epub.EpubItem(uid=f"img-{fid}", file_name=f"images/{fid}.png",
                                  media_type="image/png", content=png.read_bytes()))
    # Extended descriptions live in one resource, linked from each figure. The
    # alternative text carries the diagram's structure; the extended description
    # carries its layout and its argument, for a reader who wants the whole thing.
    desc_parts = []
    for fid in sorted(used_images):
        spec = figs.spec(fid)
        if not spec.get("longdesc"):
            continue
        desc_parts.append(
            f'<section id="desc-{fid}" epub:type="appendix" '
            f'aria-labelledby="h-{fid}">'
            f'<h2 id="h-{fid}">{html.escape(spec["title"])}</h2>'
            f'<p>{html.escape(spec["longdesc"])}</p></section>')
    if desc_parts:
        d = epub.EpubHtml(title="Extended descriptions of figures",
                          file_name="text/descriptions.xhtml",
                          lang=book.get("language", "en-GB"))
        d.content = ('<?xml version="1.0" encoding="utf-8"?>'
                     '<html xmlns="http://www.w3.org/1999/xhtml" '
                     'xmlns:epub="http://www.idpf.org/2007/ops">'
                     '<head><title>Extended descriptions of figures</title>'
                     '<link rel="stylesheet" type="text/css" href="../style/main.css"/>'
                     '</head><body epub:type="backmatter">'
                     '<h1>Extended descriptions of figures</h1>'
                     '<p class="deck">Each description below states what the '
                     'diagram shows and how it is arranged. The alternative text '
                     'on the figure itself carries the same structure in brief.</p>'
                     + "".join(desc_parts) + '</body></html>')
        body_types["descriptions.xhtml"] = "backmatter"
        d.add_item(css)
        bk.add_item(d)
        spine.append(d)
        toc.append(epub.Link("text/descriptions.xhtml",
                             "Extended descriptions of figures", "descriptions"))

    # Approved cover artwork doubles as the ebook cover: the print cover render,
    # embedded as the cover image with a descriptive alternative text.
    cov = None
    cover_png = ROOT / "deliverables" / "cover" / "The_Patterns_We_Carry_Cover_300dpi.png"
    if cover_png.exists():
        ci = epub.EpubCover(uid="cover-img", file_name="images/cover.png")
        ci.media_type = "image/png"
        ci.set_content(cover_png.read_bytes())
        bk.add_item(ci)
        cov = epub.EpubHtml(title="Cover", file_name="text/cover.xhtml",
                            lang=book.get("language", "en-GB"))
        cov.content = (
            '<?xml version="1.0" encoding="utf-8"?>'
            '<html xmlns="http://www.w3.org/1999/xhtml" '
            'xmlns:epub="http://www.idpf.org/2007/ops">'
            '<head><title>Cover</title>'
            '<link rel="stylesheet" type="text/css" href="../style/main.css"/>'
            '</head><body epub:type="cover">'
            '<div class="cover"><img src="../images/cover.png" '
            'alt="Book cover: The Patterns We Carry: Understanding the Experiences '
            'That Shape Who We Are, by Dr. Doddy Abili (PhD). A deep forest-green '
            'field with the title set in ivory serif type, the subtitle in muted '
            'gold, and a panel of fine vertical threads below in which one amber '
            'thread departs from the pattern and curves away." /></div></body></html>')
        cov.add_item(css)
        bk.add_item(cov)
        body_types["cover.xhtml"] = "cover"

    bk.toc = tuple(toc)
    bk.add_item(epub.EpubNcx())
    nav = epub.EpubNav()
    nav.add_item(css)
    bk.add_item(nav)
    bk.spine = ["nav"] + ([cov] if cov else []) + spine

    # Landmarks: the surfaces a reader wants to jump to directly.
    first_ch = next((i for i in items
                     if i.file_name.startswith("text/ch")), None)
    guide = []
    if cov is not None:
        guide.append({"type": "cover", "title": "Cover",
                      "href": "text/cover.xhtml"})
    if first_ch is not None:
        guide.append({"type": "text", "title": "Start of the book",
                      "href": first_ch.file_name})
    for i in items:
        if i.file_name.endswith("toc.xhtml"):
            guide.append({"type": "toc", "title": "Contents", "href": i.file_name})
        elif i.file_name.endswith("references.xhtml"):
            guide.append({"type": "bibliography", "title": "References",
                          "href": i.file_name})
        elif i.file_name.endswith("index_subject.xhtml"):
            guide.append({"type": "index", "title": "Subject index",
                          "href": i.file_name})
    bk.guide = guide

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    epub.write_epub(str(path), bk, {"epub3_landmark": True, "epub3_pages": True,
                                    "landmark_title": "Landmarks",
                                    "pages_title": "Print pages"})
    import a11y
    a11y.set_body_types(path, body_types)
    if marker_stats:
        tot = sum(t for _, _, t in marker_stats)
        got = sum(m for _, m, _ in marker_stats)
        print(f"      page-list: {got}/{tot} printed page openings anchored "
              f"({100.0*got/max(tot,1):.1f}%)")
    return path


# --------------------------------------------------------------------------- TXT
def _wrap(text, width=TXT_W, indent="", subsequent=None):
    if subsequent is None:
        subsequent = indent
    if not text.strip():
        return [""]
    return textwrap.wrap(text, width=width, initial_indent=indent,
                         subsequent_indent=subsequent, break_long_words=False,
                         break_on_hyphens=False)


def blocks_txt(blocks, nums, out, in_box=False, opening=False, para_indent=""):
    ind = "    " if in_box else para_indent
    for idx, b in enumerate(blocks):
        t = b["type"]
        if t == "para":
            text = inline_txt(b["text"], nums)
            if opening and idx == 0 and not in_box:
                words = text.split()
                text = " ".join(words[:4]) + " " + " ".join(words[4:])
            out += _wrap(text, indent=ind)
            out.append("")
        elif t == "heading":
            text = inline_txt(b["text"], nums)
            out.append(ind + text)
            out.append(ind + "=" * len(text))
            out.append("")
        elif t == "quote":
            out += _wrap(inline_txt(b["text"], nums), indent=ind + "  ")
            out.append("")
        elif t == "list":
            for i, it in enumerate(b["items"]):
                marker = f"{i + 1}. " if b["ordered"] else "- "
                out += _wrap(inline_txt(it, nums), indent=ind + marker,
                             subsequent=ind + " " * len(marker))
            out.append("")
        elif t == "table":
            ncol = len(b["header"])
            cells = [[inline_txt(c, nums) for c in b["header"]]]
            for row in b["rows"]:
                vals = list(row) + [[]] * (ncol - len(row))
                cells.append([inline_txt(c, nums) for c in vals[:ncol]])
            widths = [max(len(r[i]) for r in cells) for i in range(ncol)]
            avail = TXT_W - len(ind) - (3 * (ncol - 1))
            if sum(widths) > avail:
                scale = avail / float(sum(widths))
                widths = [max(6, int(w * scale)) for w in widths]
            def fmt(row):
                wrapped = [textwrap.wrap(c, width=widths[i]) or [""]
                           for i, c in enumerate(row)]
                height = max(len(w) for w in wrapped)
                lines = []
                for k in range(height):
                    parts = [(wrapped[i][k] if k < len(wrapped[i]) else "").ljust(widths[i])
                             for i in range(ncol)]
                    lines.append(ind + " | ".join(parts).rstrip())
                return lines
            out += fmt(cells[0])
            out.append(ind + "-+-".join("-" * w for w in widths))
            for row in cells[1:]:
                out += fmt(row)
            out.append("")
        elif t == "box":
            label = BOX_STYLE.get(b["kind"], ("Note",))[0].upper()
            head = f"[ {label}: {b['title']} ]" if b["title"] else f"[ {label} ]"
            out.append(ind + head)
            blocks_txt(b["blocks"], nums, out, in_box=True)
            if out and out[-1] != "":
                out.append("")
        elif t == "figure":
            out.append(ind + f"[FIGURE: {b['id']}]")
            out += _wrap("Figure. " + inline_txt(b["caption"], nums), indent=ind)
            out.append("")
        elif t == "lines":
            for _ in range(b["n"]):
                out.append(ind + "_" * (TXT_W - len(ind) - 2))
            out.append("")
        elif t == "break":
            out.append("*   *   *".center(TXT_W).rstrip())
            out.append("")


def render_txt(path: Path, sections, book, refs, nums, toc_entries):
    out = [book["title"].upper(), book["subtitle"], book["author"], "",
           f"Status: {book['status']}", "=" * TXT_W, ""]
    chapter_titles = {c["n"]: c["title"] for c in book["chapters"]}
    for s in sections:
        kind, key = s["kind"], s["key"]
        if kind == "part":
            part = s["part"]
            out.append(f"PART {ROMAN_PARTS[part['n']].upper()} — {part['title'].upper()}")
            out.append("=" * TXT_W)
            out.append("")
            out += _wrap(part.get("strapline", ""))
            out.append("")
            out += _wrap(part.get("blurb", ""))
            out.append("")
            for cn in part["chapters"]:
                out.append(f"  {cn:02d}  {chapter_titles[cn]}")
            out.append("")
            continue
        if kind == "contents":
            out.append("CONTENTS")
            out.append("=" * TXT_W)
            out.append("")
            for k, text, level in toc_entries:
                if level == 0 and out and out[-1] != "":
                    out.append("")
                out.append(("" if level == 0 else "  ") + text)
            out.append("")
            continue
        if kind == "chapter":
            out.append(f"CHAPTER {s['n']} — {s['title'].upper()}")
            out.append("=" * TXT_W)
            out.append("")
            if s.get("deck"):
                out += _wrap(s["deck"])
                out.append("")
            blocks_txt(s["blocks"], nums, out, opening=True)
            continue
        out.append(s["title"].upper())
        out.append("=" * TXT_W)
        out.append("")
        if key == "fm01_title":
            out.insert(6, "")
        blocks_txt(s["blocks"], nums, out,
                   para_indent="" if key != "references" else "")
    # plain-text edition carries no cover; the title block above is the front page
    text = "\n".join(out).rstrip() + "\n"
    while "\n\n\n\n" in text:
        text = text.replace("\n\n\n\n", "\n\n\n")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path
