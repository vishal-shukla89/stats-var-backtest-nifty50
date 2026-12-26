"""Coverage and independence tests for a fixed VaR line. Run from the repo root."""
import numpy as np
import pandas as pd
from scipy.stats import chi2, norm
from scipy.special import xlogy

train = pd.read_csv("notebooks/train_returns.csv")["log_return"]
test = pd.read_csv("notebooks/test_returns_LOCKED.csv")["log_return"]
var = train.mean() + norm.ppf(0.01) * train.std(ddof=0)

def loglik(k, n, p):
    return xlogy(k, p) + xlogy(n - k, 1 - p)

hit = (test < var).to_numpy().astype(int)
n, x = len(hit), hit.sum()
kupiec = 2 * (loglik(x, n, x / n) - loglik(x, n, 0.01))

t = np.zeros((2, 2))
for a, b in zip(hit[:-1], hit[1:]):
    t[a, b] += 1
pooled = t[:, 1].sum() / t.sum()
ind = 2 * sum(loglik(t[i, 1], t[i].sum(), t[i, 1] / t[i].sum())
              - loglik(t[i, 1], t[i].sum(), pooled) for i in (0, 1))

print(f"VaR {var:.4%}  breaches {x}/{n}")
print(f"Kupiec p = {chi2.sf(kupiec, 1):.2f}")
print(f"Independence p = {chi2.sf(ind, 1):.2f}")
print(f"Conditional coverage p = {chi2.sf(kupiec + ind, 2):.2f}")
print(f"Average breach loss {test[test < var].mean():.2%}")
print(f"Normal expected shortfall {train.mean() - train.std(ddof=0) * norm.pdf(norm.ppf(0.01)) / 0.01:.2%}")
