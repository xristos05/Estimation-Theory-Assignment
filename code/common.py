"""Shared pieces used by every section: paths, data loading, figure saving."""
from pathlib import Path
from types import SimpleNamespace

import matplotlib
matplotlib.use("Agg")  # save figures to files, no window needed
import matplotlib.pyplot as plt
import numpy as np
from scipy.io import loadmat

# All paths are relative to the project root (the folder above code/).
ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "TDOA_AUTH.mat"
FIGURES = ROOT / "figures"
RESULTS = ROOT / "results"

# Field names as listed in section 6.4 of the assignment.
FIELDS = ["receiver_xy", "theta_initial", "theta_true", "time", "sigma_t_ns", "X"]


def load_data():
    """Load data/TDOA_AUTH.mat.

    S        (5, 2)              receiver positions [m], S1 in row 0
    x0       (2,)                known initial position [m]
    xs_true  (2, N)              true route [m]: evaluation and plots ONLY
    time     (N,)                time instants [s]
    sigma_ns (5,)                noise levels [ns]
    X        (4, N, L, 5)        measurement, time, realization, noise level [m]
    """
    if not DATA_FILE.exists():
        raise SystemExit(f"Data file not found. Copy TDOA_AUTH.mat to: {DATA_FILE}")
    m = loadmat(DATA_FILE)
    missing = [f for f in FIELDS if f not in m]
    if missing:
        found = [k for k in m if not k.startswith("__")]
        raise SystemExit(f"Missing fields {missing}. The file contains {found}")

    d = SimpleNamespace(
        S=m["receiver_xy"].astype(float),
        x0=m["theta_initial"].astype(float).ravel(),
        xs_true=m["theta_true"].astype(float),
        time=m["time"].astype(float).ravel(),
        sigma_ns=m["sigma_t_ns"].astype(float).ravel(),
        X=m["X"],
        c=3e8,   # propagation speed [m/s]
        T=1.0,   # sampling period [s]
    )
    N = d.time.size
    assert d.S.shape == (5, 2), d.S.shape
    assert d.x0.shape == (2,), d.x0.shape
    assert d.xs_true.shape == (2, N), d.xs_true.shape
    assert d.X.ndim == 4 and d.X.shape[:2] == (4, N), d.X.shape
    assert d.X.shape[3] == d.sigma_ns.size, d.X.shape
    return d


def save_figure(fig, name):
    """Save a figure as figures/<name>.png and close it."""
    FIGURES.mkdir(exist_ok=True)
    fig.savefig(FIGURES / f"{name}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"  saved figures/{name}.png")
