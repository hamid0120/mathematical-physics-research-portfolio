#!/usr/bin/env python3
"""Reproducible Q1 finite-element calculation of the first-order curl response.

Model
-----
On the cut-open logarithmic spiral annulus, r in [1, 3], eta in [0, 2*pi],
with g(r)=kappa*log(r), V(r)=alpha*(r-1), and F_1=r e_eta, solve

  T int rho_0 grad(H) . grad(phi) dA = int rho_0 F_1 . grad(phi) dA,

with the natural no-flux boundary condition. The additive constant is fixed by
int H rho_0 dA = 0. The first-order radial response is

  S_kappa = int rho_0 partial_eta H dA.

The code uses bilinear Q1 elements and 2x2 Gauss quadrature on a rectangular
(r, eta) mesh. No external data are required.

Example
-------
python simulate_spiral_vortex.py --nr 120 --neta 160
python simulate_spiral_vortex.py --refine
"""
from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.integrate import trapezoid


@dataclass(frozen=True)
class Parameters:
    r1: float = 1.0
    r2: float = 3.0
    alpha: float = 0.2
    omega: float = 1.0
    temperature: float = 0.5


def solve_response(kappa: float, nr: int = 120, neta: int = 160,
                   par: Parameters = Parameters()) -> tuple[float, float]:
    """Return (S_kappa, mean_radius) from a Q1 weak solve."""
    if kappa < 0:
        raise ValueError("This script's benchmark uses kappa >= 0.")
    if nr < 2 or neta < 4:
        raise ValueError("Use nr >= 2 and neta >= 4.")

    r1, r2 = par.r1, par.r2
    alpha, omega, T = par.alpha, par.omega, par.temperature
    r_nodes = np.linspace(r1, r2, nr + 1)
    eta_nodes = np.linspace(0.0, 2.0 * np.pi, neta + 1)
    nnode = (nr + 1) * (neta + 1)

    def node(i: int, j: int) -> int:
        return i * (neta + 1) + j

    # Tensor-product two-point Gauss quadrature on [0,1]^2.
    gp = (0.5 - 0.5 / np.sqrt(3.0), 0.5 + 0.5 / np.sqrt(3.0))
    gauss_weight = 0.25

    V = lambda r: alpha * (r - r1)
    exponent_at_corners = [
        (omega * (kappa * np.log(r / r1) + eta) - V(r)) / T
        for r in (r1, r2) for eta in (0.0, 2.0 * np.pi)
    ]
    shift = max(exponent_at_corners)

    rows: list[int] = []
    cols: list[int] = []
    vals: list[float] = []
    mass = np.zeros(nnode)
    rhs_r = np.zeros(nnode)
    rhs_eta = np.zeros(nnode)
    total_mass = 0.0
    first_radial_moment = 0.0

    for i in range(nr):
        rlo, rhi = r_nodes[i], r_nodes[i + 1]
        hr = rhi - rlo
        for j in range(neta):
            elo, ehi = eta_nodes[j], eta_nodes[j + 1]
            he = ehi - elo
            ids = [node(i, j), node(i + 1, j),
                   node(i, j + 1), node(i + 1, j + 1)]
            ke = np.zeros((4, 4))
            me = np.zeros(4)
            bre = np.zeros(4)
            bee = np.zeros(4)

            for xi in gp:
                for zeta in gp:
                    N = np.array([(1-xi)*(1-zeta), xi*(1-zeta),
                                  (1-xi)*zeta, xi*zeta])
                    dN_dxi = np.array([-(1-zeta), (1-zeta), -zeta, zeta])
                    dN_dzeta = np.array([-(1-xi), -xi, (1-xi), xi])
                    Nr = dN_dxi / hr
                    Ne = dN_dzeta / he
                    r = rlo + xi * hr
                    eta = elo + zeta * he
                    exponent = (omega * (kappa*np.log(r/r1) + eta) - V(r))/T - shift
                    rho = float(np.exp(exponent))
                    jac = hr * he * r
                    wt = jac * gauss_weight * rho
                    total_mass += wt
                    first_radial_moment += wt * r
                    me += wt * N
                    # Physical gradient components in (r, eta):
                    # d_r|theta = d_r|eta - g'(r) d_eta, and e_theta component = d_eta/r.
                    gprime = kappa / r
                    radial_part = Nr - gprime * Ne
                    ke += T * wt * (
                        np.outer(radial_part, radial_part)
                        + np.outer(Ne, Ne) / (r*r)
                    )
                    # Poisson forcing: int rho (r - mean_r) phi dA.
                    bre += wt * r * N
                    # Curl-response functional: int rho partial_eta H dA.
                    bee += wt * Ne

            for a, ia in enumerate(ids):
                mass[ia] += me[a]
                rhs_r[ia] += bre[a]
                rhs_eta[ia] += bee[a]
            for a, ia in enumerate(ids):
                for b, ib in enumerate(ids):
                    val = ke[a, b]
                    if val != 0.0:
                        rows.append(ia)
                        cols.append(ib)
                        vals.append(val)

    mean_r = first_radial_moment / total_mass
    rhs = rhs_r - mean_r * mass
    stiffness = sp.coo_matrix((vals, (rows, cols)), shape=(nnode, nnode)).tocsr()

    # Constrained solve [K m; m^T 0] [H;lambda] = [b;0].
    saddle = sp.bmat(
        [[stiffness, sp.csr_matrix(mass[:, None])],
         [sp.csr_matrix(mass[None, :]), None]],
        format="csc",
    )
    solution = spla.spsolve(saddle, np.concatenate((rhs, [0.0])))
    H = solution[:-1]
    response = float(np.dot(rhs_eta, H) / total_mass)

    if not np.isfinite(response) or not np.isfinite(mean_r):
        raise RuntimeError("Non-finite FEM result; check mesh and parameters.")
    return response, mean_r


def inverse_design_check(par: Parameters = Parameters()) -> float:
    """Discrete consistency check for the inverse wall formula."""
    r = np.linspace(par.r1, par.r2, 1001)
    T, omega = par.temperature, par.omega
    target_u = 0.35 * (r - 2.0)**2 + 0.1 * r
    unnormalized = r * np.exp(-target_u / T)
    target = unnormalized / trapezoid(unnormalized, r)
    V = par.alpha * (r - par.r1)
    g = (V + T * np.log(target / r)) / omega
    recovered_u = V - omega * g
    recovered_unnorm = r * np.exp(-recovered_u / T)
    recovered = recovered_unnorm / trapezoid(recovered_unnorm, r)
    return float(np.max(np.abs(target - recovered)))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nr", type=int, default=120, help="radial elements (default: 120)")
    parser.add_argument("--neta", type=int, default=160, help="angular elements (default: 160)")
    parser.add_argument("--outdir", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--refine", action="store_true", help="also run a coarser 80x100 mesh")
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)

    par = Parameters()
    kappas = [0.0, 0.5, 1.0, 2.0, 3.0, 4.0]
    results = []
    for kappa in kappas:
        S, mean_r = solve_response(kappa, args.nr, args.neta, par)
        results.append((kappa, S, mean_r))
        print(f"kappa={kappa:4.1f}  S={S: .9f}  mean_r={mean_r:.9f}")

    if abs(results[0][1]) > 1e-8:
        raise AssertionError(f"Straight-wall response should be zero; got {results[0][1]}")
    if not all(results[i][1] > 0 for i in range(1, len(results))):
        raise AssertionError("Expected positive response for the tested positive windings.")

    if args.refine:
        print("\nCoarse-mesh comparison (80x100):")
        for kappa in kappas:
            S, _ = solve_response(kappa, 80, 100, par)
            print(f"kappa={kappa:4.1f}  S={S: .9f}")

    csv_path = args.outdir / "curl_response_results.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["kappa", "S_kappa", "mean_radius", "nr", "neta"])
        writer.writerows([[k, s, m, args.nr, args.neta] for k, s, m in results])

    k = np.array([row[0] for row in results])
    s = np.array([row[1] for row in results])
    fig, ax = plt.subplots(figsize=(7.2, 4.6), constrained_layout=True)
    ax.plot(k, s, marker="o", linewidth=1.8, label=r"Q$_1$ FEM response $S_\kappa$")
    ax.axhline(0.0, linewidth=0.8)
    ax.set_xlabel(r"spiral winding $\kappa$")
    ax.set_ylabel(r"first-order radial response $S_\kappa$")
    ax.set_title("Curl-response curve for a vortex-driven cut annulus")
    ax.grid(True, alpha=0.25)
    ax.legend()
    fig.savefig(args.outdir / "curl_response_curve.png", dpi=220)
    plt.close(fig)

    inv_error = inverse_design_check(par)
    print(f"\nInverse-design reconstruction max error: {inv_error:.3e}")
    if inv_error > 1e-10:
        raise AssertionError("Inverse-design consistency check failed.")
    print(f"Wrote {csv_path}")
    print(f"Wrote {args.outdir / 'curl_response_curve.png'}")


if __name__ == "__main__":
    main()
