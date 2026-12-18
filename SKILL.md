---
name: conjectures-figures
license: MIT
metadata:
  version: "1.1.0"
description: "Draw, revise, or review editable scientific figures in the style of Genome Gazing and its companion paper. Use for Conjectures entry numbers, mechanism diagrams with supporting evidence, sequence tracks, gene neighborhoods, experimental comparisons, metabolic pathways, and journal plates. Look up visual techniques across all 270 entries or paper figures F1–F5 and S1–S10."
---

# Conjectures Figures

Start with the user's question, source data and target width. Use English for labels, captions, and deliverables unless the user specifies another language. Respect the target journal's requirements. The instructions below work offline. Follow the reference links only when a specific layout or source needs closer inspection.

## Choose a reference

- **A catalog entry** such as #4 refers to the website. Use a mechanism diagram with supporting evidence by default. Open the [complete entry index](references/genome-gazing.md) and follow the entry number to its visual walkthrough. Every entry has one, including entries without separate evidence files.
- **A paper figure** such as F4 or S4 refers to the technical paper. Use the [paper section map](references/chapters.md) and [panel guide](references/panels.md). F4 and website entry #4 cover different topics.
- **A new dataset** calls for the simplest layout that reveals the comparison. Choose a visual precedent for the relationship being shown. Use the user's data and terminology. If the request only asks for a reference, return the entry or figure number, location and source link.

For a specific entry, run `python3 scripts/atlas.py --id 4 --guide` from the skill directory. The guide reports the design analysis and lists the main figure and every accompanying evidence and experimental figure in reading order. Add `--role all` to include the social preview. Use `--chapter 2 --role evidence --layout side-by-side` to find examples across a chapter. Load only the records needed. Distinguish measurements recorded in the index from details you have inspected in the source image.

## Plan the figure

1. Write one sentence naming the comparison, the observed difference and the strength of the evidence. Keep observations, model predictions, experimental support and established mechanisms distinct.
2. Give each panel a question. Start with the item that needs the most width, then position the measurements and controls that test its interpretation. Retain units, sample order, denominators, meaningful negative results and the original uncertainty.
3. Keep names, abbreviations, symbols and group colors stable throughout the manuscript. Carry a small recognizable feature from the diagram into the row labels of its supporting plots.
4. When data are missing, draw the supported parts and identify the gaps. Empty axes or a labeled schematic are appropriate. Never fabricate measurements, bands, micrographs or structures.
5. Deliver editable artwork and a rendered preview unless the user requested another format. Preserve the underlying values and plotting code for quantitative work.

## Website figures

### Main figure

Start with `viewBox="0 0 800 640"` and side margins near 20 units. In a typical layout, put **a** near (20, 27), **b** near (20, 433), and **c** near (418, 433). These coordinates are label baselines, measured in SVG user units from the top left. Set the lower panel widths after laying out the labels.

- **Panel a** introduces the two states or alternatives. Repeat the same outline, track, grid or species row. Change only the feature that carries the comparison. Place an inset directly below its source region and connect it with short leaders.
- **Panels b and c** answer separate questions. A count and a control, a positional pattern and a frequency, or a model and an independent measurement can work well together. Give each panel a short title that states what the data support. If a single comparison is sufficient, use one plot.
- **Line styles** distinguish evidence. Use a small legend near the upper right, with a solid example for observed features and a dashed example for proposed ones. Try `stroke-dasharray="4 3"`. Apply dashes only to the uncertain edge or outline. Give expected values, unobserved features and hypotheses separate labels. Entry #235 illustrates why this matters.
- **Typography** starts with Inter, then Arial or a legible sans serif. Use bold lowercase letters at 21, short titles at 19, object names at 16–17 and ticks or notes at 14–15. Keep the full caption outside the artwork. When the title makes an inference, use a qualifier such as “may” or “predicted.”
- **Scaling** matters. A 15-unit label at 160 mm wide prints at about 8.5 pt. At 85 mm it falls to 4.5 pt. Split the panels or reflow the labels for a single column.
- **Exceptions** are useful. Of 270 main figures, 259 use 800 × 640 and 266 align b and c horizontally. Entry #11 offsets the lower panels, #32 stacks three full-width rows, #66 uses two rows, and #191 places a tall comparison on the left with two smaller panels on the right.

Use a white canvas, outlines near 0.75–1 unit and emphasized outlines up to 1.5. Start with one pair of accent colors and use position or shape to preserve meaning in grayscale.

| Role | Website colors |
|---|---|
| Text and secondary labels | `#1F1E1D` and `#5E5D59` |
| Outlines, dividers and shared features | `#4D4C48`, `#D1CFC5`, `#DEDCD1` |
| Focal object | `#E08057` and `#FADFCE` |
| Comparator | `#557795` and `#CBD9E5` |
| Site or local highlight | `#F0D174` and `#F8F0C9` |

The [editable template](assets/web-layout.svg) uses simulated values. Replace the example labels, values, point coordinates, bar widths and caption together. See the [website palette](assets/web-palette.json) and [measurement notes](references/web-standard.md).

### Supporting figures

Start at width 800 and let content determine height. The median evidence figure is 448 units high. Of 766 evidence figures, 440 use two adjacent panels, 16 use two stacked panels, 13 carry letters a–c, and 297 have no panel letters. Unlettered figures can still contain several comparisons.

Use adjacent plots for short comparisons and stack long alignments on the same coordinate system. Repeat the denominator whenever the population changes. Entry #4 separates quantitative mass comparisons from sample detection, #20 shows a narrow measurement interval, #23 uses a log axis for ranks, and #48 mirrors bars around a common zero. Consult the [evidence design guide](references/evidence-style.md) when changing plot types.

The six experimental files in #31–#34 include results and validation views. Retain aspect ratios, channels, lanes and scale bars. Disclose when two crops or references come from the same experiment. The 1200 × 630 social previews and chapter illustrations are useful for cover composition. Keep textures outside data panels.

### All eight chapters

Follow each chapter link for every entry, its panel design, and the corresponding evidence and experimental figures. The counts include the main figures.

| Chapter | Entries | Scientific figures | First design decision |
|---|---:|---:|---|
| [1. New nucleotides and genetic codes](references/entries/01.md) | 44 | 160 | Align codon, recognition feature and product before enlarging the part that changes. |
| [2. Nature's gene editors](references/entries/02.md) | 60 | 252 | Align repeat centers to their positions on a continuous reference track. |
| [3. Novelties and oddities in splicing](references/entries/03.md) | 43 | 157 | Keep fragment colors and end labels stable through changes in order. |
| [4. Extensions of the central dogma](references/entries/04.md) | 3 | 17 | Sequence successive states, branch alternatives and compare changed characters by column. |
| [5. Genome rearrangement and chromosome biology](references/entries/05.md) | 33 | 125 | Fix flanks and boundaries, then give the overview and close-up separate scales. |
| [6. Mobile DNA and gene transfer](references/entries/06.md) | 33 | 132 | Separate host outlines from tracked segments. Use neutral connectors for unknown direction. |
| [7. Origins of cellular complexity](references/entries/07.md) | 33 | 124 | Carry an identifier across scales. Separate predicted and measured structures. |
| [8. Animal and human biology](references/entries/08.md) | 21 | 75 | Assign stable rows to species, parents or samples. Retain and explain empty positions. |

For a shorter tour of recurring visual decisions, see [comparative examples](references/theme-style.md). For complete coverage, use the chapter links above.

## Paper figures

### Organize the plate

| Scientific task | Composition | Details to preserve |
|---|---|---|
| Workflow with multiple inputs | Overview across the top, then one row per route | Align input, inset, analysis and output columns. Put quantities and units below actions. |
| Time series and model comparison | Metric definition, parallel plots and a shared timeline | Use pale period shading and direct labels at curve ends. Distinguish models and data sources separately. |
| Mechanism and experiment | Group the design next to its measured readout | Keep sample and lane order. Let wide gels and spectra span a row. |
| Multiple cases | Repeat object, hypothesis and discriminating evidence | Use a small silhouette or species name for orientation. Six cases may fit a three-column grid. |
| Method evaluation | Task diagram, controls with shared labels, then a matrix | Emphasize the primary method. Retain baseline, units and sample definitions. |
| Genomic locus or sequence | Stack genes, local alignment and readout on a common axis | Draw genes as directional arrows, domains as rectangles and sequence as monospaced characters. Align landmarks. |
| Pathway or genome-scale metabolic model | Compartments and direction at left, conditions or evidence at right | Label transport and reaction direction. Encode predictions and measurements separately. Preserve units for flux, concentration and abundance. |

### Set the final size

Choose about 85 mm for one column or 162–180 mm for full width. Adapt height to the content. Use white space, flat fills, thin contours and short leaders. Keep the plate title and caption outside. Place bold lowercase panel letters at the upper left in reading order, aligned within each row. Omit a letter for a stand-alone plot. Reflow text for projection.

Choose Arial, Helvetica or Liberation Sans. Use a monospaced face for sequence. Follow field conventions for italic scientific names and gene symbols, and use upright protein names. Lora is suitable for captions. The paper's 2,000-pixel figures occupy about 162.2 mm in the PDF. In-figure type sizes, line weights and colors are approximations from raster artwork.

| Element | Compact paper appearance | Starting point for a new plate |
|---|---|---|
| Panel letter | 7.5–9 pt | 9–10 pt |
| Axis title or annotation | 6–6.5 pt | 7–8 pt |
| Ticks, legends and sequences | 5.5–6 pt | 6.5–7.5 pt |
| Outline or axis | 0.32–0.50 pt | 0.45–0.65 pt |
| Data line | 0.85–1.1 pt | 1–1.3 pt |
| Leader | 0.28–0.4 pt | 0.4–0.5 pt |
| Marker diameter | 2.5–3.5 pt | 3–4 pt |
| Clear space | 2–5 mm | Measure from the outside of labels and legends. |

### Paper palette

Lay out the context in grays, then add one or two accents. Retain conventional fluorescence channels and confidence scales when those carry scientific meaning. The [paper palette](assets/palette.json) and [paper measurements](references/standard.md) provide additional detail.

| Role | Approximate colors |
|---|---|
| Paper, text, outline, rule | `#FFFFFF` `#151515` `#231F20` `#B2B3B7` |
| Context and controls | `#E6E7E9` `#D2D3D5` `#C7C8CA` `#949599` `#78797D` `#58595B` |
| Domain or focal feature | `#FBC740` `#FDDF96` `#FFF1CA` `#FFFBEF` |
| Data or sequence track | `#1FA8DF` `#69BEE7` `#CBEFFB` |
| Structural source or second object | `#C9A1D6` `#874F9F` `#F6EEFB` |
| Models and time windows | `#DA7757` `#F4B7A2` `#8C301B` `#FCF3EE` |
| Additional categories | `#7A2415` `#009D94` `#4A9F65` |

## Evidence and export checks

- Anchor bars at zero. Center signed differences at zero and ratios at one. Retain individual observations and connect paired samples by identity. Mark scale changes and show zeros separately on log scales.
- Distinguish fitted curves from lines connecting measurements. Define ranges, SD, SE or confidence intervals accurately. Never add error bars without supporting measurements. Prefer fine bottom and left axes, short outward ticks and subtle reference lines.
- If heatmap numbers are counts and colors are proportions, explain both and state the denominator. Label the color scale and any meaningful midpoint. Distinguish zero, missing and unmeasured cells.
- Label strand direction, termini, residue numbers, gaps and physical scales. Disclose breaks, magnification and schematic lengths. Use consistent camera angles in structural comparisons. A silhouette can convey topology only.
- Preserve experimental images and resolution. Align conditions with lanes. Disclose crops, splices, reuse and changes to image display. Apply comparable display settings throughout a comparison.
- Separate modeled flux from measured abundance. An in vitro activity measurement alone cannot establish transport, physiological flux or a complete pathway. Use arrow width for flux only with a defined mapping. Distinguish missing values, infeasible solutions and predicted zero flux.
- Write a caption with a bounded claim, followed by panel explanations in order. Include sample counts, replicates, units, statistics, encodings and image processing where relevant. Check every quantity, label, symbol and cross-reference at the final physical width, then inspect clipping and grayscale legibility.
- Save SVG text as text and name panel groups when possible. For a reproducible paper-style example, run `python3 scripts/demo.py --out out` with NumPy and Matplotlib. See the [example caption](references/example.md) and the helpers in `scripts/figure_style.py`.
