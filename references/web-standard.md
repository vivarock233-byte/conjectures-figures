# How the website figures were measured

The sample covers all 270 entries in [Genome Gazing](https://conjectures.claude.com/genome-gazing) as they appeared on 18 December 2026. The [catalog index](https://conjectures.claude.com/data/index.json) reported revision `1797526935`. The [source index](atlas.json) contains measurements, entry numbers, plain-language titles and design notes. It records the source of each figure. The original site can change.

## What counts as a figure?

| Category | Files | Counting rule |
|---|---:|---|
| Main diagrams | 270 | One for each entry. |
| Evidence figures | 766 | 762 evidence sections contain images. Entries #39, #44, #60 and #178 each have a section with two images. |
| Experimental results and validation | 6 | Entries #31 and #34 use two images each. Entries #32 and #33 each reuse one image in two sections. |
| Scientific figures | **1,042** | 1,044 image references resolve to 1,042 paths and 1,041 unique file contents. |
| Social previews | 270 | One 1200 × 630 preview per entry. |
| Site artwork | 20 | Eight chapter illustrations, nine home-page motifs, one issue cover and two site or issue previews. |
| Paper | 15 | Five main figures and ten supplements. The 130 lettered panels are parts of those figures. |
| Total | **1,347** | Counted by source and file path. Only the first three rows enter the chapter science totals. |

The 1,312 entry files totaled 66,091,265 bytes at the time of analysis. Their byte counts and SHA-256 digests matched the catalog paths. Entries #52 and #155 have no separate evidence file. Each has a main diagram and a social preview. A chart appears in both [#172](https://conjectures.claude.com/genome-gazing/172) and [#316](https://conjectures.claude.com/genome-gazing/316) under different filenames with identical bytes. Keep both contexts and count the underlying evidence once.

The scope excludes interface controls, icons, animation frames, unpublished revisions, external papers cited by the entries, and this project's own example graphics. Hashes identify identical bytes. A cropped panel reused elsewhere may have a different hash.

At the snapshot date, 266 entries were conjectures, including 18 under testing. Four other entries had experimental support for specific findings. A study can establish a limited result while leaving its proposed mechanism open.

## SVG geometry

All 1,036 research SVGs use an 800-unit viewBox width, declare Inter and include embedded type. Measurements use SVG user units. The values for the companion paper use print points.

| Measure | Main figures | Evidence figures |
|---|---|---|
| Height | 640–816, median 640 | 254–1,245, median 448 |
| Panel letters | 269 with a–c, one with a–b | 13 with a–c, 456 with a–b, 297 unlettered |
| Common layouts | 266 with b and c on the same baseline | 440 side-by-side pairs and 16 stacked pairs |
| Most common text sizes | 15, 14, 16, 17 | 15, 16, 14, 17 |
| Common stroke widths | 1, 1.5, 0.8, 0.75 | 0.8, 1, 0.75, 1.5 |
| Evidence key | All 270 use “seen” and a label starting with “proposed” | 146 have a similar key. Dashes can also mark a statistical reference. |

## Color frequency

Each file counts once per color explicitly recorded as a hexadecimal fill or stroke, independent of painted area or repeated objects. The roles below are practical starting points. Check the legend before transferring a color mapping.

| Color | Main | Evidence | Typical role |
|---|---:|---:|---|
| `#1F1E1D` | 270 | 766 | Titles and primary labels |
| `#5E5D59` | 270 | 766 | Notes and units |
| `#4D4C48` | 270 | 752 | Contours and axes |
| `#D1CFC5` | 256 | 649 | Dividers or control fills |
| `#E08057` | 270 | 749 | Focal objects and readouts |
| `#FADFCE` | 251 | 382 | Lighter regions of the same object |
| `#557795` | 258 | 273 | Comparator |
| `#CBD9E5` | 206 | 159 | Light comparator fill |
| `#F0D174` | 154 | 281 | Position or feature of interest |

## Reusing the measurements

1. Panel placement comes from the baseline coordinates of bold lowercase letters a, b and c, including inherited type properties and group translations. An unlettered drawing can contain several visual regions. The file-level lists report frequent font sizes, stroke widths and non-neutral colors. A rare value may be absent.
2. Across 266 main figures with aligned b and c labels, the median starting coordinates for a are (20, 27). The median baseline for b is 433 and the median horizontal coordinate for c is 417.5. Use the [editable template](../assets/web-layout.svg) to set margins, then fit the data and remove unused panels.
3. Printed size in points equals the SVG size multiplied by the final width in millimeters and by 72, divided by (25.4 × 800). A 15-unit label prints at 8.50 pt across 160 mm or 4.52 pt across 85 mm. Resize the text and reflow the layout for narrow columns.
4. Follow each object from diagram to plot at final size. Check axes, controls, denominators, and color-independent cues. Desktop editors can substitute a different font, so compare text wrapping in the exported file with the browser rendering.

Use `python3 scripts/atlas.py --verify` to check index coverage. For a specific entry, use `python3 scripts/atlas.py --id 4 --guide`. The [complete index](genome-gazing.md) links all eight chapter guides.
