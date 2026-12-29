---
id: GRD-INF
title: Information design and data graphics
skillset: graphic-design
summary: Charts, diagrams, maps, pictograms and wayfinding: choosing forms, stating the finding, honest encoding, the chartjunk debate, and signs read at speed.
open_when: ["designing a chart, infographic or dashboard", "choosing a chart type", "a chart is accurate but unclear", "designing a map, diagram or transit map", "designing pictograms or wayfinding", "deciding how much decoration a chart can carry"]
related: [colour.md, typesetting.md, layout-and-grids.md, editorial-and-books.md, simplicity-and-reduction.md, ../motion-design-and-vfx/README.md]
---

# Information design and data graphics
Information design turns evidence into something people can see, compare and act on. Good charts are accurate.
Great ones pick the form from the question, say the finding in words, encode honestly, keep decoration on a leash, and are tested against what readers already know.

## Tier 1 · Master principles

### GRD-INF-01 · Choose the chart from the relationship you're showing
**Rule:** Name the relationship first (deviation, correlation, ranking, distribution, change over time, magnitude, part-to-whole, spatial, flow), then pick a form that suits it.
**Why:** The FT's Visual Vocabulary sorts chart forms by these relationships, so the question drives the form rather than habit or the tool's default.
**Apply:** Write "this chart shows how X ___ Y" and fill the blank (ranks against, changes over, deviates from). Pick from that family; if the brief mixes two relationships, make two charts.
**Source:** Financial Times Visual Journalism Team, Visual Vocabulary, [link](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary) · verified
**See also:** GRD-INF-12

### GRD-INF-02 · Put the finding in the headline
**Rule:** Title a chart with its main takeaway in plain words, and move exact definitions into a smaller description.
**Why:** Muth: give the main statement first and the precise data explanation later. Everyday phrasing ("higher than ever") beats jargon ("peaks", "median") for general readers.
**Apply:** Replace label titles ("Unemployment 2000-2024") with statements ("Unemployment is back to 2008 levels"). Keep measures, scope and source in small grey text below.
**Source:** Lisa Charlotte Muth, "What to consider when using text in data visualizations", Datawrapper (2022), [link](https://www.datawrapper.de/blog/text-in-data-visualizations) · verified
**See also:** GRD-INF-09

### GRD-INF-03 · Ask "compared to what?" and use small multiples
**Rule:** Show comparison by repeating one small chart across categories or times on a shared scale.
**Why:** Tufte frames quantitative reasoning around "compared to what?" and calls small multiples the best solution for a wide range of problems. Same layout and scale in each panel lets the eye compare.
**Apply:** Share axes when comparing magnitudes; free them only to show relative change within each panel, and say so. Prefer small multiples to animation when the reader must compare states.
**Source:** Edward Tufte on small multiples, via Wikipedia, [link](https://en.wikipedia.org/wiki/Small_multiple) · secondary
**See also:** GRD-INF-08

### GRD-INF-04 · Decide how much decoration a chart can carry
**Rule:** Strip decoration that competes with data for analytical readers; allow meaningful, data-bound imagery where memorability and engagement matter.
**Why:** Experts disagree. Tufte (1983) calls non-data-ink that adds nothing "chartjunk" and attacked Nigel Holmes' pictorial charts. Holmes replied that Tufte ignored the need to attract readers. Bateman et al. (2010) found embellished charts were remembered better over time. Kosara splits junk into harmful (busy backgrounds), harmless and helpful (annotations).
**Apply:** Decoration must never distort the data or block a value. For reports and dashboards, go minimal. For editorial and public audiences, an image tied to the data (not a background) is allowed.
**Source:** Chartjunk, Wikipedia (Tufte, Holmes, Bateman, Kosara), [link](https://en.wikipedia.org/wiki/Chartjunk) · secondary ; Edward Tufte, "Chartjunk" notebook, [link](https://www.edwardtufte.com/notebook/chartjunk/) · verified
**See also:** GRD-RED-16

### GRD-INF-05 · Don't let a diagram contradict what users already know
**Rule:** Simplify geography into a diagram only where users have no strong spatial model; where they do, keep enough real geography.
**Why:** Beck's Tube diagram dropped geography for topology (straight lines at 45 and 90 degrees, even spacing) and worked because Londoners had no clear picture of the city above. Bierut explains Vignelli's 1972 New York map failed because New Yorkers know the street grid, so liberties like a square Central Park were noticed and resented.
**Apply:** Ask what mental model readers bring. Distort only the parts they don't know, and test on locals.
**Source:** Michael Bierut, "Mr. Vignelli's Map", *Design Observer* (2004), [link](https://designobserver.com/mr-vignellis-map/) · verified ; Harry Beck, Wikipedia, [link](https://en.wikipedia.org/wiki/Harry_Beck) · secondary ; Massimo Vignelli, Wikipedia, [link](https://en.wikipedia.org/wiki/Massimo_Vignelli) · secondary
**See also:** GRD-INF-19

### GRD-INF-06 · Embrace complexity when readers will read slowly
**Rule:** For engaged audiences, design dense, layered graphics with context and uncertainty instead of over-simplified ones.
**Why:** Lupi's Data Humanism argues complexity is part of reality, dense visuals invite slow reading, and data is human-made: show context, gaps and approximation. This counters the minimal default for dashboards.
**Apply:** Give a dense graphic one clear entry layer (a headline and the main shape), then layers for exploration. Mark uncertainty visibly rather than hiding it in a footnote.
**Source:** Giorgia Lupi, "Data Humanism, my manifesto for a new data world", [link](http://giorgialupi.com/data-humanism-my-manifesto-for-a-new-data-world) · verified
**See also:** GRD-RED-09

### GRD-INF-07 · Show evidence, not a pitch
**Rule:** For technical decisions, use well-written documents with dense tables and graphics, not bullet-point slides.
**Why:** Tufte argues bullets show effects without causes and actions without actors, low-resolution slides drop scales and units, and pitching crowds out evidence. He cites the Columbia investigation's findings on slide-based engineering.
**Apply:** Replace a deck with a one-page summary matrix (11x17 if needed) plus a handout. Keep slides for images that support a talk.
**Source:** Edward Tufte, "PowerPoint Does Rocket Science", [link](https://www.edwardtufte.com/notebook/powerpoint-does-rocket-science-and-better-techniques-for-technical-reports/) · verified
**See also:** GRD-RED-16

## Tier 2 · Advanced technique

### GRD-INF-08 · Make sparklines word-sized and well marked
**Rule:** Set sparklines at text size inside sentences and tables, banked so slopes average about 45 degrees, with key points marked.
**Why:** Tufte designed sparklines as intense, simple, word-sized graphics. Banking to 45 degrees avoids spiky or flat profiles. A red dot on the last value ties it to the printed number; a grey band shows the normal range.
**Apply:** Mark first, last, high and low points only. No frames, boxes or backgrounds. Print in one colour or a restrained two-colour mix.
**Source:** Edward Tufte, "Sparkline theory and practice", [link](https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/) · verified
**See also:** GRD-COL-17

### GRD-INF-09 · Label directly and keep text to two sizes
**Rule:** Label lines and segments where they are instead of using a legend, and limit labels and annotations to two clear sizes.
**Why:** Muth: direct labels save the eye from shuttling between chart and key; annotations explain outliers and odd design choices. The boldest, largest text goes to the most important information, usually the title.
**Apply:** Delete the legend and label the series at their ends. On mobile, keep a key only if labels collide. Use bold, not a third size, for emphasis.
**Source:** Lisa Charlotte Muth, Datawrapper (2022) (above) · verified ; Cole Nussbaumer Knaflic, *Storytelling with Data* books page, [link](https://www.storytellingwithdata.com/books) · verified
**See also:** GRD-INF-02

### GRD-INF-10 · In pictograms, the symbol says no more than it must
**Rule:** Draw pictograms that show only what the fact requires, and arrange charts so the main point reads first and details after.
**Why:** Neurath's Isotype held that a symbol may not denote more than is necessary, and that a picture needing more than four looks has failed. Marie Neurath's "transformer" role converted data into graphics, a forerunner of today's information designer.
**Apply:** Remove any detail from a pictogram that doesn't change its meaning. Use repeated icons only for whole numbers, as the FT advises.
**Source:** Otto and Marie Neurath, Isotype Revisited, [link](https://isotyperevisited.org/) · secondary ; FT Visual Vocabulary (above) · verified
**See also:** GRD-RED-10

### GRD-INF-11 · Draw pictogram sets as one family, with motion where it helps
**Rule:** Build pictograms on a shared grid and logic so they read as a set, and give figures movement where the action matters.
**Why:** Aicher's Munich 1972 pictograms were built on grids and influenced the US DOT set. Calvert designed road-sign pictograms as one family, gave the children-crossing sign movement and based a deer on Muybridge's photographs. She redrew a road-works figure that read as a deep-sea diver.
**Apply:** Draw all icons on one grid with fixed stroke and corner rules. Test each on strangers; redraw any that gets a wrong reading.
**Source:** Margaret Calvert, "Reputations", *Eye* no. 107 (2025), [link](https://www.eyemagazine.com/feature/article/reputations-margaret-calvert) · verified ; Otl Aicher, Wikipedia, [link](https://en.wikipedia.org/wiki/Otl_Aicher) · secondary
**See also:** GRD-IDN-06

### GRD-INF-12 · Keep magnitude honest
**Rule:** Start bars and columns at zero, be wary of dual axes, and sort bars when rank matters.
**Why:** The FT's guide: magnitude charts must start at zero; dual-axis charts mislead easily; sorted bars make ranks readable.
**Apply:** For line charts of change, a non-zero baseline is fine if labelled; for bars, never. Replace dual axes with two aligned charts or an indexed scale.
**Source:** FT Visual Vocabulary (above) · verified
**See also:** GRD-INF-01

### GRD-INF-13 · Replace pies with sorted bars
**Rule:** Use a sorted horizontal bar chart instead of a pie unless "part of a whole" is the single point.
**Why:** Knaflic: eyes judge two-dimensional area poorly, so similar slices can't be compared and darker slices look bigger. The FT notes pie segments are hard to compare.
**Apply:** If you keep a pie, use one colour with a single highlighted slice, direct labels, and no 3D or explosion.
**Source:** Cole Nussbaumer Knaflic, "Death to pie charts", *Storytelling with Data* (2011), [link](https://www.storytellingwithdata.com/blog/2011/07/death-to-pie-charts) · verified ; FT Visual Vocabulary (above) · verified
**See also:** GRD-COL-03

### GRD-INF-14 · Use a map only when location is the point
**Rule:** Map data only when geographic pattern matters most; otherwise a chart is clearer.
**Why:** The FT advises spatial forms only where location is the key, citing Matthew Ericson's case against maps that should be charts. Choropleths suit rates, proportional symbols suit totals.
**Apply:** Ask whether the reader needs to know where, or only how much. If how much, sort a bar chart.
**Source:** FT Visual Vocabulary (above) · verified
**See also:** GRD-INF-05

### GRD-INF-15 · Give numbers before coloured verdicts
**Rule:** Show the values themselves before, or instead of, traffic-light categories.
**Why:** Tufte: stoplight colours dequantify data and hide the basis for their thresholds.
**Apply:** Where a status colour is required, print the number beside it and state the threshold in the key.
**Source:** Edward Tufte, "PowerPoint Does Rocket Science" (above) · verified
**See also:** GRD-COL-14

### GRD-INF-16 · Show trends and the right time window
**Rule:** Prefer long-run series to snapshots, and choose the time window deliberately.
**Why:** Tufte: trends give context and reduce recency bias. The FT warns the chosen period shapes the story and should give readers suitable context.
**Apply:** Show at least one full cycle of the data. If you crop the window to make a point, say why in the description.
**Source:** Edward Tufte (above) · verified ; FT Visual Vocabulary (above) · verified
**See also:** GRD-INF-08

### GRD-INF-17 · Letter signs for the speed they're read at
**Rule:** Design sign lettering and spacing for the reading speed and distance of the place.
**Why:** Calvert's Transport lettering has small quirks for reading at speed; for slower rail reading she drew a separate face. Kinneir based direction-sign spacing on the width of the capital I.
**Apply:** Define the viewing speed and distance for each sign type, then set letter height and spacing from a fixed unit, not by eye per sign.
**Source:** Margaret Calvert on Jock Kinneir, *Eye* no. 107 (above) · verified
**See also:** GRD-IDN-10

### GRD-INF-18 · Sketch the data by hand before the software
**Rule:** Explore a dataset on paper to find its structure before choosing a tool or template.
**Why:** Lupi sketches with data away from screens to reveal structure, raise questions and invent forms that templates can't.
**Apply:** Draw three rough shapes of the data on paper (by time, by group, by outlier). Only then decide the form.
**Source:** Giorgia Lupi (above) · verified
**See also:** GRD-CON-12

### GRD-INF-19 · Prioritise routes, transfers and landmarks
**Rule:** In transit and wayfinding maps, give the most weight to routes, interchanges and a few landmarks, not true distances.
**Why:** Wyman's Washington Metro map put clear routes, stations, transfers and certain landmarks ahead of geographic accuracy.
**Apply:** Rank map content by the decisions riders make. Interchanges first, then line order, then landmarks; drop geography that doesn't change a decision.
**Source:** Lance Wyman, Wikipedia, [link](https://en.wikipedia.org/wiki/Lance_Wyman) · secondary
**See also:** GRD-INF-05

### GRD-INF-20 · Say when correlation isn't causation
**Rule:** When showing correlation, state plainly whether a causal link is claimed.
**Why:** The FT notes readers often assume causation from a scatterplot unless told otherwise.
**Apply:** Add a one-line note under any correlation chart: "linked, not proven to cause" or the evidence for cause.
**Source:** FT Visual Vocabulary (above) · verified
**See also:** GRD-INF-02

## Tier 3 · Fundamentals experts still slip on

### GRD-INF-21 · Always include scales and units
**Rule:** Show the scale, units and baseline on every chart.
**Why:** Tufte found low-resolution slides routinely drop measurement scales, leaving evidence unquantified.
**Apply:** Before export, check each chart for axis units, the baseline and the data source.
**Source:** Edward Tufte (above) · verified
**See also:** GRD-INF-12

### GRD-INF-22 · Keep branding out of the data area
**Rule:** Don't put logos, frames and template decoration inside or around charts.
**Why:** Tufte measured logos and boxed titles taking about a fifth of slide space, crowding out content.
**Apply:** Move branding to a single small mark at the edge of the page, never inside the plot area.
**Source:** Edward Tufte (above) · verified
**See also:** GRD-RED-16

### GRD-INF-23 · Put sources and notes in small grey text
**Rule:** Give the source line and notes the lowest visual weight, but never omit them.
**Why:** Muth places sources and supporting notes in small grey type as low-priority information that must still be present.
**Apply:** Set a dedicated note style: smaller, grey, same face. Include source, date and any data caveat.
**Source:** Lisa Charlotte Muth, Datawrapper (2022) (above) · verified
**See also:** GRD-INF-09

## Self-check before you ship
- [ ] Can I name the relationship this chart shows, and is the form from that family?
- [ ] Does the headline state the finding in plain words?
- [ ] Are bars at zero, dual axes avoided, ranks sorted?
- [ ] Are labels direct, with no more than two text sizes?
- [ ] Is decoration tied to the data, or stripped for analytical readers?
- [ ] Does the diagram respect what users already know about the territory?
- [ ] Are scales, units, sources and uncertainty shown?
- [ ] Did a stranger read each pictogram correctly?

## See also
- [colour.md](colour.md) for palettes in charts and maps
- [typesetting.md](typesetting.md) for figures and small text
- [editorial-and-books.md](editorial-and-books.md) for charts inside editorial pages
- [../motion-design-and-vfx/README.md](../motion-design-and-vfx/README.md) for animated data and explainers
