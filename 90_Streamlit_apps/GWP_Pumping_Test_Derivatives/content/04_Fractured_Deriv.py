"""Fractured aquifers, PV Leitfaden §§2.5.5 and 2.6.5.

1. Reading, figure keys and plotting
2. Network experiment with well and lateral boundaries
3. Reconstructions of guide Figs. 16–18
4. Teaching sequence and iNUX assessments
"""
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

from lesson_ui import physical_log_slider, topic_tabs
from fracture_plots import response_figure
from applied_derivative_utils import conceptual_model_response, theis_response
from fractured_aquifer import NETWORK, network_response
from fracture_assessments import render_assessment
from fracture_diagrams import network_diagram, exchange_diagram, well_boundary_diagram
from fracture_text import ASSETS, labels_for, read_lesson
from vertical_fracture_lesson import render as render_vertical

# 1. Only labels change with the language. Keep the model options in English.
LANG = st.session_state.get("language", "en")
tr = labels_for(LANG)
# Streamlit keeps the displayed selection label for keyed choice widgets.
# Re-send the same canonical values when their translated labels change.
if st.session_state.get("fracture_choice_language") != LANG:
    choice_keys = ("fa_bound", "fa_pos", "fa_reference", "fa_values0", "fa_values1", "fa_values2",
                   "fa_blocks", "fa_loc", "fa_series", "fa_deriv")
    question_keys = tuple(key for key in st.session_state if key.startswith("fa_") and key.endswith("_choice"))
    for choice_key in choice_keys + question_keys:
        if choice_key in st.session_state:
            st.session_state[choice_key] = st.session_state[choice_key]
    st.session_state["fracture_choice_language"] = LANG
# Keep each investigation's settings when switching to another topic.
for _key in list(st.session_state):
    if _key.startswith(("fa_", "vf_")) and not _key.endswith("_check"):
        st.session_state[_key] = st.session_state[_key]


def _help(name):
    return read_lesson("parameter_help", LANG, name)


def _reference_label(label):
    return {"Theis · fracture storage": "Theis (S_fr)",
            "Theis · total storage": "Theis (S_fr + S_m)",
            "Network · no boundary": tr("Unbounded")}.get(label, tr(label))


def _case_label(label):
    if label.startswith("Skin "):
        return "s_f = " + label[5:]
    return tr(label)


def _reading(block, group="explore"):
    return read_lesson("network_" + group, LANG, block)


def _value(number):
    """Format numbers for inline maths. Show the selected series in plot order."""
    if isinstance(number, (list, tuple)):
        return r",\;".join(_value(v) for v in number) or r"\text{—}"
    if np.isinf(number):
        return r"\infty"
    mantissa, _, exponent = f"{number:.4g}".partition("e")
    if exponent and mantissa == "1":
        return rf"10^{{{int(exponent)}}}"
    return mantissa + (rf"\times10^{{{int(exponent)}}}" if exponent else "")


def _network_key(*, Q, thick, size, K, ssf, km, ssm, f_skin, r, rw, rc, skin,
                 pumping=False, sphere=True, distance=None, boundary="No boundary"):
    """Match the schematic to the live controls. Only one guide input varies at a time."""
    fig = network_diagram(sphere=sphere, finite=bool(rw), pumping=pumping)
    st.pyplot(fig)
    plt.close(fig)
    st.caption(_reading("key"))
    left, right = st.columns((.45, .55))
    well = [
        f"**{tr('Hydraulic setup')}**",
        rf"{tr('Pumping rate')} $Q={_value(1000*Q)}$ L/s",
        rf"{tr('Thickness')} $b={_value(thick)}$ m",
    ]
    if not pumping:
        well.append(rf"{tr('Observation distance')} $r={_value(r)}$ m")
    if rw:
        well.extend([rf"{tr('Screen radius')} $r_w={_value(rw)}$ m",
                     rf"{tr('Casing radius')} $r_c={_value(rc)}$ m",
                     rf"{tr('Well skin')} $S_F={_value(skin)}$"])
    else:
        well.append(tr("Line source"))
    if distance is not None:
        well.append(rf"{tr(boundary)} $D={_value(distance)}$ m")
    left.markdown("  \n".join(well))
    right.markdown("  \n".join([
        f"**{tr('Fractures')}**",
        rf"{tr('Conductivity')} $K={_value(K)}$ m/s",
        rf"{tr('Specific storage')} $S_{{s,f}}={_value(ssf)}$ m⁻¹",
        rf"{tr('Fracture skin')} $s_f={_value(f_skin)}$",
        f"**{tr('Matrix')} · {tr('Spheres' if sphere else 'Slabs')}**",
        rf"{tr('Block dimension')} $2a={_value(size)}$ m",
        rf"{tr('Conductivity')} $K_m={_value(km)}$ m/s",
        rf"{tr('Specific storage')} $S_{{s,m}}={_value(ssm)}$ m⁻¹",
    ]))
    matrix_storage = (thick * np.atleast_1d(ssm)).tolist()
    tau = ((size / 2.)**2 * np.atleast_1d(ssm) / np.atleast_1d(km)).tolist()
    st.markdown(rf"$T=Kb={_value(K*thick)}$ m²/s  ·  $S_{{\rm fr}}=b S_{{s,f}}={_value(ssf*thick)}$"
                + "  \n"
                + rf"$S_m=b S_{{s,m}}={_value(matrix_storage)}$"
                + ("  \n" if len(tau) > 1 else "  ·  ")
                + rf"$\tau=a^2 S_{{s,m}}/K_m={_value(tau)}$ s")
    st.markdown(_help("derived"))


def _network_plot(times, curves, plateau, *, paired=False, semilog=False,
                  show_drawdown=True, show_derivative=True):
    """Use the same combined diagnostic plot for single cases and parameter studies."""
    fig = response_figure(times, curves, plateau, lang=LANG, study=paired, semilog=semilog,
                          show_drawdown=show_drawdown, show_derivative=show_derivative)
    st.pyplot(fig)
    plt.close(fig)


# 2. Fracture network experiment. Convert specific storage to storativity once.
@st.fragment
def _experiment():
    diagram = st.expander("**" + tr("Model diagram and parameters") + "**")
    system, well, display = st.columns(3, gap="medium")
    with system.expander(":red[**" + tr("Aquifer and matrix") + "**]", expanded=True):
        thick = st.number_input(tr("Thickness") + " $b$ [m]", .1, 500., 10., .1, key="fa_b", help=_help("b"))
        K = physical_log_slider(tr("Conductivity") + " $K$ [m/s]", 1e-6, 1e-1, 1e-2,
                                key="fa_kf_value", help=_help("K"))
        ssf = physical_log_slider(tr("Specific storage") + " $S_{s,f}$ [1/m]", 1e-9, 1e-3, 1e-6,
                                  key="fa_ssf_value", help=_help("ssf"))
        sphere = st.radio(tr("Matrix blocks"), ["Spheres", "Slabs"], format_func=tr,
                          key="fa_blocks", horizontal=True, help=_help("blocks")) == "Spheres"
        size = st.number_input(tr("Block dimension") + " $2a$ [m]", .01, 50., .5, .01, key="fa_size", help=_help("size"))
        f_skin = st.select_slider(tr("Fracture skin") + " $s_f$ [–]", [0., .1, 1., 10., 100., 1000.],
                                  value=10., key="fa_sf", help=_help("f_skin"))
        km = physical_log_slider(tr("Matrix conductivity") + " $K_m$ [m/s]", 1e-9, 1e-3, 1e-5,
                                 key="fa_km_value", help=_help("km"))
        ssm = physical_log_slider(tr("Specific storage") + " $S_{s,m}$ [1/m]", 1e-6, 1e-1, 1e-2,
                                  key="fa_ssm_value", help=_help("ssm"))
    # Create containers in visual order, but read the location before setting well controls.
    well_controls = well.expander(":red[**" + tr("Pumping well and boundaries") + "**]", expanded=True)
    display_controls = display.expander(":red[**" + tr("Observation and plot") + "**]", expanded=True)
    with display_controls:
        pumping = st.radio(tr("Location"), ["Observation well", "Pumping well"], format_func=tr,
                            key="fa_loc", help=_help("location")) == "Pumping well"
        if not pumping:
            r = st.number_input(tr("Observation distance") + " $r$ [m]", .01, 1e4, 10., 1., key="fa_r", help=_help("r"))
    with well_controls:
        Q = st.number_input(tr("Pumping rate") + " $Q$ [L/s]", .01, 100., 2., .1, key="fa_Q", help=_help("Q")) / 1000
        boundary = st.selectbox(tr("Outer boundary"), ["No boundary", "No-flow boundary",
                               "Specified-head boundary"], format_func=tr, key="fa_bound", help=_help("boundary"))
        distance = None
        if boundary != "No boundary":
            distance = st.number_input(tr("Perpendicular distance from pump to boundary") + " $D$ [m]",
                                       .01, 1e6, 100., 1., key="fa_dist", help=_help("D"))
        if pumping:
            st.session_state["fa_finite"] = True
        finite = st.toggle(tr("Finite pumping well"), True, key="fa_finite", disabled=pumping, help=_help("finite"))
        rw = rc = skin = 0.
        if finite:
            rw = st.number_input(tr("Screen radius") + " $r_w$ [m]", .005, 5., .1, .01, format="%.3f", key="fa_rw", help=_help("rw"))
            rc = st.number_input(tr("Casing radius") + " $r_c$ [m]", 0., 5., .1, .01, format="%.3f", key="fa_rc", help=_help("rc"))
            if pumping or rc > 0:
                skin = st.number_input(tr("Well skin") + " $S_F$ [–]", 0., 100., 0., .5, key="fa_sw", help=_help("well_skin"))
            if pumping:
                r = rw
    with display_controls:
        position = "At pumping well" if pumping else "Between pumping well and boundary"
        if not pumping and boundary != "No boundary":
            position = st.selectbox(tr("Observer position"), [position, "Away from boundary", "Parallel to boundary"],
                                    format_func=tr, key="fa_pos", help=_help("position"))
        reference = st.selectbox(tr("Compare with"), ["Theis · fracture storage", "Theis · total storage",
                                "Network · no boundary", "None"], format_func=_reference_label,
                                index=0 if "fa_reference" in st.session_state else (2 if boundary != "No boundary" else 0),
                                key="fa_reference", help=_help("reference"))
        semilog = st.toggle(tr("Linear vertical axis"), key="fa_semi", help=_help("semilog"))
        latest = st.select_slider(tr("End time") + " [s]", [1e4, 1e5, 1e6, 1e7, 1e8],
                                  value=1e5, format_func=lambda n: f"{n:.0e}", key="fa_end", help=_help("end"))
        show_s = st.toggle(tr("Drawdown"), True, key="fa_show_s", help=_help("show_s"))
        show_d = st.toggle(tr("Derivative"), True, key="fa_show_d", help=_help("show_d"))
    with diagram:
        _network_key(Q=Q, thick=thick, size=size, K=K, ssf=ssf, km=km, ssm=ssm, f_skin=f_skin,
                     r=r, rw=rw, rc=rc, skin=skin, pumping=pumping, sphere=sphere,
                     distance=distance, boundary=boundary)
    T, S_fr, S_m = K * thick, ssf * thick, ssm * thick
    tau = (size / 2.)**2 * ssm / km
    params = dict(T=T, S_fr=S_fr, S_m=S_m, tau=tau, f_skin=f_skin, sphere=sphere)
    inner = "None"
    if pumping:
        params.update(rc=rc, skin=skin)
        if rc:
            inner = "Wellbore storage + skin" if skin else "Wellbore storage"
        elif skin:
            inner = "Skin"
    elif finite:
        params.update(rw_src=rw, rc_src=rc, skin_src=skin)
    if boundary != "No boundary":
        params["D"] = distance
    if km >= K or S_fr >= S_m or S_m > 1:
        st.warning(tr("Check the contrasts. The model assumes conductive fractures and less conductive blocks with greater storage in a confined aquifer."))
    t = np.geomspace(1e-3, latest, 331)
    d0 = Q / (4 * np.pi * T)
    def model(condition):
        return conceptual_model_response(NETWORK, condition, t, Q, r, params,
                                         observation_position=position, inner_effects=inner)
    try:
        s, d = model(boundary)
    except ValueError as exc:
        st.error(tr(str(exc)))
        return
    curves = [("Network" if boundary == "No boundary" else boundary, s, d)]
    if reference.startswith("Theis"):
        store = S_fr if "fracture" in reference else S_fr + S_m
        curves.append(("Theis", *theis_response(t, Q, T, store, r)))
    elif reference != "None":
        curves.append(("Unbounded", *model("No boundary")))
    if not show_s and not show_d:
        st.info(tr("Select drawdown or derivative to display."))
        return
    _network_plot(t, curves, d0, semilog=semilog, show_drawdown=show_s, show_derivative=show_d)
    st.caption(rf"$T={_value(T)}$ m²/s  ·  $S_{{\rm fr}}={_value(S_fr)}$  ·  $S_m={_value(S_m)}$"
               rf"  ·  $\tau={_value(tau)}$ s  ·  $r={_value(r)}$ m  ·  {tr(boundary)}")
    if max(s.max(), d.max()) < d0*1e-5:
        st.warning(tr("The signal is below the plotting range. Extend the test or reduce the observation distance."))
    with st.expander("**" + tr("Explore and interpret") + "**"):
        st.markdown(_reading("prompt"))
        st.caption(_reading("comparison") + rf"  $d_\infty={_value(d0)}$ m. "
                   + _reading("ratio").format(time=rf"$10^{{{int(np.log10(latest))}}}$", ratio=f"{d[-1]/d0:.3g}"))
        if reference.startswith("Theis"):
            st.caption(_reading("theis"))
        elif reference != "None" and boundary == "No boundary":
            st.caption(tr("Both curves coincide because no outer boundary is active."))
        if boundary != "No boundary":
            st.markdown(_reading("boundary_note"))


# 3. Guide series. Cache the original parameter curves across UI changes.
@st.cache_data(show_spinner=False, max_entries=40)
def _guide_response(f_skin, ssm, km, well_skin):
    # 40 samples per decade and 16 padding points give a half-window of 0.4.
    t = 10. ** (np.arange(-136, 217) / 40.)
    s, d = network_response(t, .002, .1, 1e-5, 10.*ssm, .25**2*ssm/km, f_skin,
                            10., rw=.1, rc=.1, skin=well_skin)
    return t[16:-16], s[16:-16], d[16:-16], (s[32:]-s[:-32])/(.8*np.log(10.))


@st.fragment
def _examples():
    diagram = st.expander("**" + tr("Model diagram and parameters") + "**")
    with st.expander(":red[**" + tr("Example and comparison") + "**]", expanded=True):
        topics = ("Fracture skin", "Matrix storage", "Matrix conductivity")
        idx = topics.index(st.radio(tr("Vary one property"), topics, format_func=tr,
                                    horizontal=True, key="fa_series", help=_help("series")))
        number = 16 + idx
        a, b = st.columns(2)
        window = a.radio(tr("Derivative"), ["Model", "±0.40 decades"], format_func=tr,
                         horizontal=True, key="fa_deriv", help=_help("derivative_window"))
        skin = b.radio(tr("Well skin") + " $S_F$ [–]", [0, 10], horizontal=True,
                       key="fa_wskin", help=_help("guide_skin"))
        values = ([0., 1., 10., 100., 1000., np.inf], [.1, .01, .001, .0001], [1e-3, 1e-4, 1e-5, 1e-6])[idx]
        labels = [("Sealed" if np.isinf(v) else (f"Skin {v:g}", f"{v:g} m⁻¹", f"{v:g} m/s")[idx])
                  for v in values]
        selected = st.multiselect(tr("Cases to compare"), labels,
                                   default=None if f"fa_values{idx}" in st.session_state else labels,
                                   format_func=_case_label, key=f"fa_values{idx}", help=_help("cases"))
    if not selected:
        st.info(tr("Select at least one case."))
        return
    controls = [10., .01, 1e-5]
    controls[idx] = [v for v, name in zip(values, labels) if name in selected]
    with diagram:
        _network_key(Q=.002, thick=10., size=.5, K=.01, ssf=1e-6, km=controls[2], ssm=controls[1],
                     f_skin=controls[0], r=10., rw=.1, rc=.1, skin=skin)
    curves = []
    for value, name in zip(values, labels):
        if name in selected:
            controls[idx] = value
            t, s, d, smoothed = _guide_response(*controls, float(skin))
            curves.append((name.replace("Skin ", "$s_f$ = "), s, d if window == "Model" else smoothed))
    curves.append(("Theis", *theis_response(t, .002, .1, 1e-5, 10.)))
    _network_plot(t, curves, .002/(.4*np.pi), paired=True)
    st.caption(tr("Solid lines: drawdown. Dashed lines: derivative. Colours distinguish parameter values."))
    st.caption(_reading("reference"))
    with st.expander("**" + tr("Explore and interpret") + "**"):
        st.markdown(_reading(f"question{number}"))
        st.markdown(_reading(f"answer{number}"))
    with st.expander("**" + tr("Source assumptions and numerical conventions") + "**"):
        st.markdown(_reading("guide", "model"))


# 4. Orientation, introduction, theory, investigation and assessment
def _assessment(stage, label):
    with st.expander(":red[**🧠 " + tr(label) + "**]"):
        render_assessment(stage, LANG)


st.header(tr("Understanding :red[**drawdown derivatives**] in :red[**fractured aquifers**]"), divider="red")
st.markdown(_reading("orientation", "start"))
st.subheader(tr("Introduction"), divider="red")
st.markdown(_reading("intro", "start"))
_assessment("initial", "Initial assessment")

st.subheader(tr("Underlying theory") + " · :red[" + tr("Matrix exchange and flow geometry") + "]", divider="red")
st.markdown(_reading("principles", "start"))
with st.expander("**" + tr("Network equations and assumptions") + "**"):
    fig = exchange_diagram()
    st.pyplot(fig)
    plt.close(fig)
    st.caption(_reading("exchange_caption", "start"))
    st.markdown(_reading("equations", "model"))
with st.expander("**" + tr("Well effects and outer boundaries") + "**"):
    fig = well_boundary_diagram()
    st.pyplot(fig)
    plt.close(fig)
    st.caption(_reading("boundary_caption", "start"))
    st.markdown(_reading("boundaries", "model"))
st.markdown(_reading("progress", "start"))
_assessment("progress", "Progress assessment")

st.subheader(tr("Investigate drawdown and its derivative"), divider="red")
topics = ["Fracture network", "Guide examples", "Vertical fracture", "Vertical fracture study"]
topic_names = ["Single network curve", "Network parameter study", "Single vertical-fracture curve", "Vertical-fracture parameter study"]
topic = topic_tabs(tr("Fractured aquifers"), topics, key="_fa_topic", color="red",
                   default=st.session_state.get("fracture_topic", topics[0]),
                   format_func=lambda name: f"{topics.index(name)+1:02}  {tr(topic_names[topics.index(name)])}")
st.session_state["fracture_topic"] = topic
if topic == topics[0]:
    _experiment()
elif topic == topics[1]:
    _examples()
else:
    render_vertical(study=topic == topics[3])

st.markdown(_reading("application", "start"))
st.divider()
st.markdown(_reading("closing", "start"))
_assessment("final", "Final assessment")
with st.expander("**" + tr("Sources and attribution") + "**"):
    st.markdown(read_lesson("network_sources", LANG))
st.divider()
left, centre, right = st.columns((4, 1, 1))
left.markdown("Thomas Reimann · The Groundwater Project & TU Dresden  \n"
              + tr("Fractured aquifers") + " · Hekel et al. (2027)")
centre.image(str(ASSETS / "images" / "gw_logo_horiz-mini.png"))
right.image(str(ASSETS / "images" / "CC_BY-SA_icon.png"))
