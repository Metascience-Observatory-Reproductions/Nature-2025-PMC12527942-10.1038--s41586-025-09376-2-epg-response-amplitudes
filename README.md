# Reproducing data in "Network synchrony creates neural filters promoting quiescence in Drosophila" with a random number generator

**Summary**

- 17 of the 27 values in the `helicon` column of Figure 5h's source-data sheet (cells C5:C31) are reproduced to their printed 8 decimals by `np.random.seed(42)`, 27 standard-normal draws, rescaled to mean 3.05 and standard deviation 0.78.
- The recipe has no fitted parameter. The 27 cells are the first 27 draws, in sheet order.
- The paper presents the column as "EPG response amplitudes during optogenetic activation" (n = 27 events). It does not say the values were simulated.
- The other 10 cells follow the same draws closely but not at the printed precision (8 of them differ by 1.7e-05 to 5.6e-05, 2 by about 3e-03). They are listed under "Not explained".
- The `control` and `R5` columns and the other three sheets give no generator match.

## Paper

Raccuglia D., Suárez-Grimalt R., Krumm L., Ender A., Brodersen C. B., Jagannathan S. R., Krück M. F., Pampaloni N. P., Rauch C., Winter Y., Yvon-Durocher G., Kempter R., Geiger J. R. P., Owald D. "Network synchrony creates neural filters promoting quiescence in Drosophila." *Nature* 2025; 646(8085): 667–675.
[doi:10.1038/s41586-025-09376-2](https://doi.org/10.1038/s41586-025-09376-2) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12527942).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The workbook `41586_2025_9376_MOESM8_ESM.xlsx` has the sheets `Fig. 5b`, `Fig. 5e`, `Fig. 5h` and `Fig. 5k`; it appears to be the article's "Source Data Fig. 5". The Data availability statement says "Source data are provided with this paper." Sheet `Fig. 5h` is titled "EPG response amplitude" and has three columns: `control` (25 values), `R5` (30) and `helicon` (27). `fig5h_epg_response_amplitudes.csv` transcribes it, with the spreadsheet row number.

The Fig. 5 caption, panel h, reads: "EPG response amplitudes during optogenetic activation (n = 25 events for EPG>ArcLight, n = 30 events for R5>CsChrimson, n = 27 events for helicon>CsChrimson; events were examined over at least 5 independent flies per group; two-sided Kruskal–Wallis test, post hoc Dunn’s multiple comparisons, **P = 0.004)." The text adds that "activation of helicon cells led to strong depolarizations (Fig. 5f–h)". The Methods say "To quantify response amplitudes during optogenetic activation (Fig. 4h), we computed the difference of the average relative change in fluorescence intensity during and before optogenetic stimulation." (that sentence cites Fig. 4h; the EPG amplitudes are in Fig. 5h). The paper does use simulations, but of R5 and helicon network models (Fig. 4 and Extended Data); the Methods say "R5 and helicon network simulations were performed, analysed and visualized using Python." Nothing in the article describes Fig. 5h values as simulated.

## Finding

```python
import numpy as np
np.random.seed(42)
z = np.random.standard_normal(27)
helicon = 3.05 + 0.78 * (z - z.mean()) / z.std()     # mean 3.05, population SD 0.78
```

- **Range and distribution.** Draws from a standard normal, standardised to a sample mean of exactly 3.05 and population SD of exactly 0.78; the column runs from 1.59 to 4.55.
- **Stream position.** The 27 cells are draws 0–26 of the seed-42 stream, in row order (C5 is draw 0, C31 is draw 26). No gap and no shuffling.
- **Reproduced.** 17 cells (draws 3, 4, 6, 7, 11, 13, 14, 16, 17, 18 and 20–26) equal the generated value printed to 8 decimals.
- **Not reproduced.** 10 cells (draws 0, 1, 2, 5, 8, 9, 10, 12, 15, 19) do not; see "Not explained".
- **No derived columns.** `control` and `R5` are not related to this stream.
- The paper does not state the mean 3.05 or the SD 0.78 (neither string occurs in the article text).

Run `python replay.py` (NumPy only). It writes `compare.csv` and prints:

    17 of 17 claimed cells reproduced at the printed 8 decimals.

## Published vs generated values (`compare.csv`)

The generated column is printed to 8 decimals here; `compare.csv` has the exact output.

| Sheet row (cell C#) | Published | Generated | Published − generated | Equal at 8 decimals |
|---|---|---|---|---|
| 5 | 3.63035268 | 3.63038616 | -3.35e-05 | no |
| 6 | 3.09368596 | 3.09366067 | 2.53e-05 | no |
| 7 | 3.75795248 | 3.75799962 | -4.71e-05 | no |
| 8 | 4.49789557 | 4.49789557 | -4.63e-09 | yes |
| 9 | 3.01260893 | 3.01260893 | -2.77e-09 | yes |
| 10 | 3.01267568 | 3.01262281 | 5.29e-05 | no |
| 11 | 4.5453851 | 4.54538510 | -5.82e-10 | yes |
| 12 | 3.85921696 | 3.85921696 | -1.45e-09 | yes |
| 13 | 2.81374586 | 2.81370016 | 4.57e-05 | no |
| 14 | 3.66523811 | 3.66913811 | -3.90e-03 | no |
| 15 | 2.81887542 | 2.81881968 | 5.57e-05 | no |
| 16 | 2.81686537 | 2.81686537 | -2.29e-09 | yes |
| 17 | 3.41508546 | 3.41505314 | 3.23e-05 | no |
| 18 | 1.59330065 | 1.59330065 | -2.48e-09 | yes |
| 19 | 1.75251693 | 1.75251693 | -9.18e-10 | yes |
| 20 | 2.7321563 | 2.73524840 | -3.09e-03 | no |
| 21 | 2.35441937 | 2.35441937 | -4.96e-09 | yes |
| 22 | 3.47615322 | 3.47615322 | 1.96e-09 | yes |
| 23 | 2.44300917 | 2.44300917 | -7.66e-10 | yes |
| 24 | 2.01677565 | 2.01675892 | 1.67e-05 | no |
| 25 | 4.44939331 | 4.44939331 | -1.90e-09 | yes |
| 26 | 3.01968979 | 3.01968979 | 4.06e-09 | yes |
| 27 | 3.26761001 | 3.26761001 | -1.80e-09 | yes |
| 28 | 2.00624002 | 2.00624002 | -4.81e-09 | yes |
| 29 | 2.75038272 | 2.75038272 | 3.04e-09 | yes |
| 30 | 3.3042898 | 3.30428980 | 4.75e-09 | yes |
| 31 | 2.23763539 | 2.23763539 | -4.62e-09 | yes |

## Supporting observations (`python checks.py`)

1. **Column sizes match the legend.** 25, 30 and 27 values for `control`, `R5` and `helicon`.
2. **No free parameters.** A least-squares line through the 17 reproduced cells is 3.210530738 + 0.845265659 z. The line implied by "mean 3.05, SD 0.78" is 3.210530739 + 0.845265659 z.
3. **The published column sits on its target.** Its mean is 3.04975 and its population SD is 0.77993. The sum of the 10 differences (−0.00684) is what separates its sum from 27 × 3.05. Setting the 10 cells to the recipe's values gives a mean of 3.05.
4. **The 10 differing cells.** Differences from −3.9e-03 to +5.6e-05; 8 of them agree with the recipe to 3 decimals, the two large ones (rows 14 and 20) do not.
5. **The paper's statistics.** Recomputed from the transcribed columns: Kruskal–Wallis H = 62.29, P = 3.0e-14; Dunn adjusted P (Bonferroni, 3 pairs) 0.0058 for control vs R5, 2.1e-05 for control vs helicon, 1.1e-14 for R5 vs helicon. The legend gives one value, "**P = 0.004", without naming the pair. Substituting the recipe's values for the 10 cells leaves the Kruskal–Wallis result unchanged (H = 62.29).

## Not explained

- **Ten cells.** Sheet rows 5, 6, 7, 10, 13, 14, 15, 17, 20 and 24 differ from the recipe. In the 17 that match, the difference is under 5e-09. So these cells were not produced by the recipe at 8-decimal precision, or were changed after it. The README states no cause; the data do not show one.
- **Why mean 3.05 and SD 0.78.** The paper does not give these constants.
- **`control` and `R5`.** Their values (for example −0.5832844444444444) are not matched by any generator in the saved screen (`screen/`), which also covers the other three sheets. This is a statement that no indexed generator matched, not a statement about their origin.

## Open checks

- Compare the published Figure 5h in the PDF with the sheet values (whether the plotted helicon points are these 27).
- Look for a preprint or an earlier version of the figure, and for the raw EPG recordings.
- The authors' public simulation code (named under Code availability) was not examined.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- The generator is NumPy's legacy `RandomState` (`numpy_legacy:normal:even`, seed 42): `standard_normal` uses the polar method, and the 27 values come from stream positions 0–26.
- `z.std()` is the population standard deviation (`ddof=0`), as in `numpy`'s default.
- The 17 reproduced cells have |published − generated| below 5e-09 (the half-step of 8 decimals); the largest is 4.96e-09.
- The automatic replay kit (below) fitted an affine map to all 27 cells, including the 10 that differ, so its map is off, and it reproduces 0 of 18 claimed values at 8 decimals. The parameter-free recipe above replaces it.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41586_2025_9376_MOESM8_ESM.xlsx [Fig. 5h], column 'helicon' | `np.random.seed(42)`, then `np.random.normal(3.210539102687936, 0.8452656597154571, 27)` | — | 16–26 | 0 of 10 |
| F1B2 | 41586_2025_9376_MOESM8_ESM.xlsx [Fig. 5h], column 'helicon' | `np.random.seed(42)`, then `np.random.normal(3.2105398271521257, 0.8452355682511261, 9)` | — | 0–8 | 0 of 8 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `fig5h_epg_response_amplitudes.csv` | sheet `Fig. 5h` (control, R5, helicon) transcribed, with the spreadsheet row |
| `replay.py` | regenerates the helicon column with NumPy and writes `compare.csv` |
| `compare.csv` | sheet row, draw, published, generated, diff |
| `checks.py` | recomputed statistics and consistency checks |
| `screen/` | saved `rngdetect screen` output for the whole workbook |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | the workbook and the article XML (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This project was funded by the Deutsche Forschungsgemeinschaft (DFG; German Research Foundation) under Germany’s Excellence Strategy–EXC-2049–390688087 and the Emmy Noether Programme (282979116) to D.O., as well as TP A07, B01 and C02 of SFB1315 (327654276) to D.O., R.K. and Y.W. D.O. was further supported by FOR 2705 (365082554) and TRR265 (402170461). This project was funded by the European Research Council grant ‘SimpleMinds’ (101088502) to D.O. D.R. was supported by the DFG grant 462539941. R.S.-G. and L.K. were supported by an Einstein Center for Neurosciences Berlin PhD fellowship. S.R.J. was supported by the DFG grant 467545627, and N.P.P. was supported by the DFG grant 524555192."
