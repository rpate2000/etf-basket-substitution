# ETF Basket Substitution

**Decision:** When an intended in-kind creation component is unavailable, which synthetic candidates meet the desk's lot availability, cost, tracking proxy and sector constraints? Leave the basket unresolved when no candidate qualifies. Across the full synthetic eligible set, tightening only the tracking cap from 42 to 10 bps reduced candidates from 134,677 to 34,597.

[Executed Jupyter notebook](./Basket%20Substitution.ipynb) · [Interactive public demo](https://rpate2000.github.io/etf-basket-substitution/) · [Audit output](./audit.json)

![Eligible candidates drop from 134,677 to 34,597 when the tracking proxy limit is tightened to 10 bps](./preview.svg)

## Data and method

One observation per trading session × creation basket × candidate equity: 120 × 100 × 500 = **6,000,000**. The dimensions join via indexed session, basket and equity keys. Seed 170219 drives a reproducible arithmetic generator with changing book availability, synthetic halts, fee and drift proxies. Five sectors are tied to equity identity; desired basket sector rotates every 20 sessions. All observations are generated in 120 bounded batches. No genuine security, market, employer or client information is present.

The primary analysis audits the full population and runs a fixed-scope policy sensitivity. Baseline excludes halts, requires same-sector exposure, at least 8 lots, fee proxy ≤18 bps and tracking proxy ≤42 bps. Relative eligibility is not an economic return. Session-by-session baseline range was 1,027–1,179 screened candidates; this range is descriptive, not statistical inference. Tightening the tracking proxy only returns 34,597 (10 bps), 81,342 (25 bps), 134,677 (42 bps) and 253,996 (80 bps).

The browser loads 1,800 actual generator observations: 12 sessions × five baskets × 30 candidates. It selects the best eligible candidate per basket by cost or tracking proxy with deterministic equity-index tie-breaking. Same-sector gating limits composition deviation but does not certify a particular fund's concentration, fairness or custody requirements. Lots represent fictional availability; lot count is not dollar-value matching and fee or drift proxies are not additive portfolio risk. These observations are a reproducible development exercise, not market execution, investment advice or actual workplace results.

## Run and verify

```sh
python -m pip install numpy
python basket.py
python -m unittest -v
python execute_notebook.py
python -m http.server 8000
```

Open localhost on port 8000. `python execute_notebook.py` executes analytical cells directly under Python and writes captured stdout into the standard Jupyter notebook; the notebook can also be run with a normal Python kernel. Optional browser tests: install Python Playwright, set `CHROMIUM_BIN` to a compatible Chromium executable if needed, then run `python test_demo.py`. Verified scalar/NumPy parity, key grain, full-run totals, 320/390/1440 layouts, filtering, combined inputs, keyboard reset and CSV/chart parity.

| Skill | Evidence |
| --- | --- |
| Capital-markets operations | Creation basket replacement rules in notebook and demo |
| Python analytics and reproducibility | `basket.py` generation, `audit.json` and notebook tracking-cap sensitivities |
| Analytical change controls and UAT | `test_basket.py`, `test_demo.py`, and live What changed? panel |
| Data visualization | Sector-to-sector replacement paths and verified evidence/CSV |
