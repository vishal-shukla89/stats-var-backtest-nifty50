# Nifty 50 Value-at-Risk backtest

A Normal model's 99% one-day VaR line for the Nifty 50, fitted on 2010-2021 and tested once on a locked 2022-2026 test set: crossed on 10 of 1,223 days (0.82%), consistent with the promised 1%.

Final project for the Probability for AI course (December 2026).

- Writeup (2 pages): [paper/var-backtest-writeup.pdf](paper/var-backtest-writeup.pdf)
- Interactive slides: https://sites.google.com/view/nifty-50-99-var-interactive-sl/full-page-embed
- Notebook: [notebooks/var_backtest_nifty50.ipynb](notebooks/var_backtest_nifty50.ipynb)
- Full paper (longer version): [paper/var-backtest-full-paper.pdf](paper/var-backtest-full-paper.pdf)

## Question

If a 99% VaR line is drawn from past Nifty 50 returns assuming a Normal distribution, is it crossed on about 1% of days it has never seen?

## Guess written before looking at the data

66% sure the line would be crossed on more than 1% of test days. The guess was wrong (0.82% observed).

## Data

- Nifty 50 daily closing levels (ticker `^NSEI`) from Yahoo Finance, downloaded with the `yfinance` package on 16 December 2026. See [SOURCES.md](SOURCES.md).
- Daily log returns, split by time: training 5 Jan 2010 to 31 Dec 2021 (2,940 days); locked test 3 Jan 2022 to 16 Dec 2026 (1,223 days).
- The test file was saved before any modelling. SHA-256 fingerprint: `08df78ec4caf0e72c07ca166340f7769ab53bd844ead9b6b0d7ac01c8e3b39eb`.
- An accidental re-run of the download, before any test return was examined, replaced the first test file (1,222 days). The training set was identical and the new file was kept.
- Raw price and return files are not included in this repository (see [data/README.md](data/README.md)).

## Method

- Model: daily log return ~ Normal(mu, sigma^2), independent across days.
- Score: sum of log10 likelihoods of the training returns. Maximum likelihood estimates (training data only): mu = 0.0408% per day, sigma = 1.100% per day. 99% VaR line = mu - 2.326 sigma = -2.52%.
- Gradient ascent on sigma from 2.5%, 25 steps: step size 0.05 ended at 2.322, step size 1.0 at 1.100, step size 3.0 at 1.234 (bouncing). Largest stable step size is about 2.8, matching sigma_hat^2 ln(10) = 2.79.
- Decision rule fixed before opening the test set: under an honest model breaches follow Binomial(1,223, 0.01) (mean 12.2, sd 3.5); 6 to 19 breaches count as consistent, 20 or more as too many.
- The test set was opened once, after checking the file fingerprint.

## Results

| Quantity | Value |
| --- | --- |
| Test days | 1,223 |
| Breaches | 10 (0.82%) |
| Expected if the model is honest | 12.2 (sd 3.5) |
| P(X >= 10) | 0.78 |
| Exact two-sided p-value | 0.67 |
| Likelihood-ratio p-value | 0.51 |
| 95% interval for the true breach rate | about 0.4% to 1.5% |

![Test-period breaches](figures/fig4_test_breaches.png)
![Binomial distribution with the observed count](figures/fig5_binomial.png)
![Gradient ascent with three step sizes](figures/fig8_gradient_ascent.png)

## Limits and what did not work

- The guess (more than 1% breaches) was wrong.
- The test has low power: if the true breach rate were 1.5%, 20 or more breaches would appear only about 38% of the time.
- 2022-2026 contains no crash comparable to March 2020, which widened sigma in training. This is a possible reason the line held up; it was not tested.
- Training data have excess kurtosis 14.1 and five days beyond 5 standard deviations (worst: 12.7 on 23 March 2020), so the Normal tails are too thin.
- Exploratory, outside the pre-set rule: breach days averaged -3.41% against -2.89% expected from the Normal model.
- Possible next steps: rolling-window sigma, Student-t model, Expected Shortfall, choosing sigma on a separate validation period.

## Repository layout

```
notebooks/   story-style Jupyter notebook (outputs included)
figures/     figures used in the paper and this README
paper/       2-page writeup (PDF) and LaTeX source
slides/      interactive slide deck (HTML), if included
data/        how to obtain the data (no data files)
SOURCES.md   data sources and licences
AI-NOTES.md  how AI was used
```

## How to run

1. `pip install -r requirements.txt`
2. Open `notebooks/var_backtest_nifty50.ipynb` in Jupyter.
3. Run the cells in order. Step 3 downloads the data from Yahoo Finance and locks the test file; it refuses to run a second time. Downloaded data may differ slightly from the data used here, because Yahoo revises history.

## How AI was used

AI (Claude) explained finance concepts, suggested options, and drafted starter code, plots, text and the video script; another AI tool built the interactive slides. The question, data and split, the guess and decision rule, running every cell, opening the test set once, and the conclusions are the author's own work. Details in [AI-NOTES.md](AI-NOTES.md).

## Licence

Code: MIT. Data are not redistributed; see [SOURCES.md](SOURCES.md).

Author: Vishal Shukla, MSc Mathematics and Computing, ICT Mumbai.
