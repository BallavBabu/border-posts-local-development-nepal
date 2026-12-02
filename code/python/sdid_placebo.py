"""Synthetic difference-in-differences with placebo-in-space inference for a single treated site.

The estimator follows Arkhangelsky et al. (2021). A demeaned synthetic control (Ferman and Pinto 2021)
and an equal-weight difference-in-differences are available for comparison. Inference permutes the
treated label over never-treated sites and inverts the placebo test for a constant effect
(Firpo and Possebom 2018).

Input is a site-by-period matrix Y (pandas DataFrame, sites in rows, ordered periods in columns)
with no missing cells, for example quarterly asinh radiance net of each site's pre-period
calendar-month means.

Example
-------
>>> res = infer(Y, treated='birgunj', pre_end='2018Q1', a='2018Q2', b='2020Q1', kind='sdid')
>>> res['tau'], res['p_abs'], (res['set90_lo'], res['set90_hi'])
"""
import numpy as np
import pandas as pd
from scipy.optimize import minimize


def simplex_ls(A, b, reg=0.0):
    """Least squares on the simplex with an intercept (weights >= 0, sum to 1), ridge penalty `reg`."""
    A = A - A.mean(0)
    b = b - b.mean()
    n = A.shape[1]
    H = A.T @ A + reg * np.eye(n)
    f = A.T @ b
    r = minimize(lambda w: w @ H @ w - 2 * f @ w, np.ones(n) / n, jac=lambda w: 2 * H @ w - 2 * f,
                 method='SLSQP', bounds=[(0, 1)] * n,
                 constraints=[{'type': 'eq', 'fun': lambda w: w.sum() - 1}],
                 options={'maxiter': 500, 'ftol': 1e-12})
    return r.x


def est(Y, treated, pre, post, kind='sdid'):
    """Return (tau, pre-period RMSE of the gap, unit weights) for one treated row of Y."""
    C = Y.drop(index=treated)
    y = Y.loc[treated]
    if kind == 'sdid':
        dif = np.diff(C[pre].values, axis=1)
        zeta = len(post) ** 0.25 * dif.std(ddof=1)
        w = simplex_ls(C[pre].values.T, y[pre].values, reg=zeta ** 2 * len(pre))
        lam = simplex_ls(C[pre].values, C[post].mean(1).values, reg=1e-6 * dif.std() ** 2 * C.shape[0])
    elif kind == 'sc_dm':
        w = simplex_ls(C[pre].values.T, y[pre].values)
        lam = np.ones(len(pre)) / len(pre)
    else:  # equal-weight difference-in-differences
        w = np.ones(C.shape[0]) / C.shape[0]
        lam = np.ones(len(pre)) / len(pre)
    gap = y - C.T @ w
    tau = gap[post].mean() - gap[pre].values @ lam
    rmse = np.sqrt(((gap[pre] - gap[pre].values @ lam) ** 2).mean())
    return tau, rmse, pd.Series(w, index=C.index)


def infer(Y, treated, pre_end, a, b, kind='sdid', grid=(-1.5, 1.5, 3001), level=0.10):
    """Point estimate, placebo p-values and a test-inversion confidence set for a constant effect."""
    pre = [q for q in Y.columns if q <= pd.Period(pre_end, 'Q')]
    post = [q for q in Y.columns if pd.Period(a, 'Q') <= q <= pd.Period(b, 'Q')]
    tb, rb, w = est(Y, treated, pre, post, kind)
    P = Y.drop(index=treated)
    pl = np.array([est(P, s, pre, post, kind)[:2] for s in P.index])
    taus, ratios = pl[:, 0], np.abs(pl[:, 0]) / pl[:, 1]
    n = len(taus)
    acc = [c for c in np.linspace(*grid) if (1 + np.sum(np.abs(taus) >= abs(tb - c))) / (1 + n) > level]
    return dict(tau=tb, pre_rmse=rb,
                p_abs=(1 + np.sum(np.abs(taus) >= abs(tb))) / (1 + n),
                p_rmse_ratio=(1 + np.sum(ratios >= abs(tb) / rb)) / (1 + n),
                set90_lo=min(acc), set90_hi=max(acc), weights=w)
