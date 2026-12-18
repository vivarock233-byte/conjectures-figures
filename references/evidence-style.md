# Choosing an evidence figure for Genome Gazing

Start with the judgment the reader needs to make. Each of the 16 examples links to a different entry. The number after “Evidence figure” counts charts in the evidence sections, skipping sections without a chart. All values describe the source figures. Substitute your own data when adapting a layout.

| What does the reader need to judge? | Examples |
|---|---|
| Can two candidates be distinguished? Does a difference recur across samples? | 01 Mass and detection, 02 Narrow ranges, 03 Ranks on a log scale, 04 Mirrored percentages |
| How large is the difference? Which values are easy to miss? | 05 Zero and rare events, 06 Observed and expected counts, 07 Ranges across sites, 08 Fold changes and intervals |
| Which positions or molecules support a relationship? | 09 Read coverage, 10 Many-to-one connections, 11 Upstream distances, 12 Site-by-site matches |
| What information supports the inference? How far does it extend? | 13 Masked positions, 14 Binned trends, 15 Structure and sequence, 16 Negative results |

**Reading the source layouts.** These SVGs have a `viewBox` width of 800 user units. Common type sizes are 21 units for bold lowercase panel letters, 19 for short titles and 14–17 for labels. At an output width of 160 mm, 15 units corresponds to about 8.5 pt. Typical colors are `#1F1E1D` for text, `#5E5D59` for secondary notes, orange `#E08057` for the main series, blue `#557795` for a second series and warm gray `#D1CFC5` for controls. Check the local key for dashed lines. They mark expected values in example 06 and features that went undetected in the lower panel of example 15.

## 1. Compare two explanations directly

### 01 Separate mass measurements from detection records

[#004 · Evidence figure 1](https://conjectures.claude.com/genome-gazing/4) A residue symbol and a boxed codon sit below each of the blue and orange bars on the left. The bars carry counts of 18 and 37 measurements, with a fine bracket marking +36 Da. On the right, the upper rows pair counts of matched spectra by soil sample. The bottom two rows say only “detected.”

**Design.** Where sources differ in precision, put measured values on a shared axis and give presence or absence a separate column. Align the tips of the difference bracket with the two readings.

**Pitfall.** Measurements, matched spectra and positive samples are different units of observation. A bar of length 1 for a detection alone would invent a quantitative result.

### 02 Check candidate masses against a narrow range

[#020 · Evidence figure 1](https://conjectures.claude.com/genome-gazing/20) Peptide counts appear on the left. On the right, a short orange band projects the range from 11 spectra, 128.055–128.062 Da, onto a mass axis. Glutamine at 128.059 Da falls inside the band. Lysine at 128.095 Da falls outside.

**Design.** Give closely spaced candidates a magnified number line with units, endpoints and all reported significant digits. Center the marks on their true coordinates and shift the labels sideways if needed.

**Pitfall.** Distinguish the observed range from instrument tolerance and a confidence interval. A narrow axis works for points and ranges. Bars with a truncated baseline would exaggerate the mass difference.

### 03 Plot ranks that span orders of magnitude

[#023 · Evidence figure 2](https://conjectures.claude.com/genome-gazing/23) Two diagrams on the left differ only in site position. On the right, dots show geometric mean ranks for known and shuffled sites on one log axis. Ticks run from 1 through 10, 100 and 1,000 to about 3,100. Labels at the ends show which direction is better.

**Design.** For a search or ranking task, align each condition diagram with its dot. Name the summary statistic in the axis title and state how many groups and candidates contributed.

**Pitfall.** Equal distances represent equal ratios. Rank 1 is best, and zero has no position on a log scale. When candidate pools vary greatly in size, also show relative ranks or plot the groups separately.

### 04 Mirror the percentages of two match types

[#048 · Evidence figure 1](https://conjectures.claude.com/genome-gazing/48) Two alignment sketches highlight Trp and Arg. Below them, blue bars extend left and orange bars right from a common zero line. Both sides run from 0 to 100%. One row explicitly excludes the 37% of sites matching neither residue.

**Design.** For two mutually exclusive categories, label the category and unit on each side. Put both counts below the row name and specify whether percentages use all sites or only classified sites.

**Pitfall.** Leftward percentages are positive. If the unclassified fraction affects interpretation, add a third category or report the fraction classified alongside the chart.

## 2. Make small values, reference levels and uncertainty legible

### 05 Label zero and near-zero values at the baseline

[#069 · Evidence figure 3](https://conjectures.claude.com/genome-gazing/69) Two species share a 0–100% vertical axis. The nearly invisible controls carry the labels 0/618 and 2/7,199 at the baseline. Labels under the orange bars show that those groups contain just 16 and 2 sites.

**Design.** When high percentages sit beside rare events, keep bar heights proportional and print the rare-event counts and denominators just above the baseline. Put the denominator on a separate line under a long group name.

**Pitfall.** A minimum bar height inflates rare events. Even a value of 100% needs a denominator, especially in a small sample. Distinguish zero observed events, no valid denominator and no measurement.

### 06 Pair each observation with its own expectation

[#264 · Evidence figure 3](https://conjectures.claude.com/genome-gazing/264) Each pair starts with a hollow dashed bar for the expected count and ends with a solid bar for the observed count. Thin arrows mark deficits in the first two pairs. The nearly equal third pair reads “no deficit.” Diagrams beneath the axis identify the features in each group.

**Design.** When baselines vary by group, keep the order fixed and use a common count axis. Explain in the caption how the expectations were calculated so readers can compare the adjacent bars within each group.

**Pitfall.** Arrows show the size of a gap. They provide no uncertainty estimate or statistical test. Comparing rates across groups with different opportunities for events requires more than raw counts.

### 07 Distinguish ranges across sites from pooled proportions

[#142 · Evidence figure 3](https://conjectures.claude.com/genome-gazing/142) At left, orange lines with dots at both ends span the proportions observed across sites. One gray dot represents a pooled result of 1 in 3,000 reads. At right, a count axis shows the breakdown for 8 predicted sites.

**Design.** Begin each row with the subject and its status, then plot the point or range on a shared percentage scale. Define the endpoints in the key. Use a separate count chart to compare numbers of sites.

**Pitfall.** A minimum-to-maximum range across sites says little about the precision of an estimated mean. Pooling reads weights sites by coverage, so the result can differ from an equally weighted mean of site proportions.

### 08 Mark the reference ratio and define the interval

[#164 · Evidence figure 2](https://conjectures.claude.com/genome-gazing/164) The horizontal axis on the right starts at 0. A dashed line at 1 marks the chance expectation across rows. The main orange bar carries a capped 95% interval, while a pale gray block shows a range in another row. The two sequence diagrams at left highlight only the two central positions.

**Design.** For bars showing observed divided by expected, retain both a zero baseline and a reference line at 1. Change the interval line’s color where it crosses a contrasting background if needed to keep both ends visible.

**Pitfall.** Preserve the source’s term “95% interval” until the calculation establishes whether it is a confidence interval, a credible interval or another kind of interval.

## 3. Connect sequence positions to read evidence

### 09 Distinguish a spanning molecule from a chain of reads

[#075 · Evidence figure 2](https://conjectures.claude.com/genome-gazing/75) At left, individual blue lines cross one or the other reference boundary. At right, orange lines overlap end to end. The annotation identifies 33 molecules from 4 clones and states that no single molecule spans the whole region. The bar charts below share a scale for RNA molecule counts.

**Design.** Mark the boundaries first and draw each line to its actual extent. If only totals are available, label the coverage diagram as schematic and print the molecule counts beside it. Give a different data source its own axis.

**Pitfall.** Joining overlapping fragments into one line implies a single spanning molecule. The source gives similar widths to 1.6 Mb and 7.0 kb segments. Provide scale bars or specify that each panel uses its own scale.

### 10 Separate many-to-one connections from abundance

[#085 · Evidence figure 1](https://conjectures.claude.com/genome-gazing/85) Equal-width lines connect several orange host exons to one yellow viral splice acceptor. The blue segment stays fixed. An ellipsis signals omitted examples, and labels distinguish about 500 different exon ends from 811 read pairs. The right panel reports abundance as a percentage.

**Design.** Fix the common site and stagger the origins of the lines. State the number of distinct sources, then show proportions separately and specify which reads enter the denominator.

**Pitfall.** The drawn lines count examples only. Varying line width without counts for each source would imply measured flow.

### 11 Give the molecule and the distance axis a common zero

[#099 · Evidence figure 2](https://conjectures.claude.com/genome-gazing/99) The reference base sits at 0 on the right, with upstream distance increasing to the left. A pale orange band crosses the peptide, mRNA and axis about 155–171 codons upstream. Each bead denotes 5 residues. At right, lines connect only the lowest and highest score groups.

**Design.** Fix direction, origin and units per symbol before projecting the window boundaries onto each track. Add a small plot for grouped comparisons if needed.

**Pitfall.** Curvature in a schematic peptide gives no spatial distance. A line between two extreme groups leaves the trend in the intervening groups unknown.

### 12 Pair a site matrix with a full-length map

[#305 · Evidence figure 1](https://conjectures.claude.com/genome-gazing/305) A matrix of 4 rows and 10 columns aligns blue and orange dots at diagnostic sites. Fine vertical lines connect matches. Brackets at right show 10/10 and 8/10. A separate directional map below spans 2,147 nt, labels the fraction at the 5′ end and includes a 500 nt scale bar.

**Design.** Space the diagnostic sites evenly to show which ones match. Draw the lower map to scale to show where differences cluster. Define the sites counted and the denominator for each view.

**Pitfall.** Equal column spacing conveys order alone. The 10 diagnostic sites above and the 15 differences along the full sequence below belong to distinct sets and require separate totals.

## 4. Show how a model was evaluated and where the evidence ends

### 13 Separate visible, hidden and scored positions

[#056 · Evidence figure 2](https://conjectures.claude.com/genome-gazing/56) Cells at the top form codons in groups of three. Dark gray question marks mask all three bases, while dashed prediction arrows point only to the first two. A solid orange bar below gives accuracy on held-out data. The gray dashed bar gives the expectation from base frequencies.

**Design.** Bracket the sequence available to the search and outline the scored positions separately. Beside the result, report both the scoring unit and the level of independent grouping. Here the evaluation covers 488 bases across 20 families.

**Pitfall.** Masking a whole segment can still leave only a subset for scoring. Treating bases as independent families or replacing empirical frequencies with a uniform baseline changes the interpretation of accuracy.

### 14 Show where a binned statistic crosses its neutral value

[#090 · Evidence figure 1](https://conjectures.claude.com/genome-gazing/90) The diagram above marks the distance between adjacent GG motifs. Below, orange bars extend downward or upward from 0, with avoidance and preference labeled beside the axis. A fine divider on the right sets off the control range and maximum for long gaps alone.

**Design.** For log odds across distance bins, give the full bounds and units of each bin. Equal-width bars can treat bins as categories. When controls cover only some distances, identify that range in the control heading.

**Pitfall.** The 30–35 and 100–130 bins have different widths. Bar area cannot stand for event frequency. The neutral value is 0 for log odds and 1 for an odds ratio.

### 15 Separate structural overlap from sequence features

[#282 · Evidence figure 1](https://conjectures.claude.com/genome-gazing/282) The top row shows an orange predicted structure, a gray experimentally determined structure and their superposition. Labels give database identifiers and a TM-score of 0.50. Domains line up by column below. Solid boxes with checks mark detected features, dashed boxes with crosses mark undetected features and text identifies unreported results.

**Design.** Use the same superposition transform, viewing angle and magnification for the model and reference. Supply a denominator for each sequence feature below and retain separate columns when the sets examined differ.

**Pitfall.** Report structural similarity, feature detection and functional activity separately. Keep unreported values distinct from zero and identify which structure was predicted.

### 16 Compare negative results one row at a time

[#318 · Evidence figure 3](https://conjectures.claude.com/genome-gazing/318) Five rows show the pattern sought, the sample result and any available control. The first four use orange sites on short tracks. A small bar chart in the last row shows events in both samples and controls with no clear excess in the samples.

**Design.** When tests use different readouts or sampling units, keep the column headings fixed and state the measurement and interpretation in each row. Preserve numerical values where available and label missing control information “unreported.”

**Pitfall.** Distinguish “undetected,” “detected without clear enrichment” and “unevaluated.” A column of identical crosses would obscure differences in data volume, detection power and outcome.
