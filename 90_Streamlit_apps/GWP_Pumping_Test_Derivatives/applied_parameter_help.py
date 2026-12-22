"""Parameter definitions shared by the measured-data widgets."""
import streamlit as st
from fracture_text import ASSETS, read_lesson

LOG_KEYS = {
    'applied_fr_Sfr':'S_fr', 'applied_fr_Sm':'S_m', 'applied_vf_S':'S',
    'applied_manual_logS':'S', 'applied_manual_logB':'B',
    'applied_manual_logSa':'S_a', 'applied_manual_logSy':'S_y',
    'applied_manual_logbeta':'beta', 'applied_manual_logrc':'rc',
}


def parameter_help(name):
    return read_lesson('applied_help', st.session_state.get('language','en'), name, directory=ASSETS/'md')


def log_parameter_help(key):
    name = 'T' if key.startswith('applied_manual_logT') else LOG_KEYS[key]
    return parameter_help(name) + '\n\n' + parameter_help('log_scale')
