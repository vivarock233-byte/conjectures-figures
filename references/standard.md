# Design specifications for the paper figures

## What the PDF shows

The 53-page paper contains 15 JPEG images. Each is 2,000 px wide and appears at 459.75 pt in the PDF, equivalent to about 162.2 mm at 313 ppi. The width-to-height ratios of F1–F5 are approximately 1.07, 1.06, 1.06, 1.06 and 1.06. S4, S5, S6 and S8 are wider, with ratios of about 1.64, 1.41, 1.50 and 1.31, respectively. Let the data determine the height. Avoid cropping figures to a square.

Labels inside the figures are rasterized. The visible height of the lowercase panel letter **a** measures about 17–22 px in sampled figures. Outlines in S2b are typically 1–3 px thick. The estimates below reproduce similar proportions. The PDF does not identify the fonts inside the figures or the software that produced them. Font objects and text transformations in the PDF establish that the titles and captions below the figures use Lora in bold, regular and italic, typically at 9 pt. Size figure titles separately from internal labels.

| Element | Approximate match to the paper | Starting point for journal submission |
|---|---|---|
| Full width | 162.2 mm | Follow the journal’s specifications. For two columns, start around 170–180 mm. |
| Panel letters | 7.5–9 pt, bold lowercase | 9–10 pt |
| Axis titles and annotations | 6–6.5 pt | 7–8 pt |
| Tick labels, legends and sequences | 5.5–6 pt | 6.5–7.5 pt |
| Outlines and axes | 0.32–0.50 pt | 0.45–0.65 pt |
| Data lines and leader lines, respectively | 0.85–1.1 pt and 0.28–0.4 pt | 1–1.3 pt and 0.4–0.5 pt |
| Marker diameter | 2.5–3.5 pt | 3–4 pt |
| Clear space between panels | Start with 2–5 mm | Adjust after placing axis titles and direct labels. |

Use Arial, Helvetica or Liberation Sans for figure text and a monospaced face such as Liberation Mono for sequences. Check minus signs, Greek letters, subscripts and superscripts in mixed scripts. For slides, preserve the visual relationships, enlarge text for the viewing distance and spread a full-page figure across fewer panels per slide.

## Choose colors by function

The palette comes from common RGB values in flat areas of the images. Sampling compared each pixel with pixels 2 px away in both directions along each axis, allowing differences of less than 4 levels per channel. JPEG compression, color profiles and edge blending introduce slight variations. Treat these values as approximations. A few line colors were matched by eye. See [palette.json](../assets/palette.json) for the complete set of keys.

| Visual function | Suggested colors | Examples |
|---|---|---|
| Background, text and fine outlines | #FFFFFF, #151515, #231F20 | Throughout |
| Other objects and controls | #D2D3D5, #C7C8CA, #949599, #58595B | F1, S6 |
| Focal objects and lighter secondary features | #FBC740, #FDDF96, #FFF1CA | F3, F5, S9 |
| Raw data and nucleic acids | #1FA8DF, #69BEE7, #CBEFFB | F1, S1, S2 |
| Structure-derived data or a second entity | #C9A1D6, #874F9F | F1, S3 |
| Primary and secondary models, cumulative curves | #DA7757, #F4B7A2, #8C301B | F2, F4, S7 |
| Subtle shading for a specific region | #FCF3EE, #FFFBEF, #F6EEFB | Time periods in F2, target row in F3c, method column in S3b |

Color meanings depend on context. Gold denotes processed data in F1 and can identify a functional domain in F3. Keep colors consistent when readers follow the same entity across figures. Give priority to original imaging channels, sequence conventions and established scales for structural confidence. Expand the palette for comparisons across many methods, as in S3. Use outlines, shapes and direct labels to distinguish pale blue from lavender. Use dark ink for long text and for labels on pale backgrounds. Avoid small, light-colored text.

## Choose a layout and preserve spatial relationships

- **Workflows and magnified views.** Arrange the steps on a horizontal baseline and allocate width according to content. Circle or tint a region in the overview and connect it to two corners of the inset with fine diagonal lines. Brackets group shared conditions, short arrows show direction and plain lines indicate correspondence. See F1, S2a and S7j.
- **Quantitative plots.** Match units, group order and axis ranges across comparable panels where possible. Start bars at zero. For values spanning orders of magnitude, use a dot plot and label the logarithmic scale. Give zeros a separate row or explain an axis break. Stagger overlapping line labels with short angled leaders while keeping the data points fixed. Draw intervals only when their definition is known. Distinguish ranges of estimates, standard errors and 95% intervals in the caption. See F2, F4 and S7.
- **Matrices and comparison tables.** Print values in small matrices. Preserve the overall pattern in large matrices and add a separate color bar. Label nonlinear scales with the actual tick values and distinguish missing values from zeros. Use fine horizontal rules in supporting tables and limit shading to one row or column. See S3b, S7h and S10g.
- **Genomic loci and proteins.** Use a continuous backbone, flat arrows for gene orientation and rectangles for domains. Add a scale bar in bp, kb or aa when distances follow sequence coordinates. Mark unscaled schematics explicitly. Explain gaps, axis breaks and features widened for visibility. Follow species conventions for italic gene names and set protein names upright. See S5 and S9.
- **Sequences and structures.** Give each character one cell. Mark strand direction, numbering and conserved sites. Distinguish alignment gaps from unknown positions. Use actual structural models where possible, with consistent views and domain colors. Label hand-drawn topology diagrams as schematic. They cannot establish conformation or binding. See F1d, S3g and S5c.
- **Mechanisms and genome-scale metabolic models (GEMs).** Assign distinct symbols to reaction direction, membrane transport, compartments and evidence of association. State uncertainties in words. Label flux, concentration and protein abundance with their own units. Vary arrow width only when the numerical mapping is defined. Keep entity colors consistent across schematics and data plots. Distinguish predictions from experiments with line styles, shapes or direct labels. This guidance extends the approach in F3a–b.
- **Experimental images.** Preserve native resolution and the relationships among samples. Label channels, orientation, molecular mass or scale bars as appropriate. Use consistent whole-image display settings across comparison groups and document processing. Identify splice boundaries, crops, reordered lanes and the sources of reused images. Never trace or synthesize experimental results. See F3 and S4–S6.

## Captions and delivery

Limit the main claim to the samples and strength of evidence shown. Start one paragraph with the figure number and a short claim, then describe each panel using bold panel letters. Finish with symbols, error bars, replicate counts, departures from scale, reused material and data sources. Use verbs that imply a mechanism only when the evidence supports it.

Export SVG with editable text, PDF with embedded fonts and lossless PNG at the target resolution. Keep the underlying data, analysis scripts and essential metadata alongside the exports. A PDF with embedded fonts still requires separate analysis files. Supply a reference PDF for checking how an SVG renders across platforms. Inspect color and grayscale legibility, minimum type size, alignment, legend placement and resolution. Follow any specific journal requirements.
