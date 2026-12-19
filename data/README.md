# Data

No data files are included, because the source data come from Yahoo Finance and are not redistributed here.

To recreate them, run Step 3 of `notebooks/var_backtest_nifty50.ipynb`. It downloads the Nifty 50 index (ticker `^NSEI`) with the `yfinance` package, computes daily log returns, and saves:

- `train_returns.csv`: 5 Jan 2010 to 31 Dec 2021 (2,940 days)
- `test_returns_LOCKED.csv`: 3 Jan 2022 onward, the locked test set

The notebook prints the SHA-256 fingerprint of the test file. The fingerprint of the file used in the paper is
`08df78ec4caf0e72c07ca166340f7769ab53bd844ead9b6b0d7ac01c8e3b39eb` (1,223 days, ending 16 Dec 2026). A fresh download may differ slightly, because Yahoo revises history.
