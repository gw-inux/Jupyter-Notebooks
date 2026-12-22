"""Shared, scoped topic navigation; numerical and plot settings stay on each page."""
import re
from pathlib import Path

import streamlit as st

# 1. Chapter colours: active text, pale background and inactive border.
THEMES = {
    "orange": ("#995515", "#fcf3e8", "#e3c9a9"),
    "blue": ("#1765a0", "#edf5fc", "#b5cfe3"),
    "green": ("#236b45", "#eef7f0", "#bdd9c5"),
    "violet": ("#7140a0", "#f5effa", "#d2bde2"),
    "red": ("#932536", "#faeff0", "#debcc0"),
}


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

    active, pale, border = THEMES[color]
    css = (Path(__file__).parent / "assets/css/topic_tabs.css").read_text(encoding="utf-8")
    for token, value in {"KEY": key, "COUNT": str(len(options)), "ACTIVE": active,
                         "PALE": pale, "BORDER": border}.items():
        css = css.replace("__" + token + "__", value)
    st.markdown("<style>" + css + "</style>", unsafe_allow_html=True)
    return st.segmented_control(
        label, options, key=key, width="stretch", label_visibility="collapsed",
        format_func=lambda value: re.sub(r"^(\d{2}):\s*", r"\1  ", format_func(value)),
        on_change=retain,
    ) or current
