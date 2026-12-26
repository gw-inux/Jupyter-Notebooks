"""Fracture self-assessments. Each iNUX file is usable independently.

1. Select the localised bank with English fallback.
2. Show four options per question and check the complete selection.
"""
import json
from pathlib import Path

import streamlit as st

from lesson_ui import action_button

_QUESTIONS = Path(__file__).resolve().parent / "assets" / "questions"
_STAGE = {"initial": "01", "progress": "02", "final": "03"}
_CHECK = {
    "en": "Check answer", "de": "Antwort prüfen", "it": "Verifica risposta",
    "es": "Comprobar respuesta", "pt": "Verificar resposta",
    "fr": "Vérifier la réponse", "zh": "检查答案",
    "hi": "उत्तर जाँचें", "ar": "تحقق من الإجابة", "ur": "جواب جانچیں",
    "ru": "Проверить ответ", "fa": "بررسی پاسخ",
}


def load_questions(stage: str, lang: str) -> list:
    """Only use a translation with the same ordered answer key as English."""
    stem = f"fractured_ass_{_STAGE[stage]}"
    original = json.loads((_QUESTIONS / f"{stem}_en.json").read_text(encoding="utf-8"))
    if lang == "en" or lang not in _CHECK:
        return original
    path = _QUESTIONS / f"{stem}_{lang}.json"
    try:
        localized = json.loads(path.read_text(encoding="utf-8"))
        if len(localized) == len(original) and all(
            all(q[field].strip() for field in ("question", "success", "error"))
            and all(label.strip() for label in q["options"])
            and all(type(value) is bool for value in q["options"].values())
            and list(q["options"].values()) == list(ref["options"].values())
            for q, ref in zip(localized, original)
        ):
            return localized
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        pass
    return original


@st.fragment
def render_assessment(stage: str, lang: str) -> None:
    """Place inside the lesson's corresponding assessment expander."""
    questions = load_questions(stage, lang)
    for start in range(0, len(questions), 2):
        for i, (column, item) in enumerate(zip(st.columns(2), questions[start:start + 2]), start + 1):
            # Position-based keys retain answers across translations and keep
            # the correct choices out of widget keys in the browser.
            key = f"fa_{stage}_q{i}"
            # A nested block allows multiline labels in narrow columns.
            with column.container(key=f"pt_choices_{key}"):
                st.markdown(f"**Q{i}. {item['question']}**")
                labels = list(item["options"])
                correct = list(item["options"].values())
                if sum(correct) == 1:
                    choice = st.radio(item["question"], range(len(labels)), index=None,
                                      format_func=labels.__getitem__, label_visibility="collapsed",
                                      key=f"{key}_choice")
                    selected = [choice == j for j in range(len(labels))]
                else:
                    selected = [
                        st.checkbox(label, key=f"{key}_{letter}")
                        for letter, label in zip("ABCD", labels)
                    ]
            with column:
                if action_button(_CHECK.get(lang, _CHECK["en"]), key=f"{key}_check", required=True):
                    st.session_state[key] = selected
                if st.session_state.get(key) == selected:
                    if selected == correct:
                        st.success(item["success"])
                    else:
                        st.error(item["error"])
                else:
                    st.session_state.pop(key, None)
