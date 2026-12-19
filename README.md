# Kālachakra Daśā

[Open the web app](https://jayakumarpommala.github.io/Astro-kalachakra/) · [All 108 pāda sequences](docs/padas.csv) · [Credits](web/credits.txt)

Open **Birth details** to replace the sample chart. Choose a date to see the active major period, subperiod and Sudarshana year. Use **Research** to examine the calculations and Sanskrit references. The browser downloads the calculation runtime on first use. Birth details are processed on the device.

[How the app orders periods and interprets finer dates](docs/continuation.md)

## Calculations

The independent Python package takes the Moon’s **sidereal** longitude in degrees. Apply your chosen ayanāṃśa before calling it. The 27 equal nakṣatras start at 0° Aries. Each contains four 200′ pādas. The CSV numbers nakṣatras from 1 (Aśvinī) while the Python row index runs from 0 through 107.

Mahādaśā uses directional family continuation by default. Antardaśā rotates within the current row. The other continuation options support comparisons. Interpretations describe traditional readings. Finer timing and disputed rules should be treated as interpretive choices, and dates near boundaries depend on the supplied inputs.

## Run locally

Use Python 3.11+ from the repository root. The CLI takes exact fractions or decimals.

```sh
PYTHONPATH=src python -m kalachakra --moon 110/3 --elapsed 86
python tools/build.py
python -m http.server 8080 --directory build
```

Visit [localhost:8080](http://localhost:8080/). The build downloads a checksum-verified Pyodide 0.27.7 archive. For offline builds pass its local path to `python tools/build.py`. The script replaces the generated `build/` directory.

## Test

```sh
PYTHONPATH=src:src/chart python -m unittest discover -s tests
node tests/interpretations.cjs
```

## Source and publication

| Path | Purpose |
| --- | --- |
| [src/kalachakra](src/kalachakra) | Standalone calculations, continuation rules, diagnostics and CLI |
| [src/chart](src/chart) | Supporting birth chart and SC-I01 calculations |
| [web](web) | Personal and research views, worker, Python bridge and city data |
| [tools/build.py](tools/build.py) | Static site builder |
| [tests](tests) | Python regression and JavaScript interpretation checks |

Version 0.53. Keep source on `main`. Publish the contents of `build/`, including `.nojekyll`, at the root of `gh-pages`. GitHub Pages should serve that branch from `/`.
