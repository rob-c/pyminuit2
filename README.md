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
