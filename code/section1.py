"""Section 1: check the data and plot the receivers and the true route."""
import matplotlib.pyplot as plt
import numpy as np

from common import save_figure


def check_data(d):
    N, L = d.X.shape[1], d.X.shape[2]
    step = np.linalg.norm(np.diff(d.xs_true, axis=1), axis=0)
    print(f"  N = {N} time samples, L = {L} realizations, X shape = {d.X.shape}")
    print(f"  noise levels [ns]: {d.sigma_ns}")
    print(f"  noise levels as distance c*sigma_t [m]: {d.c * d.sigma_ns * 1e-9}")
    print(f"  route length = {step.sum():.1f} m, mean speed = {step.mean() / d.T:.2f} m/s")
    print(f"  |theta_initial - theta_true[0]| = "
          f"{np.linalg.norm(d.x0 - d.xs_true[:, 0]):.3g} m")

    # Averaging realizations suppresses the noise, so the mean measurement must
    # match the noise-free range differences R_{i+1} - R_1. This confirms that
    # we read the axes of X and the receiver order correctly.
    R = np.linalg.norm(d.xs_true[:, None, :] - d.S.T[:, :, None], axis=0)  # (5, N)
    h = R[1:] - R[0]                                                       # (4, N)
    k = int(np.argmin(d.sigma_ns))
    err = np.abs(d.X[:, :, :, k].mean(axis=2) - h).max()
    print(f"  max |mean(X) - (R_i+1 - R_1)| at {d.sigma_ns[k]:g} ns = {err:.3f} m")


def plot_geometry(d):
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.plot(*d.xs_true, color="tab:blue", lw=2, label="True route")
    ax.plot(*d.x0, "o", color="tab:green", ms=8, label="Known start, n = 0")
    ax.plot(d.S[:, 0], d.S[:, 1], "^", color="tab:red", ms=10, label="Receivers")
    for i, (x, y) in enumerate(d.S, start=1):
        ax.annotate(f"S{i}", (x, y), xytext=(8, 6), textcoords="offset points")
    ax.set(xlabel="East (m)", ylabel="North (m)", title="Receivers and vehicle route")
    ax.set_aspect("equal")
    ax.margins(0.1)
    ax.grid(alpha=0.3)
    ax.legend()
    save_figure(fig, "Q1_geometry")


def run(d):
    check_data(d)
    plot_geometry(d)
