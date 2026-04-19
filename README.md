# Python Flowchart Demo

![Python](https://img.shields.io/badge/python-3.12-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![CI](https://github.com/judstin/python_flowchart_demo/actions/workflows/ci.yml/badge.svg)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/judstin/python_flowchart_demo)

A minimal personal demo project showing how to use [pyFlowchart](https://github.com/cdfmlr/pyflowchart) to automatically generate flowcharts from Python source code. Mostly a reminder on how pyFlowchart works that I can come back to when needed.

## What is pyFlowchart?

pyFlowchart parses Python functions and scripts and outputs [Flowchart.js](https://flowchart.js.org/) DSL — a plain-text notation you can paste into a renderer to get a visual flowchart diagram, with no manual drawing required.

## Project Structure

```
.
├── .devcontainer/
│   └── devcontainer.json   # Dev container config (Python 3.12)
├── main.py                 # Example script with branching/loop logic
├── requirements.txt        # pyflowchart dependency
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip
- VS Code + [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) *(for the dev container option)*

### Option 1 — Dev Container (recommended)

Open the repo in VS Code and choose **Reopen in Container**. All dependencies are installed automatically via `postCreateCommand`.

### Option 2 — Local install

```bash
pip install -r requirements.txt
```

## Generating a Flowchart

### Entire script

```bash
pyflowchart main.py
```

### Specific function only

```bash
pyflowchart main.py -f plan_day
```

### Generate a self-contained HTML file

Pass an `.html` output path and pyFlowchart will produce a standalone HTML page with the rendered flowchart — no external renderer needed:

```bash
python -m pyflowchart main.py -o main.html
```

For a specific function:

```bash
python -m pyflowchart main.py -f plan_day -o plan_day.html
```

Open the resulting file in any browser to view the diagram.

### Write DSL output to a text file

```bash
pyflowchart main.py -f plan_day -o flowchart.txt
```

The output is Flowchart.js DSL. Example output for `plan_day`:

```
st3=>start: start plan_day
io5=>inputoutput: input: temperature_f, is_raining, tasks
op8=>operation: completed_tasks = []
op10=>operation: score = 0
cond13=>condition: if is_raining
op17=>operation: outfit = 'rain jacket'
cond35=>condition: for task in tasks
...

st3->io5
io5->op8
op8->op10
op10->cond13
cond13(yes)->op17
cond13(no)->cond22
...
```

## Rendering the Flowchart

Paste the generated DSL into any of these renderers:

| Renderer | URL |
|---|---|
| Flowchart.js online editor | https://flowchart.js.org |
| StackEdit (Markdown editor) | https://stackedit.io |
| Mermaid Live (convert manually) | https://mermaid.live |

## The Example Script

`main.py` defines `plan_day(temperature_f, is_raining, tasks)` — a function with nested conditionals and a loop, chosen specifically to produce a non-trivial flowchart:

- **Outfit selection** — if/elif/else branch based on weather
- **Task loop** — iterates over a task list, branching on task type
- **Scoring** — accumulates a score and produces a day summary

Run it directly to see sample output:

```bash
python main.py
```

## Contributing

Issues and pull requests are welcome. This repo is intended as a learning reference, so suggestions that improve clarity or add useful examples are especially appreciated.

## License

MIT — see [LICENSE](LICENSE) for details.

## CLI Reference

```
usage: pyflowchart [-h] [-f FIELD] [-i] [-o OUTPUT] code

positional arguments:
  code          Python source file to parse

options:
  -f FIELD      Function or method name to flowchart (omit for whole file)
  -i            Use inner/nested flow nodes
  -o OUTPUT     Write output to this file instead of stdout
```
