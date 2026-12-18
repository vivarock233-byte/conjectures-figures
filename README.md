# Conjectures Figures

An independent Agent Skill for drawing editable scientific figures. Start with a biological question and your own data, then use the [270-entry design guide](references/genome-gazing.md) to choose a layout, show uncertainty and connect a mechanism to the evidence behind it.

![Editable example showing observed and proposed relationships above a comparison of detection rates and individual measurements. All values are simulated.](assets/web-layout.svg)

[Editable SVG](assets/web-layout.svg) · [Skill instructions](SKILL.md) · [All 270 walkthroughs](references/genome-gazing.md) · [Paper figures](references/chapters.md)

## Install in Codex

Download the [v1.1.0 ZIP](https://github.com/vivarock233-byte/conjectures-figures/archive/refs/tags/v1.1.0.zip), extract it, rename the extracted folder to `conjectures-figures`, and place it in `~/.agents/skills/`. The resulting path should be `~/.agents/skills/conjectures-figures/SKILL.md`.

To install with Git instead, run the following command.

```bash
git clone https://github.com/vivarock233-byte/conjectures-figures.git ~/.agents/skills/conjectures-figures
```

For one project, use that repository's `.agents/skills/` directory. Keep the entire skill folder together. If you already have a local edition that bundles original figures, keep it separate and avoid loading two skills of the same name. See the [Codex skill documentation](https://developers.openai.com/codex/skills/).

### Try it

Attach a table or sketch, then tell the agent what readers should be able to compare.

> Use $conjectures-figures to draw an editable SVG at 160 mm width. Compare the two states in my sketch, and use a dashed line for the proposed connection. Show detection rates with denominators below the sketch, alongside the individual measurements. Leave missing values unfilled and include a short caption.

## Browse the complete visual guide

Every entry has an individual walkthrough of the main diagram, a transferable drawing technique and a table covering its main, evidence, experimental and preview files. Each chapter links back to the original research entries. Use the [entry index](references/genome-gazing.md) to look up a particular number.

| Chapter | Walkthroughs | Scientific figures |
|---|---:|---:|
| [1. New nucleotides and genetic codes](references/entries/01.md) | 44 | 160 |
| [2. Nature's gene editors](references/entries/02.md) | 60 | 252 |
| [3. Novelties and oddities in splicing](references/entries/03.md) | 43 | 157 |
| [4. Extensions of the central dogma](references/entries/04.md) | 3 | 17 |
| [5. Genome rearrangement and chromosome biology](references/entries/05.md) | 33 | 125 |
| [6. Mobile DNA and gene transfer](references/entries/06.md) | 33 | 132 |
| [7. Origins of cellular complexity](references/entries/07.md) | 33 | 124 |
| [8. Animal and human biology](references/entries/08.md) | 21 | 75 |
| **Total** | **270** | **1,042** |

The scientific file count covers 270 main diagrams, 766 evidence figures and six experimental files. The searchable index also records 270 social previews, 20 site illustrations and 15 paper figures, for a total of 1,347 source records. [Counting rules and measurements](references/web-standard.md) explain repeated files, panel positions, type sizes and palette frequencies.

### Choose a drawing technique

- For a mechanism and its measurements, compare the [main diagram strategies](references/theme-style.md).
- For detection limits, intervals, ranks, alignments or structural comparisons, consult the [evidence figure guide](references/evidence-style.md).
- For a journal plate, open the [paper section map](references/chapters.md), the [130-panel guide](references/panels.md) and the [print specifications](references/standard.md).

## Search offline

Run these commands from the skill directory. The lookup script uses the Python standard library. Python 3.10 or later is recommended. Opening the original research pages requires internet access.

```bash
python3 scripts/atlas.py --id 4 --guide
python3 scripts/atlas.py --chapter 2 --role evidence --layout side-by-side --limit 5
python3 scripts/atlas.py --keyword methylation --role main
python3 scripts/atlas.py --role paper
python3 scripts/atlas.py --verify
```

By default, searches include main diagrams, evidence figures and experimental results. Add `--role all` to include every category. Use `--limit 0` to return every match. The [machine-readable index](references/atlas.json) stores measured features, short titles, design notes and source links.

## Draw a paper-style example

You can edit the [SVG template](assets/web-layout.svg) directly. To generate a six-panel example from aggregate data, install Matplotlib and NumPy in a virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 scripts/demo.py --out out
```

The script creates an English SVG, PDF and PNG. Choose a new output directory for each run. Read the [caption and data notes](references/example.md) before adapting the [drawing code](scripts/demo.py).

## License and sources

The original code, writing and template are available under the [MIT License](LICENSE). This project is independent of Anthropic. Third-party research images, papers and fonts are excluded from this repository. See [source credits and scope](NOTICE.md).
