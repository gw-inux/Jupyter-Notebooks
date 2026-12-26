"""Presentation and report exports for measured-data analysis.

1. Workflow headings
2. Processing and model annotations
3. Figure layout and native-resolution downloads

No numerical groundwater or fitting calculations are performed here.
"""
from __future__ import annotations

from html import escape
from io import BytesIO
import math
import re
import textwrap
from threading import RLock

import matplotlib.pyplot as plt
import streamlit as st

from applied_derivative_utils import format_parameter_summary

WORKFLOW_COLORS = (
    ("#285B86", "#EAF2FA"),
    ("#895384", "#F7EBF5"),
    ("#ad7029", "#fff3e4"),
    ("#37775F", "#EDF6F0"),
)
_EXPORT_LOCK = RLock()
_TRIAL_WARNING = "Automatic fit: NOT CONVERGED - trial curve"


def workflow_heading(index: int, title: str) -> None:
    accent, fill = WORKFLOW_COLORS[index]
    st.markdown(
        f'<div class="applied-section-heading" style="--section-accent:{accent};'
        f'--section-fill:{fill}">{escape(title)}</div>', unsafe_allow_html=True,
    )


def processing_settings(cfg: dict, *, include_derivative: bool = True) -> list[str]:
    exclusion = "excluded" if cfg["exclude_flags"] else "retained"
    density = f"{cfg['points_per_decade']} points/log-decade" if cfg["use_reduction"] else "off"
    smoothing = cfg["smoothing"]
    if smoothing != "None":
        smoothing += f"; window={cfg['smooth_window']} points"
        if cfg["smoothing"] == "Savitzky-Golay (advanced)":
            smoothing += "; polynomial order=2"
    lines = [f"Processing: Hampel candidates {exclusion}; log-time reduction={density}; smoothing={smoothing}."]
    if include_derivative:
        derivative = cfg["derivative_label"]
        if derivative in {"Bourdet et al. (1989)", "Spane & Wurstner (1993)"}:
            derivative += f"; L={cfg['L']:.2f} log10 cycles"
        elif derivative == "Neighbouring points":
            derivative += f"; {cfg['n_neighbors']} point(s) per side"
        lines.append("Derivative: " + derivative + ".")
    return lines


def model_settings(solution, boundary, params, *, prefix="Manual", result=None) -> list[str]:
    lines = [f"{prefix} model: {solution}; {boundary}.",
             f"{prefix} parameters: " + format_parameter_summary(params) + "."]
    if result is not None:
        free = result["free_parameters"]
        fixed = {key: value for key, value in params.items() if key not in free}
        lines.append("Fitted parameters: " + ", ".join(free) + ". Held fixed: "
                     + (format_parameter_summary(fixed) if fixed else "none") + ".")
        status = "Automatic fit: converged" if result.get("success") else _TRIAL_WARNING
        times = result["time_fit"]
        lines.append(f"{status}; n={len(times)}; used time range={min(times):.4g}-{max(times):.4g} s; "
                     f"RMSE={result['rmse']:.4g} m; MAE={result['mae']:.4g} m; AICc={result['aicc']:.4g}.")
        lines.extend("Fit note: " + note for note in result.get("fit_notes", []))
    return lines


def annotate_figure(fig, data_name: str, settings: list[str], *, full_explanation: bool = True) -> None:
    """Place the legend and wrapped provenance below the axes, without changing limits.

    Grow the page instead of shrinking the plotting area when a model has many
    parameters. Filenames are plain text, so dollar signs cannot become math.
    """
    ax = fig.axes[0]
    width = fig.get_figwidth()
    plot_height = max(3.2, fig.get_figheight() - 1.35)
    wrap_width = max(50, int(width * 13))
    notes = ["Data: " + data_name]
    if full_explanation:
        notes.extend(settings)
        notes.append("Logarithmic axes: only positive values are displayed.")
    elif any(line.startswith(_TRIAL_WARNING) for line in settings):
        notes.append(_TRIAL_WARNING)
    lines = []
    for text in notes:
        lines.extend(textwrap.wrap(str(text), width=wrap_width, break_long_words=True, break_on_hyphens=False) or [""])
    handles, labels = ax.get_legend_handles_labels()
    if ax.get_legend() is not None:
        ax.get_legend().remove()
    legend_columns = 2 if width >= 7 else 1
    legend_wrap = max(30, int(width * 6))
    labels = [textwrap.fill(label, legend_wrap, break_long_words=False, break_on_hyphens=False) for label in labels]
    rows = math.ceil(len(labels) / legend_columns)
    max_label_lines = max((label.count("\n") + 1 for label in labels), default=1)
    legend_height = rows * (.17 * max_label_lines + .08) + .1 if rows else 0
    metadata_height = len(lines) * .155 + .2
    height = plot_height + .6 + .6 + legend_height + metadata_height
    fig.set_size_inches(width, height)
    bottom = metadata_height + legend_height + .6
    ax.set_position([.105, bottom / height, .865, plot_height / height])
    if handles:
        fig.legend(handles, labels, loc="lower center", bbox_to_anchor=(.54, (metadata_height + .06) / height),
                   ncol=legend_columns, fontsize=8, frameon=False, handlelength=2.3)
    for i, line in enumerate(lines):
        fig.text(.105, (metadata_height - .04 - i * .155) / height, line,
                 ha="left", va="top", fontsize=8, color="#344054", parse_math=False)


def figure_bytes(fig, format: str = "png", dpi: int = 300) -> bytes:
    """Render the original Matplotlib figure; PDF stays vector-based."""
    if format not in {"png", "pdf"} or dpi not in {300, 600}:
        raise ValueError("Choose PNG/PDF and 300 or 600 dpi.")
    output = BytesIO()
    with _EXPORT_LOCK:
        fig.savefig(output, format=format, dpi=dpi, facecolor="white")
    return output.getvalue()


def show_report_figure(fig, *, data_name: str, settings: list[str], key: str) -> None:
    # Reserve the plot above the controls. Read the toggle before rendering so
    # the preview and all three downloads share one fully prepared figure.
    preview = st.container()
    controls = st.container(horizontal=True, horizontal_alignment="center", vertical_alignment="center",
                            gap="small", key="applied_downloads_" + key)
    with controls:
        full = st.toggle("Full explanation", value=False, key="applied_full_explanation_" + key)
    annotate_figure(fig, data_name, settings, full_explanation=full)
    with preview:
        st.pyplot(fig)
    # Bind this figure so later reruns cannot relabel an earlier download.
    stem = re.sub(r"[^\w.-]+", "_", data_name, flags=re.UNICODE).strip("._")[:80] or "pumping_test"
    name = f"{stem}_{key}"
    with controls:
        for fmt, dpi, label, suffix, mime in (
            ("png", 300, "Save PNG · 300 dpi", "_300dpi.png", "image/png"),
            ("png", 600, "Save PNG · 600 dpi", "_600dpi.png", "image/png"),
            ("pdf", 300, "Save PDF", ".pdf", "application/pdf"),
        ):
            st.download_button(label, data=lambda fig=fig, fmt=fmt, dpi=dpi: figure_bytes(fig, fmt, dpi),
                               file_name=name + suffix, mime=mime, key=f"applied_{key}_{fmt}_{dpi}",
                               on_click="ignore", width=151)
    plt.close(fig)
