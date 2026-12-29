---
id: GRD-SET
title: Typesetting and text detail
skillset: graphic-design
summary: The numbers and details that make text read well: size, leading, measure, spacing, rag, hyphenation, emphasis, figures and punctuation, in print and on screen.
open_when: ["setting body text", "text looks grey, gappy or cramped", "choosing alignment and hyphenation", "setting headings and emphasis", "proofing typographic detail", "typesetting for the web"]
related: [typography.md, layout-and-grids.md, editorial-and-books.md, ../visual-art/graphic-image.md]
---

# Typesetting and text detail
Typesetting is the micro-typography that decides whether text is read or endured. Good setting avoids errors.
Great setting balances size, leading and measure together, spaces by eye, and gets the small marks right, so readers never notice any of it.

## Tier 1 · Master principles

### GRD-SET-01 · Set size, leading, measure and face as one decision
**Rule:** Choose body size, line spacing and line length together for the chosen face; changing one means re-checking the others.
**Why:** Butterick treats body text as these four variables. Typical body sizes are 10-12 pt in print and 15-25 px on the web, and half-point steps matter. Vignelli tied size and leading to column width: up to 70 mm takes 8/9 to 10/11 pt, up to 140 mm 12/13 or 14/16, wider 16/18 or 18/20.
**Apply:** Fix the column width from the layout, then set size and leading to it, then proof a full paragraph. Don't default to 12 pt.
**Source:** Matthew Butterick, "Point size", *Practical Typography*, [link](https://practicaltypography.com/point-size.html) · verified ; Massimo Vignelli, *The Vignelli Canon* (2009), [link](https://archive.org/stream/thevignellicanon/Vignelli,%20Massimo%20|%20The%20Vignelli%20Canon_djvu.txt) · verified
**See also:** GRD-SET-02, GRD-SET-03

### GRD-SET-02 · Keep the measure near 45-75 characters
**Rule:** Aim for about 66 characters per line in a single column, 40-50 in multiple columns, and stay within 45-90.
**Why:** Bringhurst gives 45-75 as satisfactory and 66 as ideal; Butterick allows 45-90; Ruder found lines over about sixty letters hard to read. Long lines make the eye lose its place on the return; short lines break phrases.
**Apply:** Quick check: two to three lowercase alphabets should fit one line. On the web, set measure in ems so it scales with the text.
**Source:** Matthew Butterick, "Line length", [link](https://practicaltypography.com/line-length.html) · verified ; Robert Bringhurst, via Richard Rutter, webtypography.net 2.1.2, [link](https://webtypography.net/2.1.2) · secondary ; Emil Ruder, "The Typography of Order", Neugraphic, [link](https://www.neugraphic.com/ruder/ruder-text2.html) · verified
**See also:** GRD-SET-01

### GRD-SET-03 · Leading at 120-145%, more for long, dark or big-x-height lines
**Rule:** Start body leading at 120-145% of the size, adding more for longer lines, darker faces, larger x-heights and sans serifs.
**Why:** Butterick's range; Bringhurst adds the conditions that want more space. In display, the opposite holds: Spiekermann's rule that the bolder the type, the closer the letter and line spacing applies to headlines.
**Apply:** Never use a word processor's "single" or "double" (about 117% and 233%); set an exact value. Recheck leading whenever you change measure.
**Source:** Matthew Butterick, "Line spacing", [link](https://practicaltypography.com/line-spacing.html) · verified ; Bringhurst via inkwell.ie, [link](https://www.typography.inkwell.ie/typographic-style.html) · secondary ; Erik Spiekermann, quoted by Paul Shaw, *Salon* (2011), [link](https://www.salon.com/2011/11/14/letter_spacing_imprint/) · secondary
**See also:** GRD-EDI-08

### GRD-SET-04 · Space for equal optical area, not equal gaps
**Rule:** Judge letter and word spacing by the white shapes between forms, not by measured distances.
**Why:** Ruder: letter combinations are governed by the interplay of the counters and the white of the set width. Shaw and Tschichold describe spacing as equalising optical area, so round and straight pairs need different gaps.
**Apply:** Check display type three letters at a time, or upside down, or squinting. Kern by eye at final size, then check one size smaller.
**Source:** Emil Ruder, *Typographie*, via Designer Daily review, [link](https://www.designer-daily.com/book-review-typography-by-emil-ruder-1037) · secondary ; Paul Shaw, *Salon* (above) · secondary
**See also:** GRD-TYP-12

### GRD-SET-05 · Letterspace capitals 5-12%, and open tracking as size drops
**Rule:** Track all caps and small caps by about 5-12% of the size; leave lowercase text alone; give very small text a little extra.
**Why:** Butterick's range (0.05-0.12 em); large headlines may need less. Spiekermann says tracking should open as type gets smaller. Tschichold insisted roman capitals always be letterspaced.
**Apply:** If the gaps could fit another letter, you've gone too far. Never vary tracking line to line to make text fit.
**Source:** Matthew Butterick, "Letterspacing", [link](https://practicaltypography.com/letterspacing.html) · verified ; Erik Spiekermann, *Type Journal* interview, [link](https://typejournal.ru/en/articles/An-Interview-with-Erik-Spiekermann-at-p98a) · verified ; Tschichold digest, Art=Work, [link](https://artequalswork.com/posts/form-of-the-book/) · secondary
**See also:** GRD-SET-04

### GRD-SET-06 · Pick alignment and hyphenation as a pair
**Rule:** Justified text needs hyphenation; ragged text may use a little. Choose by the engine and the content, not by habit.
**Why:** Experts split. Butterick: justification is a preference, mandatory hyphenation only with it, and he left-aligns where engines are weak (web, word processors). Typofonderie: avoiding hyphenation "at all costs" signals sloppy setting. Rutter advises against justifying on the web. Vignelli called justified setting contrived. Porter's Guardian justified news and ranged opinion left, so alignment itself signalled content type.
**Apply:** Justify only in layout software with good H&J, with hyphenation on. On the web, set ragged right. Consider alignment as a code for different kinds of content.
**Source:** Matthew Butterick, "Justified text", [link](https://practicaltypography.com/justified-text.html) · verified ; Typofonderie (above) · secondary ; Richard Rutter, webtypography.net 2.1.3, [link](https://webtypography.net/2.1.3) · verified ; Mark Porter, via *Design Observer*, [link](https://designobserver.com/the-guardians-new-european-look/) · secondary
**See also:** GRD-SET-07

### GRD-SET-07 · Shape the rag, but don't over-tune it
**Rule:** Hand-break bad line endings in ragged text, limit consecutive hyphens to two, and accept a gentle, uneven edge.
**Why:** Vignelli hand-broke lines to improve the rag. Shaw's survey finds two consecutive hyphens the common limit and Bringhurst mocking overly tight "pie-crust" rags. Shaw concludes wild rags usually come from the face, size and measure, not hyphenation.
**Apply:** If the rag is ugly everywhere, fix measure or size first. Only then hand-break the worst lines, never forcing a rhythmic zigzag.
**Source:** Paul Shaw, "Tiger Rag", *Print*, [link](https://www.printmag.com/article/hyphenation-justification-and-rags/) · secondary ; Massimo Vignelli, *The Vignelli Canon* (above) · verified
**See also:** GRD-SET-06

### GRD-SET-08 · Keep word spaces tight and even
**Rule:** In ragged text, word spaces stay constant; in justified text, they vary, so watch for rivers and wide gaps.
**Why:** Hochuli calls this layer micro-typography and names too-wide word spaces as the common failure. Rutter: loosely fitted or bold faces need wider word spaces, and big, tightly fitted type can take less. Tschichold kept no extra space after a full stop.
**Apply:** Squint at justified columns for vertical rivers. Tighten justification limits, add hyphenation, or rewrite a line before accepting gaps.
**Source:** Jost Hochuli, *Detail in Typography*, via Typofonderie, [link](https://typofonderie.com/gazette/the-typography-of-books/) · secondary ; Richard Rutter, webtypography.net 2.1.1, [link](https://webtypography.net/2.1.1) · verified
**See also:** GRD-SET-04

## Tier 2 · Advanced technique

### GRD-SET-09 · Choose a heading scale on purpose
**Rule:** Decide between small visible steps, a blunt single jump, or a modular ratio, according to the job.
**Why:** Experts disagree. Butterick: at most three heading levels, each the smallest visible step up, judged by eye, no modular scale. Vignelli: one clear jump, heads about twice text size. Tim Brown: build sizes from the body size where the face looks crispest times a meaningful ratio, and break the scale when the eye says so.
**Apply:** Use Butterick's small steps for documents and reports, Vignelli's jump for editorial and posters, a modular scale for systems that must generate many sizes.
**Source:** Matthew Butterick, "Headings", [link](https://practicaltypography.com/headings.html) · verified ; Massimo Vignelli, *The Vignelli Canon* (above) · verified ; Tim Brown, "More Meaningful Typography", *A List Apart*, [link](https://alistapart.com/article/more-meaningful-typography/) · verified
**See also:** GRD-LAY-03

### GRD-SET-10 · Hyphenate with at least two letters behind and three ahead
**Rule:** Leave two or more characters before a hyphen and carry three or more to the next line; switch hyphenation off for headings.
**Why:** Bringhurst's rule, adapted by Rutter: short fragments at line ends read as errors. Headings broken by hyphens lose their shape.
**Apply:** Set your layout app's hyphenation zone to these minimums, and add discretionary hyphens or no-break marks for names.
**Source:** Richard Rutter, webtypography.net 2.4.1, [link](https://webtypography.net/2.4.1) · verified ; Matthew Butterick, "Hyphenation", [link](https://practicaltypography.com/hyphenation.html) · verified
**See also:** GRD-SET-06

### GRD-SET-11 · Mark paragraphs with an indent or a space, never both
**Rule:** Use a first-line indent of one to four times the point size, or 4-10 pt between paragraphs; skip the indent on the first paragraph.
**Why:** Butterick: both together double-signal the break and waste space. Narrow columns want the low end of the indent range.
**Apply:** Pick one method per document. Indents for continuous prose, space for scannable, chunked text.
**Source:** Matthew Butterick, "First-line indents", [link](https://practicaltypography.com/first-line-indents.html) · verified
**See also:** GRD-EDI-07

### GRD-SET-12 · Emphasise with bold or italic, never both
**Rule:** Use italic for gentle emphasis in serif text and bold for strong; in sans, prefer bold.
**Why:** Butterick: sans italics are often only slightly slanted, so they barely register. Combining bold, italic and caps is shouting.
**Apply:** Keep punctuation next to emphasised words in the roman. Search the document for bold-italic and remove it.
**Source:** Matthew Butterick, "Bold or italic", [link](https://practicaltypography.com/bold-or-italic.html) · verified
**See also:** GRD-SET-13

### GRD-SET-13 · Use real small caps for acronyms in running text
**Rule:** Set mid-sentence acronyms in true, letterspaced small caps, never scaled-down capitals.
**Why:** Butterick: fake small caps have thin, mismatched strokes. Rutter (after Bringhurst) sets acronyms in spaced small caps so they don't shout, with exceptions such as two-letter place names and initials like JFK.
**Apply:** Use the font's smcp or c2sc features and check the web font actually includes them; some services strip OpenType features.
**Source:** Matthew Butterick, "Small caps", [link](https://practicaltypography.com/small-caps.html) · verified ; Richard Rutter, webtypography.net 3.2.2, [link](https://webtypography.net/3.2.2) · verified
**See also:** GRD-SET-14

### GRD-SET-14 · Match figures to their company
**Rule:** Use oldstyle (text) figures in running text and lining (titling) figures with capitals.
**Why:** Bringhurst, via Rutter, calls lining figures in running text illiterate: they jump out like capitals. Lining figures belong beside caps.
**Apply:** In CSS use font-variant-numeric; in layout apps set figure style per paragraph style. Check the face has both sets before choosing it for number-heavy text.
**Source:** Richard Rutter after Bringhurst, webtypography.net 3.1.1, [link](https://webtypography.net/3.1.1) · verified
**See also:** GRD-SET-13

### GRD-SET-15 · Get the punctuation right
**Rule:** Use curly quotes, apostrophes pointing down, en dashes for ranges, em dashes for breaks, the ellipsis character, and straight primes only for feet and inches.
**Why:** Butterick lists these as the clearest marks of amateur setting. Auto-correction gets leading apostrophes wrong ('70s comes out as an opening quote).
**Apply:** Run a search for straight quotes, double hyphens, three dots and apostrophes after spaces before every proof.
**Source:** Matthew Butterick, "Straight and curly quotes", [link](https://practicaltypography.com/straight-and-curly-quotes.html) and "Hyphens and dashes", [link](https://practicaltypography.com/hyphens-and-dashes.html) · verified
**See also:** GRD-SET-20

### GRD-SET-16 · Keep kerning on, and kern display by hand
**Rule:** Never switch off the font's kerning; manually kern headlines; use ligatures only where letters actually collide.
**Why:** Butterick calls manual kerning a mandatory professional skill. Ligatures fix collisions (check bold and italic); decorative ones like Th don't belong in body text.
**Apply:** At final size, check every display line for gaps around T, V, W, Y, quotes and figures. Turn off discretionary ligatures in text styles.
**Source:** Matthew Butterick, "Kerning", [link](https://practicaltypography.com/kerning.html) and "Ligatures", [link](https://practicaltypography.com/ligatures.html) · verified
**See also:** GRD-SET-04

### GRD-SET-17 · Use all caps for under a line, tracked
**Rule:** Reserve all caps for short items (headings, labels, captions), always letterspaced, applied as a style rather than typed.
**Why:** Butterick: caps lose word shape, so they suit only short runs. Typing text in caps locks you out of changing it later.
**Apply:** Use case-sensitive forms and cap-height figures where the font provides them.
**Source:** Matthew Butterick, "All caps", [link](https://practicaltypography.com/all-caps.html) · verified
**See also:** GRD-SET-05

### GRD-SET-18 · On screen, design for text that readers resize
**Rule:** Use unitless line-height and em-based measures so text and spacing scale together when readers zoom.
**Why:** Rutter: fixed line-heights overlap when text grows; web text often wants 1.3 or more; on the web extra leading splits above and below the line, unlike print.
**Apply:** Test at 200% zoom and at the narrowest supported width. If lines overlap or the measure collapses, fix units, not just values.
**Source:** Richard Rutter, webtypography.net 2.2.1, [link](https://webtypography.net/2.2.1) · verified ; Oliver Reichenstein, iA, [link](https://ia.net/topics/the-web-is-all-about-typography-period) · verified
**See also:** GRD-TYP-08

### GRD-SET-19 · Do a macro pass, then a micro pass
**Rule:** Fix grid, hierarchy and measure first; then go back for tracking, word space, hanging punctuation and breaks.
**Why:** Reichenstein separates macro structure from micro-typography; Hochuli named the detail layer micro-typography. Mixing passes leads to polishing lines that later reflow.
**Apply:** Lock the layout, then do one dedicated detail proof per spread or screen, ideally on paper or at 100% zoom.
**Source:** Oliver Reichenstein, iA (above) · verified ; Jost Hochuli, via Typofonderie (above) · secondary
**See also:** GRD-LAY-01

## Tier 3 · Fundamentals experts still slip on

### GRD-SET-20 · Purge typewriter habits
**Rule:** No double spaces after full stops, no tabs as tables, no blank lines for vertical space, no three-dot ellipses.
**Why:** Butterick lists these as the habits that mark amateur setting. They also break reflow and styles.
**Apply:** Search and replace before handover; use paragraph space settings and real tables.
**Source:** Matthew Butterick, "Typewriter habits", [link](https://practicaltypography.com/typewriter-habits.html) · verified
**See also:** GRD-SET-15

### GRD-SET-21 · Centre rarely, and break centred lines by sense
**Rule:** Use centred text for short, formal items, and set line breaks by phrase, never by the box edge.
**Why:** Vignelli kept centring for invitations, cards and letterhead addresses. Butterick: multiple centred lines need deliberate breaks or they look random.
**Apply:** Read centred lines aloud; each line should be a phrase. Insert manual breaks where it isn't.
**Source:** Matthew Butterick, "Centered text", [link](https://practicaltypography.com/centered-text.html) · verified ; Massimo Vignelli, *The Vignelli Canon* (above) · verified
**See also:** GRD-SET-07

### GRD-SET-22 · Check which Tschichold you are quoting
**Rule:** When citing Tschichold's rules, note the period: asymmetric, sans-serif modernism (1928) or classical book typography and the Penguin rules (late 1940s on).
**Why:** He reversed his own early dogma, so his rulebooks contradict each other. Quoting the wrong period gives the wrong advice for the job.
**Apply:** For books, use the later rules; for modernist display, the early ones. Verify figures quoted from digests against the original.
**Source:** Jan Tschichold, Wikipedia, [link](https://en.wikipedia.org/wiki/Jan_Tschichold) · secondary
**See also:** GRD-EDI-06

## Self-check before you ship
- [ ] Do size, leading and measure suit each other and the column?
- [ ] Is the measure inside 45-75 characters for body text?
- [ ] Are capitals and small caps tracked, and lowercase text left alone?
- [ ] Do alignment and hyphenation suit the engine and the content?
- [ ] Any rivers, wide word gaps, short hyphen fragments or stacked hyphens?
- [ ] Are emphasis, figures and small caps real, not faked?
- [ ] Are quotes, apostrophes, dashes and ellipses correct?
- [ ] Does screen text survive 200% zoom?

## See also
- [typography.md](typography.md) for choosing and pairing faces
- [layout-and-grids.md](layout-and-grids.md) for grids built from type
- [editorial-and-books.md](editorial-and-books.md) for book page and margin decisions
- [../visual-art/graphic-image.md](../visual-art/graphic-image.md) for type over images
