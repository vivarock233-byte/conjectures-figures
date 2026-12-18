# A visual guide to all 15 figures and 130 panels in the paper

The following notes describe the visual choices in [Yoon et al. (2026)](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena) and retain the original panel letters. Use the [section index](chapters.md) to find the figures associated with each part of the paper.

## F1 How three data sources yield research leads

Results · Data sources, PDF page 5. A full row introduces the workflow. Each of the next three rows traces one source from input through a magnified detail to candidate findings. Corresponding stages align vertically.

[F1 · Open PDF page 5](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=5)

- **a** Research workflow. Fine brackets above the icons separate the work of agents and scientists. Counts sit below the corresponding actions.
- **b** Raw sequences. Diagonal lines lead into a magnified window of monospaced bases with selective highlighting. Three classes of patterns appear at right.
- **c** Processed data. A dense array of gene clusters opens into a detail view. Only the selected row has a pale yellow background.
- **d** Structural comparisons. Protein outlines lead to a network of structural neighbors. Repeated colors identify the shared domain in the final comparison.

## F2 Discovery rates, ratings and milestones

Results · Three months of research, PDF page 7. The figure defines the rating rubric once and reuses it. The middle two rows align the measurements. A full-width curve at the bottom places individual cases on the timeline.

[F2 · Open PDF page 7](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=7)

- **a** Recording and rating leads. A row of icons on a common baseline continues the visual conventions of the workflow in F1.
- **b** Five-point rubric. A vertical color scale sits beside the definitions. A bracket on the left marks the top ratings.
- **c** Cumulative leads. A thin, dark rust line traces the trend. Pale shading and vertical dashed lines mark the periods when each model was in use.
- **d** Rating distribution. Fine lines connect matching boundaries on equal-height stacked bars. Percentages sit inside segments where space allows.
- **e** Leads per unit of computation. A line joins weekly points, a pale band shows the interval and background shading matches panel c.
- **f** Exon detection. A small task diagram sits above a performance curve plotted against model capability. Dashed lines mark reference tools.
- **g** Genetic system identification. The horizontal axis and layout match panel f so readers can compare changes across tasks.
- **h** Tool building. A scatterplot compares speed and sensitivity. CPU time decreases to the right, with labels beside the points.
- **i** Milestones. Short leaders stagger case names above and below the full-width cumulative curve. Point color indicates experimental validation status.

## F3 Design and readouts of four experimental studies

Results · Experimental tests, PDF page 11. Four groups each address one question. Each group places the structure or design beside the experimental readout and preserves the scale, background and channels of the original images.

[F3 · Open PDF page 11](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=11)

- **a** The *ebg* locus and proposed reaction. Gold links the relevant genes and enzyme. The sugar symbol stays the same on both sides of the reaction.
- **b** Thin-layer chromatography. Images from different stains are stacked vertically. A condition table aligns with the lanes and small molecular symbols label the rows.
- **c** Three genetic systems. Each gene arrangement on the left aligns with its pairing diagram on the right. A very pale tint highlights the FRIDGE row.
- **d** Assay design. Fine lines lead from a tube to an enlarged view that omits intermediate steps.
- **e** Readouts for both strands. Stars in two colors identify the channels. Target status and ortholog order repeat across channels.
- **f** Restriction enzymes and coral homologs. A pale band connects homologous regions. A dashed box marks the missing segment.
- **g** Coral assay. The tube and inset from panel d reappear with just the elements needed to interpret the readout.
- **h** Coral gel. Species, sample IDs and conditions form a hierarchy above the lanes. Asterisks identify the additional bands.
- **i** Intein positions. Two proteins share a scale bar. A tapered band connects the gold insertions.
- **j** Reporter design. Two rows compare splicing outcomes using the same channel colors as the images in panel k.
- **k** Fluorescence gel. Species define the sample groups. Molecular masses appear along the outer edge and arrowheads mark full-length and spliced products.

## F4 Model capability, team size and rederivation

Results · Scaling autonomous discovery, PDF page 13. The top row explains the test conditions. Small multiples in the middle share axes where appropriate. At the bottom, an overview heatmap leads into selected examples. A single main divider separates the comparisons.

[F4 · Open PDF page 13](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=13)

- **a** Controlled campaigns. A horizontal sequence links input, model, team, graders and rubric. The model list establishes the color order early.
- **b** All leads. Several lines share one set of axes. Fine angled leaders separate labels at the endpoints.
- **c** Top-rated leads. The time axis matches panel b. A miniature rubric highlights the ratings included.
- **d** Raw data. A blue source symbol sits above the plot, leaving line color free to identify models.
- **e** Processed data. The gold source symbol occupies the same position as in panel d. The time range is unchanged and the vertical scale adjusts to the smaller counts.
- **f** Structural data. A purple source symbol accompanies a separate vertical scale. Check the change in magnitude before comparing curve heights.
- **g** Capability and efficiency. Each outlined point represents one model. The fitted curve remains visually distinct from the observations.
- **h** Equivalent time. Horizontal ranges carry a central point and a direct duration label. Reference lines are faint.
- **i** Rederivation task. Crossed-out species names indicate anonymization. A miniature matrix previews the next row of results.
- **j** All conjectures. Narrow heatmap rows show conjectures ordered by mean recovery. They share one color bar with unevenly spaced numerical values.
- **k** Selected cases. Larger individual cells use the scale from panel j. Small dots above the columns independently indicate evidence status.

## F5 Six biological conjectures awaiting experimental tests

Results · Selected conjectures, PDF page 18. A three-column, two-row grid gives each case the same reading order. The organism comes first, followed by the proposed mechanism and supporting evidence. The repeated structure accommodates different readouts.

[F5 · Open PDF page 18](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=18)

- **a** Soil bacteria. A gene and translation model leads into a peptide and mass spectrum. Labels pick out the peaks that distinguish candidate residues.
- **b** Marine flagellate. Short, staggered templates illustrate stepwise assembly. Horizontal bars compare expected and observed frequencies.
- **c** Ciliates. A magnified view reveals extremely short exons. Boxed bases show how they could form codons. Bars below are ordered by species.
- **d** Sharks. Gold follows a candidate receptor family through gene counts, a transmembrane diagram and transcript fractions. Question marks flag unknown ligands.
- **e** Insects and symbionts. Residues and bases align vertically, with both letters and colors indicating identity. Group proportions appear below.
- **f** Mucorales molds. Circular molecules and a detail of one ring appear above box plots and density curves comparing ring and gene length distributions.

## S1 Benchmarks for interpreting genome sequences

Supplementary material · Benchmarks, PDF page 43. This is the densest figure in the set. Each of three horizontal bands introduces a task with a small methods diagram before presenting the results. Keep model order consistent across plots.

[S1 · Open PDF page 43](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=43)

- **a** Exon prediction. Two tracks show the reference and predictions. Colored ribbons distinguish hits from misses.
- **b** One example. Connecting lines map each exon to a matrix column. A separate column on the right gives hits and totals.
- **c** Junctions recovered. Horizontal strips of points show variation among species. Each row includes the mean and interval.
- **d** Calls confirmed. Species markers and the percentage axis match panel c, with a different denominator.
- **e** Output tokens. Horizontal bars and intervals follow the model order in panels c and d.
- **f** Annotation task. A short sequence and symbols introduce the input and output, followed by a key to feature shapes.
- **g** Coding regions. The first small plot labels the model rows. The other five share those labels through alignment.
- **h** CRISPR. Short bars share a horizontal scale with the other plots and retain fine intervals at their tips.
- **i** tRNA. Model order and color progression stay consistent for comparison across plots.
- **j** rRNA. Space near the upper limit keeps the interval endpoints visible.
- **k** Other noncoding RNAs. Even very short bars with intervals retain the same zero baseline.
- **l** Riboswitches. The category title aligns with the others. A single axis title serves the entire group.
- **m** Genetic system identification. Two input paths converge at a judgment step to show what the grader compares.
- **n** Predicted regions. Rank defines each block and model defines each row. The horizontal spans align with the locus above.
- **o** Training cutoffs. Each row pairs dark and light horizontal bars for the two periods. Thin lines show uncertainty.

## S2 Research leads, ratings and sources

Supplementary material · Discovery process, PDF page 44. The source colors come from F1 and the ratings from F2. Compact legends distinguish data source, model and time period.

[S2 · Open PDF page 44](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=44)

- **a** Raw sequence screening. Counts and units appear at each step so readers can tell which quantities are comparable.
- **b** DNA read by taxonomic group. Horizontal bars use one blue. Long group names sit beside the left axis.
- **c** Novelty classes. A common gene diagram changes only where a feature determines the classification.
- **d** Share of leads by novelty. Categories line up with panel c, pairing each example with its frequency.
- **e** Yield by taxonomic group. The axis title states the denominator used for normalization.
- **f** Rating rubric. The scale from F2b appears again so the supplementary figure can stand alone.
- **g** Rating thresholds. Paired bars in light and dark orange use a logarithmic vertical axis.
- **h** Grading methods. A horizontal dot plot with intervals uses a fold change of 1 as the reference for no change.
- **i** Weekly output. A line joins discrete points. Pale time windows match F2.
- **j** Starting data. Blue, gold and purple bars represent the three sources.
- **k** Contributions from other teams. Gray bars focus attention on length. Full category names wrap across lines.

## S3 VIA-align design and performance

Supplementary material · Structural alignment, PDF page 45. An algorithm diagram precedes a comparison table combining symbols, graphics and text. Keep method colors consistent and reuse the legend where it leaves the data visible.

[S3 · Open PDF page 45](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=45)

- **a** Algorithm. Five stages show local structure encoding, screening, distance matrices, indirect alignment and ranking.
- **b** Method comparison. A pale purple column highlights VIA-align. Symbols, text and small diagrams align within each method column.
- **c** Shared domains. Each method has paired dark and light bars for two difficulty levels. Intervals sit at the bar ends.
- **d** Isolated domains and whole chains. Lines connect the two values for each method. Direct labels sit at the right endpoints.
- **e** Classification levels. Groups of colored horizontal bars retain the same method order across family, superfamily and fold.
- **f** Search ranking. Curves run across query quantiles and share a compact legend.
- **g** Evaluation design. Arrows and rectangles distinguish secondary structures. Solid and dashed connectors indicate aligned and missed elements.
- **h** Structural core. The horizontal axis runs from larger to smaller domain fractions so readers can follow the trend as domain coverage falls.
- **i** Active sites. Horizontal bars are ordered by alignment rate. Method names sit next to the axis.
- **j** Runtime. The methods are reordered by time on a logarithmic scale. Their colors match panel i.
- **k** Performance trade-off. Time decreases to the right. Method labels beside the points save repeated trips to the legend.

## S4 FRIDGE predictions and experimental controls

Supplementary material · Experimental readouts, PDF page 46. Schematics and quantitative plots share the upper row. The gel spans the full lower row. A wide, shallow layout keeps the images legible.

[S4 · Open PDF page 46](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=46)

- **a** Prediction logic. A short vertical workflow connects the sequence, predicted site and unit counted.
- **b** Observed and expected counts. A dashed equality line serves as the reference. Colored and gray points distinguish the two groups.
- **c** Site comparison. One orange bar stands out among adjacent gray bars. Thin lines show 95% intervals.
- **d** Genome composition. A single stacked horizontal bar has a legend just above its segments.
- **e** Screening outcomes. The stacked layout from panel d uses shades of orange and white to distinguish outcomes.
- **f** Control gel. A symmetrical layout aligns with the channel colors along the top. Disclose the reuse of wild-type lanes from F3e in the caption.

## S5 Evidence for coral nuclease homologs

Supplementary material · Sequences and images, PDF page 47. The figure moves from genomic position through domains and sequences to experimental lanes. Preserve positional relationships and explain any local widening in the caption.

[S5 · Open PDF page 47](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=47)

- **a** Loci across species. Species names align at their right edges. A scale bar gives genomic distances, with widened regions identified separately.
- **b** Protein architecture. Rows align at the first catalytic residue. Observed outcomes appear alongside each row on the right.
- **c** Sequence alignment. Monospaced characters form columns. Gold and blue highlight only key positions, with residue numbers above.
- **d** Dilution series. Tiered headings and rules connect samples to lanes. Dense labels rotate vertically and the DNA size ladder in kb sits on the left.
- **e** Controls. Lane orientation and scale conventions match panel d. Grouping lines distinguish conditions.

## S6 Distribution and splicing of animal inteins

Supplementary material · Protein evidence, PDF page 48. The upper row shows distribution. The full set of fluorescence images spans the middle row. A separate diagram at the bottom keeps the evolutionary inference distinct from the splicing results.

[S6 · Open PDF page 48](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=48)

- **a** Copy number. Points represent genomes. Slight vertical offsets separate overlapping points. Zero has a separate position on the scale.
- **b** Lower bounds and ranges. One-sided arrows show lower bounds and narrow yellow blocks indicate ranges. The legend explains both symbols.
- **c** Fluorescence images. Species groups, channel colors, arrowheads and a common scale carry across the row. White seams indicate reordered lanes.
- **d** Basis of comparison. Two parallel copies show a similar central region and divergent flanks. Color distinguishes the central region from the flanks.
- **e** Divergence. Grouped bars repeat the three-part color pattern from panel d. Italic taxon names appear below.

## S7 Team size, graders and agent roles

Supplementary material · Controlled comparisons, PDF page 49. Direct endpoint labels help readers follow multiple curves. Secondary models use grays and focal models use shades of orange. A single horizontal strip at the bottom defines the agent roles.

[S7 · Open PDF page 49](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=49)

- **a** All leads. Team size runs along the horizontal axis. Points carry standard errors and short leaders keep labels apart.
- **b** Top-rated leads. Horizontal ticks and ordering match panel a. The vertical axis has its own range.
- **c** Longer runs. Endpoints and a reference line show where trajectories reach the benchmark. Curves stop at the last observation.
- **d** Computational effort. Output tokens form the horizontal axis. A dashed rectangle near the origin marks the region enlarged in panel e.
- **e** Detail near the origin. The lines retain their colors from panel d. Tick labels give the actual values in the expanded view.
- **f** Overlap in discoveries. Equal-height stacked bars distinguish leads found again from those missed by another team.
- **g** Regrading design. Icons summarize anonymization and repeated grading. Counts sit beneath the corresponding icons.
- **h** Grader agreement. Each cell of the small matrix displays its value. A separate color bar identifies the restricted range shown.
- **i** Ratios by grader. A vertical dashed line marks the original grading result. Point estimates carry 95% intervals, distinct from the standard errors in panels a and b.
- **j** Agent roles. Horizontal brackets group matching role icons. Short role names and descriptions occupy separate lines.

## S8 Rederivation and specificity controls

Supplementary material · Evidence levels, PDF page 50. The figure orders the available evidence by level. Four middle panels share a percentage range. The bottom row shows performance as evidence increases and adds a specificity control.

[S8 · Open PDF page 50](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=50)

- **a** Information levels. Icons progress from a blank page to increasingly rich inputs. The bracket spans only the input stages.
- **b** Data supplied or withheld. Bars and dots share a scale. Outlines keep control points visible near zero.
- **c** Recovery rates. Red, pale orange, pale blue and white divide stacked bars into levels ranging from recovery on every attempt to no recovery.
- **d** Scope of the claim. Circles and diamonds distinguish the original and narrower claims so a change in definition is visible.
- **e** Lead types. Circles and squares distinguish the two groups. Model rows align with panel b.
- **f** Evidence and performance. Lines connect discrete evidence levels. Each model name sits beside its curve.
- **g** Specificity control. Two branches converge on a single judgment. Color distinguishes the input conditions.
- **h** Novelty judgments. Solid and white bars appear in pairs. Outlines keep the white bars visible.

## S9 A candidate amino acid, guide RNAs and very short exons

Supplementary material · Conjectures one to three, PDF page 51. Each of three horizontal bands starts with a small gray drawing of an organism. The figure reuses entity colors from F5a–c and adds controls, sequence details and reference lines.

[S9 · Open PDF page 51](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=51)

- **a** Gene detection. Gray and gold horizontal bars form pairs. Long category labels wrap onto multiple lines. The organism drawing anchors the top.
- **b** Codon usage. Shape identifies residue sets and color identifies populations. Thin lines connect only related positions.
- **c** Mass matches. A vertical dashed line marks the expectation under no codon effect. Even the short horizontal bar remains visible.
- **d** Fragment abundance. White and gray encode two expectations. Gold marks the observations, with dots locating values near zero.
- **e** Template coverage. Short segments tile a common coordinate axis. Shades of blue distinguish pairing classes. A scale bar preserves the length reference.
- **f** One read. Strand direction is explicit. Monospaced bases align in columns and colored backgrounds stop at the boundaries of the corresponding segments.
- **g** Successive magnifications. The locus, local sequence, mature RNA and protein each occupy a row. The caption identifies the widened short exons.
- **h** Three reading frames. Small boxes on the left show each starting offset. Bars on the right give observed-to-expected ratios against a dashed reference line.

## S10 Shark receptors, symbiont repeat proteins and small DNA rings

Supplementary material · Conjectures four to six, PDF page 52. Three horizontal bands cover receptors, recognition by repeat proteins and circular DNA. The plots distinguish gene counts, expression, prediction accuracy and composition.

[S10 · Open PDF page 52](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena#page=52)

- **a** Receptor counts. Each species occupies a row. A fine line links receptor families within a species across a horizontal scale spanning orders of magnitude.
- **b** Expression. Individual sample points remain visible through slight horizontal offsets in dense areas. Zeros sit separately on the baseline.
- **c** Protein modules. Domains share a scale bar. Each repeat occupies one box and the legend runs vertically.
- **d** Inference workflow. Small diagrams lead from screening and alignment through inference to prediction on held-out data. Question marks appear only at unknown positions.
- **e** Sequence hits. Short bars in two colors compare group proportions from a common baseline.
- **f** Pairs of related species. Colors and plot height match panel e. The vertical axis names the new unit of analysis.
- **g** Residues and bases. The small matrix displays integer percentages. A gold color scale highlights concentrations in particular cells.
- **h** Held-out performance. Small horizontal rectangles show the range across data splits. Identify this range explicitly to distinguish it from uncertainty in a mean.
- **i** Gene retention. Three gold bars correspond to the required gene sets. Full labels wrap across lines.
- **j** Individual ring composition. Percentage bars align by host genus. Gold, purple and gray distinguish three gene-count categories.
