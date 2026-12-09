# pyminuit2

CERN ROOT's Minuit2 minimisation engine in pure Python — MIGRAD, SIMPLEX, HESSE, MINOS, SCAN,
and CONTOURS — with no compiled C++ extension and no dependency on ROOT.

Numbers are verified against both ROOT 6.40's Minuit2 and a standalone upstream Minuit2 oracle
(`src/pyminuit2/oracle/minuit2-standalone.json`).

## Install

```bash
pip install git+https://github.com/rob-c/pyminuit2@v1.0.0
```

## Example

```python
import pyminuit2

params = pyminuit2.MnUserParameters()
params.Add("a", 0.0, 0.1)
params.Add("b", 0.0, 0.1)
minimum = pyminuit2.MnMigrad(
    lambda v: (v[0] - 2.0) ** 2 + (v[1] + 1.0) ** 2, params
)()
print(minimum.UserState().Value("a"), minimum.UserState().Value("b"))
```

## Licence

GPL-3.0-or-later. See [LICENSE](LICENSE).

## Cost functions (`pyminuit2.cost`)

`pyminuit2.cost` provides pure-NumPy objective functions ready to pass straight to `MnMigrad`:

- `chi2`, `effective_chi2`, `poisson`, `Predictor`, `eval_log` — binned Neyman/Pearson/effective-variance chi-square and Baker–Cousins Poisson likelihoods
- `unbinned_nll` — unbinned and extended maximum-likelihood costs
- `design`, `solve`, `trimmed` — exact weighted linear least squares and robust Least Trimmed Squares (LTS)
- `FractionCost` — Barlow–Beeston Monte Carlo template profile likelihood
- `FitData`, `DataOptions`, `FitOptions`, `parse`, and standard initial-value estimators (`init_gaus`, `init_2d_gaus`, `init_expo`, `initial`)
