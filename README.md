<div align="center">

# 📉 Nifty 50: Does a 99% VaR Model Hold on Unseen Data?

### Normal VaR fitted on 2010–2021, tested once on 1,223 days from 2022 to 2026

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Domain](https://img.shields.io/badge/Domain-Market%20Risk-8B0000)
![Test days](https://img.shields.io/badge/Test%20days-1%2C223-4A4A4A)

![Test-period breaches](figures/fig4_test_breaches.png)

</div>

---

**Read more:** [2-page writeup](paper/var-backtest-writeup.pdf) · [Full paper](paper/var-backtest-full-paper.pdf) · [Interactive slides](https://sites.google.com/view/nifty-50-99-var-interactive-sl/full-page-embed) · [Notebook](notebooks/var_backtest_nifty50.ipynb)

Final project for the Probability for AI course (December 2026).

## ⚡ Key findings

| | Finding | Number |
|---|---|---|
| ✅ | **Breach count passes** | 10 observed, 12.2 expected (LR p = 0.51) |
| 🔗 | **No sign of back-to-back breaches** (exploratory) | Independence p = 0.68 |
| ⚠️ | **Returns have fat tails** | Excess kurtosis 14.1 in training |
| 💥 | **Breach days were worse than the model implies** (exploratory) | -3.41% vs -2.89% |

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

## 🧮 Method

- Model: daily log return ~ Normal(mu, sigma^2), independent across days.
- Score: sum of log10 likelihoods of the training returns. Maximum likelihood estimates (training data only): mu = 0.0408% per day, sigma = 1.100% per day. 99% VaR line = mu - 2.326 sigma = -2.52%.
- Gradient ascent on sigma from 2.5%, 25 steps: step size 0.05 ended at 2.322, step size 1.0 at 1.100, step size 3.0 at 1.234 (bouncing). Largest stable step size is about 2.8, matching sigma_hat^2 ln(10) = 2.79.
- Decision rule fixed before opening the test set: under an honest model breaches follow Binomial(1,223, 0.01) (mean 12.2, sd 3.5); 6 to 19 breaches count as consistent, 20 or more as too many.
- The test set was opened once, after checking the file fingerprint.

## 📊 Training data

![Training returns](figures/fig1_train_returns.png)
![Returns vs fitted Normal](figures/fig2_hist_vs_normal.png)
![QQ plot](figures/fig3_qq.png)

## 🧪 Results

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

The independence test (`src/validate.py`) was added after the test set had been opened.

## ⚠️ Limits and what did not work

- The guess (more than 1% breaches) was wrong.
- The test has low power: if the true breach rate were 1.5%, 20 or more breaches would appear only about 38% of the time.
- 2022-2026 contains no crash comparable to March 2020, which widened sigma in training. This is a possible reason the line held up; it was not tested.
- Training data have excess kurtosis 14.1 and five days beyond 5 standard deviations (worst: 12.7 on 23 March 2020), so the Normal tails are too thin.
- Exploratory, outside the pre-set rule: breach days averaged -3.41% against -2.89% expected from the Normal model.
- Possible next steps: rolling-window sigma, Student-t model, Expected Shortfall, choosing sigma on a separate validation period.

## 📁 Repository structure

```
notebooks/   Jupyter notebook with outputs
src/         coverage and independence tests
figures/     charts
paper/       2-page writeup and full paper (PDF)
data/        how to obtain the data (no data files)
SOURCES.md   data sources and licences
AI-NOTES.md  how AI was used
```

## 💻 How to run

1. `pip install -r requirements.txt`
2. Open `notebooks/var_backtest_nifty50.ipynb` and run the cells in order. It downloads the data if no saved split exists. A fresh download may differ from the original, in which case the notebook shows a fingerprint warning.
3. From the repository root, run `python src/validate.py`.

## How AI was used

AI (Claude) explained finance concepts, suggested options, and drafted starter code, plots, text and the video script; another AI tool built the interactive slides. The question, data and split, the guess and decision rule, running every cell, opening the test set once, and the conclusions are the author's own work. Details in [AI-NOTES.md](AI-NOTES.md).

## Licence

Code: MIT. Data are not redistributed; see [SOURCES.md](SOURCES.md).

---

<div align="center">

**Built by Vishal Shukla**, MSc Mathematics and Computing, ICT Mumbai · [LinkedIn](https://www.linkedin.com/in/vishalashukla) · [GitHub](https://github.com/vishal-shukla89)

</div>
