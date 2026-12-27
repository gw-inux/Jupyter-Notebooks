"""Single-fracture investigation, after the PV Leitfaden §2.6.5.

1. Schematic and live parameter list
2. Single curve and one-parameter study (same uniform-flux solution)
"""

import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

from applied_derivative_utils import theis_response
from fracture_diagrams import vertical_diagram
from fracture_text import labels_for, read_lesson
from fracture_plots import response_figure
from lesson_ui import physical_log_slider, topic_tabs
from vertical_boundary import vertical_boundary_response, boundary_plan


_CASES = ("Pumping well", "Observer A", "Observer B", "Own geometry")
_RATIOS = (0.2, 1.1, 1.5, 5.0)
def _schematic(common, local, example, case, Q, T, S, b, rw, lengths, radii, angle, ref_radius):
    """Tie both views to the exact values used in the response calculations."""
    custom = case == "Own geometry"
    fig = (vertical_diagram(angle=angle, ratio=radii[0] / lengths[0])
           if custom else vertical_diagram())
    st.pyplot(fig)
    plt.close(fig)
    positions = example("custom_axis" if custom else "axes")
    st.caption(example("schematic") + " " + positions)

    left, right = st.columns(2)
    left.markdown("  \n".join([
        f"**{common('Hydraulic setup')}**",
        f"{common('Pumping rate')} $Q = {Q * 1000:g}$ L/s",
        f"{common('Thickness')} $b = {b:g}$ m",
        f"{common('Conductivity')} $K = {T / b:g}$ m/s",
        f"{local('Transmissivity')} $T = Kb = {T:g}$ m²/s",
        f"{local('Storativity')} $S = {S:g}$ [–]",
    ]))
    marker = ("W", "A", "B", "O")[_CASES.index(case)]
    lengths_text = r",\;".join(f"{value:g}" for value in lengths) or r"\text{—}"
    radii_text = r",\;".join(f"{value:g}" for value in radii)
    angle_text = "" if angle is None else rf" · $\theta={angle:g}^\circ$"
    right.markdown("  \n".join([
        f"**{common('Vertical fracture')} · {marker}**",
        f"{local('Well radius')} $r_w = {rw:g}$ m",
        f"{local('Half-length')} $L' = {lengths_text}$ m",
        f"{local('Distance')} $r = {radii_text}$ m{angle_text}",
        f"{local('Theis reference')} $r = {ref_radius:g}$ m",
    ]))


# 2. A single response and a separate one-parameter study use the same solver.
@st.fragment
def render(study=None):
    """Render one fracture response or a one-parameter study with the same solver."""
    lang = st.session_state.get("language", "en")
    common = labels_for(lang)
    local = labels_for(lang, "vertical_fracture_ui")
    if study is None:
        modes = ["Single vertical-fracture curve", "Vertical-fracture parameter study"]
        study = topic_tabs(common("Vertical fracture"), modes, key="vf_inner_topic", color="orange", format_func=common) == modes[1]
    prefix = "vf_study" if study else "vf"

    def key(name):
        return prefix + "_" + name

    def example(block):
        return read_lesson("vertical_examples", lang, block)

    def help_text(name):
        return read_lesson("parameter_help", lang, name)

    for name in list(st.session_state):
        if name.startswith("vf_") and name != "vf_inner_topic":
            st.session_state[name] = st.session_state[name]

    geometry = st.expander("**" + common("Model diagram and parameters") + "**")
    c1, c2, c3 = st.columns(3, gap="medium")
    hydraulic = c1.expander(":red[**" + common("Aquifer and fracture") + "**]", expanded=True)
    observation = c2.expander(":red[**" + common("Observation geometry") + "**]", expanded=True)
    display = c3.expander(":red[**" + common("Comparison and plot") + "**]", expanded=True)
    with hydraulic:
        Q = st.number_input(common("Pumping rate") + " $Q$ [L/s]", .01, 100., 2., .1, key=key("Q"), help=help_text("Q")) / 1000
        T = physical_log_slider(local("Transmissivity") + " $T$ [m²/s]", 1e-5, 1., 1e-2,
                                key=key("T_value"), help=help_text("vf_T"))
        S = physical_log_slider(local("Storativity") + " $S$ [–]", 1e-6, 10. ** -.3, 1e-3,
                                key=key("S_value"), help=help_text("vf_S"))
        b = st.number_input(common("Thickness") + " $b$ [m]", .1, 500., 10., .1, key=key("b"), help=help_text("vf_b"))
        L = st.number_input(local("Half-length") + " L′ [m]", .1, 100., 5., .1, key=key("L"), disabled=study and st.session_state.get(key("vary"), "Fracture half-length") == "Fracture half-length", help=help_text("vf_length"))
    with observation:
        case = st.radio(local("Measurement position"), _CASES, key=key("case"), help=help_text("vf_location"),
                        format_func=lambda value: common(value) if value == _CASES[0] else local(value))
        if case == "Pumping well":
            r, angle = 0., None
            rw = st.number_input(local("Theis reference") + " $r_w$ [m]", .005, 5., .1, .01,
                                 format="%.3f", key=key("rw"), help=help_text("vf_rw"))
            ref_radius = rw
        else:
            r = st.number_input(local("Distance") + " $r$ [m]", .1, 500., 5.5, .1,
                                key=key("r"), disabled=study and st.session_state.get(key("vary")) == "Observation distance", help=help_text("vf_r"))
            angle = 0 if case == "Observer A" else 90
            if case == "Own geometry":
                angle = st.slider(local("Angle") + " θ [°]", 0, 90, 0, 1, key=key("angle"), disabled=study and st.session_state.get(key("vary")) == "Angle", help=help_text("angle"))
            rw, ref_radius = .1, r
        vary = "Fracture half-length"
        values = [L]
        if study:
            options = ["Fracture half-length"]
            if case != "Pumping well":
                options.append("Observation distance")
            if case == "Own geometry":
                options.append("Angle")
            # A hidden study option must not survive as an invalid selection.
            if st.session_state.get(key("vary"), options[0]) not in options:
                st.session_state[key("vary")] = options[0]
            vary = st.selectbox(common("Vary one property"), options, key=key("vary"),
                                format_func=lambda name: local(name) if name != "Observation distance" else common(name),
                                help=help_text("vf_vary"))
            if vary == "Fracture half-length":
                values = st.multiselect(local("Fracture half-length") + " L′ [m]", [.5, 5., 50.],
                                        default=[.5, 5., 50.], key=key("lengths"), help=help_text("lengths"))
            elif vary == "Observation distance":
                values = st.multiselect("r/L′", _RATIOS, default=list(_RATIOS),
                                        key=key("ratios"), help=help_text("vf_ratios"))
            else:
                values = st.multiselect(local("Angle") + " θ [°]", [0, 30, 60, 90], default=[0, 30, 60, 90],
                                        key=key("angles"), help=help_text("angle"))
        boundary = st.selectbox(common("Outer boundary"), ["No boundary", "No-flow boundary", "Specified-head boundary"],
                                key=key("boundary"), format_func=common, help=help_text("vf_boundary"))
        sign = {"No boundary": 0, "No-flow boundary": 1, "Specified-head boundary": -1}[boundary]
        distance, normal_angle = None, 0.
        if sign:
            distance = st.number_input(common("Boundary distance") + " $D$ [m]", .01, 1e6, 100., 1.,
                                       key=key("distance"), help=help_text("vf_D"))
            normal_angle = st.slider(common("Boundary normal from fracture strike") + " α [°]", 0., 360., 0., 1.,
                                      key=key("normal"), help=help_text("vf_normal"))
    with display:
        compare = st.toggle(local("Theis reference"), True, key=key("reference"), help=help_text("vf_reference"))
        if study and vary == "Observation distance":
            ratio_ref = st.selectbox(local("Theis reference") + " r/L′", _RATIOS, index=3,
                                    key=key("ratio"), help=help_text("ratio"))
            ref_radius = ratio_ref * L
        semilog = st.toggle(common("Linear vertical axis"), key=key("semi"), help=help_text("semilog"))
        latest = st.select_slider(common("End time") + " [s]", [1e4, 1e5, 1e6, 1e7, 1e8], value=1e5,
                                  key=key("end"), format_func=lambda n: f"{n:.0e}", help=help_text("end"))
        show_s = st.toggle(common("Drawdown"), True, key=key("show_s"), help=help_text("show_s"))
        show_d = st.toggle(common("Derivative"), True, key=key("show_d"), help=help_text("show_d"))
    if not values:
        st.info(common("Select at least one case."))
        return
    t = np.geomspace(1e-4, latest, 361)
    curves, lengths, radii = [], [], []
    marker = ("W", "A", "B", "O")[_CASES.index(case)]
    for value in values:
        length = value if study and vary == "Fracture half-length" else L
        radius = value * L if study and vary == "Observation distance" else r
        azimuth = value if study and vary == "Angle" else angle
        try:
            pair = vertical_boundary_response(t, Q, T, S, length, radius, azimuth or 0.,
                                             image_sign=sign, distance=distance, normal_angle=normal_angle)
        except ValueError as exc:
            st.error(common(str(exc)))
            return
        label = (f"L′ = {length:g} m" if vary == "Fracture half-length" else
                 f"r/L′ = {value:g}" if vary == "Observation distance" else f"θ = {value:g}°") if study else marker
        curves.append((label, *pair))
        lengths.append(length)
        radii.append(radius)
    if compare:
        curves.append((f"Theis (unbounded), r = {ref_radius:g} m", *theis_response(t, Q, T, S, ref_radius)))
    if not show_s and not show_d:
        st.info(common("Select drawdown or derivative to display."))
        return
    title = local(("W · Pumping well at the fracture midpoint", "A · Along the fracture",
                   "B · Normal to the fracture", "O · Observation well and radial-flow reference")[_CASES.index(case)])
    fig = response_figure(t, curves, Q/(4*np.pi*T), lang=lang, study=study, semilog=semilog,
                          title=title.replace(" · ", ": "), show_drawdown=show_s, show_derivative=show_d)
    st.pyplot(fig)
    plt.close(fig)
    st.caption(read_lesson("vertical_examples", lang, "study_note" if study else "single_note"))
    if sign:
        st.caption(help_text("vf_boundary_note"))
    with geometry:
        _schematic(common, local, example, case, Q, T, S, b, rw,
                   sorted(set(lengths)), sorted(set(radii)),
                   values[0] if study and vary == "Angle" else angle, ref_radius)
        st.caption(example("geometry_note"))
        if study and vary == "Angle":
            st.caption("θ = " + ", ".join(str(v) + "°" for v in values))
        if sign:
            fig = boundary_plan(lengths[0], radii[0], values[0] if study and vary == "Angle" else (angle or 0.), distance, normal_angle)
            st.pyplot(fig)
            plt.close(fig)
            st.caption(help_text("vf_plan"))
        st.markdown(help_text("vf_assumptions"))
    with st.expander("**" + common("Explore and interpret") + "**"):
        st.markdown(read_lesson("vertical_intro", lang))
        if study and case == "Pumping well":
            st.markdown(example("well"))
        elif study and vary == "Observation distance":
            st.markdown(example("observer"))
        note = "well_note" if case == "Pumping well" else "along_note" if case == "Observer A" else "normal_note" if case == "Observer B" else "on_note" if angle == 0 and r <= L else "off_note"
        if study and case == "Own geometry":
            note = "custom"
        st.markdown(example(note))
        st.markdown(example("interpretation"))
    with st.expander("**" + local("Flow geometry, equations and assumptions") + "**"):
        st.markdown(read_lesson("vertical_extensions", lang))
        st.markdown(read_lesson("vertical_theory", lang))
        st.caption(example("source"))
