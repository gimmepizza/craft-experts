---
id: GRD-COL
title: Colour in design
skillset: graphic-design
summary: Colour as a design system: relativity, lightness first, limited and ownable palettes, colour as code, data palettes, contrast and accessibility, print and screen.
open_when: ["choosing a palette for a brand, poster or publication", "colours look garish or muddy", "colouring a chart or map", "checking contrast and accessibility", "brand colours don't work in charts", "colour for print versus screen"]
related: [information-design.md, identity-and-logos.md, posters.md, covers-and-thumbnails.md, ../visual-art/colour.md, ../colour-grading/README.md]
---

# Colour in design
In design, colour is less about beauty than about job: to be seen, to code, to identify, to set a mood. Good palettes are pleasant.
Great ones are built on lightness, use few hues with clear roles, come from the subject, stay consistent in meaning, and survive greyscale, colour-blindness and the printing press. (For colour in painting, see ../visual-art/colour.md.)

## Tier 1 · Master principles

### GRD-COL-01 · Judge colour in context, never as a swatch
**Rule:** Decide colours on the actual layout at the actual size beside their real neighbours.
**Why:** Albers' Interaction of Color teaches that a colour's appearance depends on the colours around it, through direct perception rather than colour systems.
**Apply:** Never approve a palette from a swatch sheet. Place each colour on the real background, beside the real image, and recheck after any neighbour changes.
**Source:** Josef Albers, *Interaction of Color*, Yale University Press, [link](https://yalebooks.yale.edu/book/9780300179354/interaction-of-color/) · secondary
**See also:** ../visual-art/colour.md

### GRD-COL-02 · Build on lightness first; hue is the second layer
**Rule:** Make sure the design works in values alone, then add hue.
**Why:** Cassandre built poster visibility on light against dark. In data, viewers read lightness steps better than hue changes (matplotlib's colormap guidance), and Muth's greyscale test shows hue-only differences merge into one grey.
**Apply:** Desaturate every design before sign-off. If the key element, text or category boundary vanishes, change values, not hues.
**Source:** A.M. Cassandre, estate site, [link](https://www.cassandre-france.com/views-on-posters) · verified ; Matplotlib, "Choosing Colormaps", [link](https://matplotlib.org/stable/users/explain/colors/colormaps.html) · verified ; Lisa Charlotte Muth, "How to pick more beautiful colors", Datawrapper (2020), [link](https://www.datawrapper.de/blog/beautifulcolors) · verified
**See also:** GRD-POS-08, GRD-COV-09

### GRD-COL-03 · Make grey the workhorse; spend strong colour on what matters
**Rule:** Put context, structure and secondary data in greys, and reserve saturated colour for the few things readers must see.
**Why:** Muth calls grey the most important colour in data vis. Tufte mutes sparkline contrast and keeps a grey band for the normal range. Scher's Public Theater posters spent fluorescent red only on key words.
**Apply:** Start every chart or layout in greys. Add one accent for the single most important element, then a second only if a second message exists.
**Source:** Lisa Charlotte Muth, "Your friendly guide to colors in data visualisation", Datawrapper (2018), [link](https://www.datawrapper.de/blog/colors/) · verified ; Edward Tufte, "Sparkline theory and practice", [link](https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/) · verified ; Paula Scher, Typeroom, [link](https://www.typeroom.eu/article/war-lust-type-how-paula-schers-typographic-affair-public-theater-redefined-our-culture) · secondary
**See also:** GRD-INF-15

### GRD-COL-04 · Limit the palette; the limit becomes the identity
**Rule:** Work with as few colours as the job allows, and treat constraint (budget, print process) as a source of style.
**Why:** Games worked in about four bold colours. Reid Miles had one or two colours for Blue Note covers. Poor printing pushed the Polish Poster School to simple shapes and strong colour. Each limit produced a recognisable look.
**Apply:** Design first in two colours plus paper. Add a third only when a specific job needs it.
**Source:** Abram Games, via Jim Carroll's blog, [link](https://www.jimcarrollsblog.com/blog/2019/6/5/aim0psmc305ulzp2fasdyfhhq8qxkj) · secondary ; Reid Miles, Wikipedia, [link](https://en.wikipedia.org/wiki/Reid_Miles) · secondary ; Polish School of Posters, Wikipedia, [link](https://en.wikipedia.org/wiki/Polish_School_of_Posters) · secondary
**See also:** GRD-POS-09, GRD-COV-14

### GRD-COL-05 · Take the palette from the subject
**Rule:** Derive colours from the content, place or meaning, not from a trend palette.
**Why:** Aicher built Munich 1972 from Alpine tones (blues, white, green, orange, silver). Crouwel's Hiroshima poster used orange-red with heavy black type from the subject.
**Apply:** List three colours the subject suggests (its landscape, materials, history). Build the palette from one of them and adjust for contrast.
**Source:** Otl Aicher, Wikipedia, [link](https://en.wikipedia.org/wiki/Otl_Aicher) · secondary ; Wim Crouwel, Neugraphic, [link](https://www.neugraphic.com/wim/crouwel-text1.html) · secondary
**See also:** GRD-POS-11

### GRD-COL-06 · Use colour as a code, and keep one meaning per colour
**Rule:** Assign each colour one role across the whole system (department, genre, category) and never reuse it for something else.
**Why:** Penguin colour-coded genres (orange fiction, green crime, dark blue biography). Aicher gave each Munich department its own colour, down to staff uniforms. Muth warns reusing a colour for unrelated data confuses readers.
**Apply:** Write a colour key for the whole project, not per page. Audit finished work for any colour doing two jobs.
**Source:** Penguin Books, Wikipedia, [link](https://en.wikipedia.org/wiki/Penguin_Books) · secondary ; Otl Aicher, Wikipedia (above) · secondary ; Lisa Charlotte Muth, Datawrapper (2018) (above) · verified
**See also:** GRD-IDN-06, GRD-COV-06

## Tier 2 · Advanced technique

### GRD-COL-07 · Match the scheme to the data: sequential, diverging, qualitative
**Rule:** Use lightness ramps for ordered data, two hues around a light middle for data with a meaningful midpoint, and distinct hues of similar lightness for categories.
**Why:** Brewer's schemes define these three types; diverging schemes can shift the midpoint for uneven classes. Muth recommends a light grey rather than white middle, and warns a single-hue ramp implies a ranking categories don't have.
**Apply:** Identify the data type before choosing colours. For uneven diverging classes, drop steps from one side rather than stretching the scale.
**Source:** Cynthia Brewer, ColorBrewer, "Learn more: schemes", [link](https://colorbrewer2.org/learnmore/schemes_full.html) · verified ; Lisa Charlotte Muth, Datawrapper (2018) (above) · verified
**See also:** GRD-INF-01

### GRD-COL-08 · Retire rainbow colour maps
**Rule:** Use perceptually uniform maps (viridis, cividis and kin) instead of jet or rainbow for continuous data.
**Why:** Matplotlib's guidance: rainbow maps have uneven lightness that creates false bands and dark-light-dark reversals that fail in greyscale; equal data steps should look like equal colour steps.
**Apply:** Plot the lightness (L*) of your colour map; it should rise steadily. Reserve cyclic maps for wrapping data like direction or time of day.
**Source:** Matplotlib, "Choosing Colormaps" (above) · verified
**See also:** GRD-COL-02

### GRD-COL-09 · Cap categorical colours at about seven
**Rule:** Use no more than about seven category colours; beyond that, group categories or change the chart.
**Why:** Muth: past roughly seven, readers must keep checking the key. Style guides typically define 3 to 10 colours, and larger palettes need more documentation to stay consistent.
**Apply:** Merge minor categories into "other" in grey, or use small multiples with one highlight colour each.
**Source:** Lisa Charlotte Muth, Datawrapper (2018) and "A detailed guide to colors in data vis style guides" (2022), [link](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides) · verified
**See also:** GRD-INF-03

### GRD-COL-10 · Adapt brand colours before using them in charts
**Rule:** Don't drop logo colours straight into data graphics; darken, desaturate or reserve them.
**Why:** Muth notes logo colours are often too saturated for large areas and may carry unwanted associations. Some organisations keep the brand colour for single-series charts only, so it never looks more important than other categories.
**Apply:** Derive a chart palette from brand hues with adjusted saturation and lightness. Define several greys with a slight brand tint.
**Source:** Lisa Charlotte Muth, Datawrapper (2022) (above) · verified
**See also:** GRD-IDN-06

### GRD-COL-11 · Shift off pure hues and avoid neon
**Rule:** Nudge hues away from the pure primaries and secondaries, and avoid full saturation with full brightness.
**Why:** Muth: hues at exact 60-degree steps look harsh; full-saturation, full-brightness colours feel stressful. Greens leaning blue or yellow behave better; warm colours with blue give distinct, colour-blind-friendly sets.
**Apply:** In HSB, keep accents below 100/100. When a palette looks off, adjust saturation and lightness before adding new hues.
**Source:** Lisa Charlotte Muth, Datawrapper (2020) (above) · verified
**See also:** GRD-COL-12

### GRD-COL-12 · Keep backgrounds quiet
**Rule:** Use very light, low-saturation backgrounds, or dark ones under about 20% saturation, and avoid pure black on screen.
**Why:** Muth: colourful backgrounds distract from content and limit the palette that can sit on them.
**Apply:** Test the accent colours on the chosen background at 3:1 contrast or more; if several fail, change the background, not every accent.
**Source:** Lisa Charlotte Muth, Datawrapper (2020) (above) · verified
**See also:** GRD-COL-15

### GRD-COL-13 · Balance the visual weight of categories
**Rule:** Equalise how loud each category colour is, unless one is meant to dominate.
**Why:** Muth: bright colours pop and dark ones recede; desaturating brights and enriching darks keeps any category from dominating by accident.
**Apply:** Squint at the chart. If one non-highlighted category jumps out, tone it down.
**Source:** Lisa Charlotte Muth, Datawrapper (2020) (above) · verified
**See also:** GRD-COL-03

### GRD-COL-14 · Never let colour carry meaning alone
**Rule:** Back up every colour-coded distinction with another cue: label, shape, pattern, position or a 3:1 lightness difference.
**Why:** WCAG 1.4.1 forbids colour as the only visual means of conveying information. Red-green is the most common deficiency, so red-versus-green coding fails many readers (matplotlib).
**Apply:** Run a colour-blindness simulation on every chart and map. Add direct labels or pattern where categories merge.
**Source:** W3C, Understanding SC 1.4.1 Use of Color, [link](https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html) · verified ; Matplotlib (above) · verified
**See also:** GRD-INF-09

### GRD-COL-15 · Meet contrast minimums, and exceed them for thin type
**Rule:** Keep text at 4.5:1 against its background, large text (18 pt, or 14 pt bold) and graphic elements at 3:1, and add more for thin or unusual faces.
**Why:** WCAG derives 4.5:1 from a 3:1 baseline adjusted for moderate low vision; thin strokes need more contrast than the threshold suggests. Logotypes are exempt, but the text around them is not. Muth notes many chart palettes miss the 3:1 graphic target.
**Apply:** Check every text-background pair with a contrast tool. Where brand colours fail, use them for shapes and set text in a darker tint.
**Source:** W3C, Understanding SC 1.4.3 Contrast (Minimum), [link](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html) · verified ; Lisa Charlotte Muth, Datawrapper (2022) (above) · verified
**See also:** GRD-TYP-20

### GRD-COL-16 · Design the overlaps
**Rule:** Where colours overlap, choose the mixing behaviour deliberately; it can become part of the meaning.
**Why:** Pentagram's Mastercard refresh changed the overlap of the circles to an additive mix that glows orange rather than darkening.
**Apply:** Test multiply, screen and flat-colour overlaps. In print, decide whether to overprint or knock out with the printer.
**Source:** Pentagram, Mastercard, [link](https://www.pentagram.com/work/mastercard/story) · verified
**See also:** GRD-IDN-03

### GRD-COL-17 · Treat paper and ink as colours, and print fine graphics simply
**Rule:** Count the paper as a colour, test reversals like light ink on dark stock, and print fine detail in one or two inks.
**Why:** Abedini tests white ink on grey card instead of grey on white. Tufte prints sparklines in one colour or a restrained two-colour mix to avoid gritty colour-dot noise.
**Apply:** Proof on the real stock early. For small type and thin lines, use a single solid ink rather than a four-colour build.
**Source:** Reza Abedini, Antalis *Book of 12*, [link](https://www.antalis.co.uk/bo12-reza-abedini) · verified ; Edward Tufte (above) · verified
**See also:** GRD-POS-12

## Tier 3 · Fundamentals experts still slip on

### GRD-COL-18 · Check colour meanings with the actual audience
**Rule:** Test colour associations with people from the target culture, and avoid lazy stereotypes.
**Why:** Muth notes colour meanings vary across cultures and recommends asking people from the audience; she also advises against pink-blue coding for gender.
**Apply:** Before launch in a new market, show the palette to three local readers and ask what each colour suggests.
**Source:** Lisa Charlotte Muth, Datawrapper (2018 and 2022) (above) · verified
**See also:** GRD-COL-06

### GRD-COL-19 · Design the mark in one colour first
**Rule:** Make sure a logo works in a single flat colour before adding any palette.
**Why:** Rand required a logo to reproduce in one colour; colour should add to a mark, not hold it up.
**Apply:** Build the mark in black, approve it, then assign colour. Keep a one-colour version in every guideline.
**Source:** Paul Rand, "Logos, Flags, and Escutcheons" (1991), [link](https://www.paulrand.design/writing/articles/1991-logos-flags-and-escutcheons.html) · verified
**See also:** GRD-IDN-08

### GRD-COL-20 · Explain every colour that encodes data
**Rule:** Give each data colour a legend, direct label or explanation.
**Why:** Muth: any colour that represents a variable needs a clear key; readers otherwise guess.
**Apply:** For every coloured mark, ask "where does the reader learn what this means?" If nowhere, label it.
**Source:** Lisa Charlotte Muth, Datawrapper (2018) (above) · verified
**See also:** GRD-INF-09

## Self-check before you ship
- [ ] Did I judge colours on the real layout, not on swatches?
- [ ] Does the design work in greyscale?
- [ ] Is grey doing the structural work, with accents only on what matters?
- [ ] Does each colour have one meaning across the system?
- [ ] Is the data scheme right for the data type, with no rainbow map?
- [ ] Does any information depend on colour alone?
- [ ] Do all text pairs pass 4.5:1 (3:1 for large text and graphics)?
- [ ] Have I proofed on the real paper or the worst real screen?

## See also
- [information-design.md](information-design.md) for colour in charts and maps
- [identity-and-logos.md](identity-and-logos.md) for brand colour systems
- [posters.md](posters.md) for limited palettes at scale
- [../visual-art/colour.md](../visual-art/colour.md) for colour in painting and illustration
- [../colour-grading/README.md](../colour-grading/README.md) for colour in moving images
