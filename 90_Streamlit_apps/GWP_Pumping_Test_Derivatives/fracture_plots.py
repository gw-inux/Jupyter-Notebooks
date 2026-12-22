"""Drawdown/derivative presentation, independent of the numerical solutions.

1. Single cases use blue drawdown and red derivative (AQTESOLV convention).
2. Parameter studies use one colour per case and solid/dashed curve pairs.
3. References and the radial-flow plateau use neutral colours.
"""
import math

import numpy as np
from matplotlib.figure import Figure
from matplotlib.lines import Line2D

from fracture_text import labels_for

DRAWDOWN_BLUE = "#1764b0"
DERIVATIVE_RED = "#c9343a"
CASE_COLORS = ("#1764b0", "#c65b12", "#26805c", "#7951a3", "#b14b7a", "#62752f")


def response_figure(times, curves, plateau, *, lang="en", study=False, semilog=False,
                    title=None, show_drawdown=True, show_derivative=True):
    """Plot (label, drawdown, derivative) triples without changing their values."""
    tr = labels_for(lang)
    fig = Figure(figsize=(8.8, 6.4))
    ax = fig.subplots()
    handles, labels = [], []
    for index, (name, s, d) in enumerate(curves):
        reference = name.startswith(("Theis", "Unbounded"))
        label = tr(name)
        if lang in {"zh", "ar", "ur", "hi", "fa"}:
            label = {"Network": "N", "No-flow boundary": r"$q_n=0$",
                     "Specified-head boundary": r"$h=h_0$", "Unbounded": r"$D\to\infty$",
                     "Sealed": r"$s_f=\infty$"}.get(name, name)
        for j, values in enumerate((s, d)):
            if not (show_drawdown if j == 0 else show_derivative):
                continue
            y = values if semilog else np.ma.masked_less_equal(values, 0)
            if reference:
                color, style = "#424242", ("--", ":")[j]
            elif study:
                color, style = CASE_COLORS[index % len(CASE_COLORS)], ("-", "--")[j]
            else:
                color, style = (DRAWDOWN_BLUE, DERIVATIVE_RED)[j], ("-", "--")[j]
            line, = ax.plot(times, y, color=color, ls=style, lw=2.1 if not reference else 1.6)
            if not study or reference:
                quantity = ("$s$", r"$ds/d\ln(t)$")[j] if lang in {"zh", "ar", "ur", "hi", "fa"} else tr(("Drawdown", "Derivative")[j])
                handles.append(line)
                labels.append(f"{label}: {quantity}")
            elif j == (0 if show_drawdown else 1):
                handles.append(line)
                labels.append(label)
    if study and show_drawdown and show_derivative:
        handles.append(Line2D([], [], color="0.25", ls="--", lw=2))
        labels.append(r"$ds/d\ln(t)$" if lang in {"zh", "ar", "ur", "hi", "fa"} else tr("Derivative"))
    if show_derivative:
        handles.append(ax.axhline(plateau, color="0.45", ls=":", lw=1.3, zorder=0))
        labels.append(r"$Q/(4\pi T)$")
    ax.set_xscale("log")
    ax.set_xlim(times[0], times[-1])
    if not semilog:
        ax.set_yscale("log")
        high = max(plateau, *(np.max(pair) for _, *pair in curves))
        ax.set_ylim(max(plateau * 1e-5, high * 1e-8), high * 2)
    else:
        ax.set_ylim(bottom=0)
    symbol = r"$s$, $ds/d\ln(t)$" if show_drawdown and show_derivative else (
        "$s$" if show_drawdown else r"$ds/d\ln(t)$")
    text = "Drawdown and derivative" if show_drawdown and show_derivative else (
        "Drawdown" if show_drawdown else "Derivative")
    ax.set_ylabel(("" if lang in {"zh", "ar", "ur", "hi", "fa"} else tr(text) + "\n") + symbol + " [m]", fontsize=12)
    ax.set_xlabel(("$t$" if lang in {"zh", "ar", "ur", "hi", "fa"} else tr("Time since pumping started") + " $t$") + " [s]", fontsize=12)
    ax.grid(which="both", alpha=.3)
    if title and lang not in {"ar", "ur", "hi", "zh", "fa"}:
        ax.set_title(title, fontsize=14)
    rows = math.ceil(len(handles) / 2)
    bottom = min(.40, .15 + .038 * rows)
    ax.legend(handles, labels, loc="upper center", bbox_to_anchor=(.5, -.17),
              ncol=2, frameon=False, fontsize=10)
    fig.subplots_adjust(left=.14, right=.97, top=.93, bottom=bottom)
    return fig
