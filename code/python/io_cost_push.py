"""Leontief cost-push price model for a fall in landed import prices.

With domestic technical coefficients A (n x n), imported-input coefficients M (n x n, product rows,
using-industry columns) and a vector tau of proportional import price changes by product, producer
prices change by

    dp' = (tau' M) (I - A)^-1

The direct part (own imported inputs) is tau' M. The remainder reaches each industry through its
domestic suppliers. Household prices weight domestic and imported final purchases by their shares
in final demand.

Shock used in the project
-------------------------
For a saving, tau_j = -s * d * v for affected imported goods, with zero for petroleum.
Here s is the affected share, d is days saved, and v is the positive ad valorem cost per day
(Hummels and Schaur 2013). A negative dp denotes a simulated producer-price decrease.
"""
import numpy as np


def coefficients(Z_dom, Z_imp, x):
    """Domestic and imported input coefficients from flow matrices and industry output x."""
    x = np.asarray(x, float)
    inv = np.divide(1.0, x, out=np.zeros_like(x), where=x > 0)
    return Z_dom * inv, Z_imp * inv


def price_change(A, M, tau):
    """Producer price change by industry (same units as tau) and its direct part."""
    direct = tau @ M
    total = np.linalg.solve((np.eye(A.shape[0]) - A).T, direct)
    return total, direct


def household_price_change(dp, tau, f_dom, f_imp):
    """Change in the household price index from domestic (f_dom) and imported (f_imp) final purchases."""
    w = f_dom.sum() + f_imp.sum()
    return (dp @ f_dom + tau @ f_imp) / w


def import_cost_saving(tau, Z_imp, F_imp):
    """Positive expenditure saving for a fall in import prices, holding quantities fixed."""
    return -(tau @ Z_imp.sum(1) + tau @ F_imp.sum(1))


if __name__ == '__main__':
    # Toy two-sector check: sector 0 imports inputs, sector 1 buys from sector 0.
    A = np.array([[0.1, 0.3], [0.05, 0.1]])
    M = np.array([[0.2, 0.0], [0.0, 0.0]])
    tau = np.array([-0.01, 0.0])
    dp, direct = price_change(A, M, tau)
    print('total', dp.round(5), 'direct', direct.round(5))
