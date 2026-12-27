"""Shared lesson controls. Parameter ranges and defaults stay on each page."""
import re
from pathlib import Path

import numpy as np
import streamlit as st

# 1. Chapter colours: active text, pale background and inactive border.
THEMES = {
    "orange": ("#995515", "#fcf3e8", "#e3c9a9"),
    "blue": ("#1765a0", "#edf5fc", "#b5cfe3"),
    "green": ("#236b45", "#eef7f0", "#bdd9c5"),
    "violet": ("#7140a0", "#f5effa", "#d2bde2"),
    "red": ("#932536", "#faeff0", "#debcc0"),
}


def style_topic_tabs(key, count, active, pale, border):
    """Use the same geometry for single-color and multicolor topic selectors."""
    css = (Path(__file__).parent / "assets/css/topic_tabs.css").read_text(encoding="utf-8")
    for token, value in {"KEY": key, "COUNT": str(count), "ACTIVE": active,
                         "PALE": pale, "BORDER": border}.items():
        css = css.replace("__" + token + "__", value)
    st.markdown("<style>" + css + "</style>", unsafe_allow_html=True)


def topic_tabs(label, options, *, key, color, format_func=str, default=None):
    """Keep one topic selected, including after a repeated click or page visit."""
    saved = key + "_selected"
    current = st.session_state.get(key) or st.session_state.get(saved) or default or options[0]
    if current not in options:
        current = options[0]
    st.session_state[saved] = current
    st.session_state[key] = current

    def retain():
        selected = st.session_state.get(key) or st.session_state[saved]
        st.session_state[key] = selected
        st.session_state[saved] = selected

    style_topic_tabs(key, len(options), *THEMES[color])
    return st.segmented_control(
        label, options, key=key, width="stretch", label_visibility="collapsed",
        format_func=lambda value: re.sub(r"^(\d{2}):\s*", r"\1  ", format_func(value)),
        on_change=retain,
    ) or current


def physical_log_slider(label, minimum, maximum, default, *, key, help):
    """Display physical values over 100 log intervals, retaining full precision."""
    # String choices keep even adjacent values near 1e-9 distinct in Streamlit.
    # Look up the original float instead of converting the rounded label back.
    grid = np.geomspace(minimum, maximum, 101).tolist()
    values = {f"{v:.2e}": v for v in grid}
    # Matrix K and vertical-fracture S have defaults between grid points.
    # Keep these selectable without displacing either neighbour or limit.
    initial = f"{default:.2e}"
    values[initial] = default
    selected = st.select_slider(label, sorted(values, key=values.get), value=initial,
                                key=key, help=help)
    return values[selected]


def action_button(label, *, key, required=False, disabled=False):
    """Center a command within the surrounding page or question column."""
    role = "required" if required else "optional"
    with st.container(horizontal=True, horizontal_alignment="center", key=f"pt_action_{role}_{key}"):
        return st.button(label, key=key, type="primary" if required else "secondary", disabled=disabled)


def mark_completed(key):
    """Outline a button only while its matching result is on screen.

    Called after the calculation so a failed run never acquires the repeat
    style. The internal widget key stays the same across reruns and fragments.
    """
    st.html(f"""<style>
        .st-key-{key} {{ --action-bg: white; --action-fg: var(--action-color); }}
    </style>""")


def centered_download(label, **kwargs):
    """Give single CSV and template downloads the same alignment as figure exports."""
    with st.container(horizontal=True, horizontal_alignment="center"):
        return st.download_button(label, **kwargs)
