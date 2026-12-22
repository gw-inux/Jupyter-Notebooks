"""Original parameter schematics after Hekel et al. (2027), Figs. 15, 27 and 28.

Drawn in the application, under CC BY-SA 4.0. All dimensions except the
custom azimuth are schematic. The accompanying tables supply the exact values.
The hydraulic-head lines illustrate drawdown, not a computed flow field.
"""

from math import cos, radians, sin

import numpy as np
from matplotlib.figure import Figure
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Rectangle

_INK = "#142e43"
_HEAD = "#1a638f"
_FLOW = "#036861"
_ROCK = "#9c471b"
_GRAY = "#dce3e9"
_BLUE = "#2653a0"
_WHITE = "#ffffff"


# 1. Drawing helpers. Coordinates are in hundredths of an inch, y downwards.
def _canvas(width, height):
    fig = Figure(figsize=(width / 100, height / 100), facecolor=_WHITE)
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, width), ylim=(height, 0))
    ax.set_axis_off()
    return fig, ax


def _label(ax, x, y, symbol, color=_INK, *, align="center", box=False):
    bbox = dict(facecolor=_WHITE, edgecolor="none", pad=1.6) if box else None
    ax.text(x, y, f"${symbol}$", ha=align, va="center", color=color, size=18,
            bbox=bbox, math_fontfamily="dejavusans", zorder=10)


def _line(ax, x1, y1, x2, y2, color=_INK, width=1.5, **kwargs):
    ax.plot((x1, x2), (y1, y2), color=color, lw=width, solid_capstyle="butt", **kwargs)


def _arrow(ax, start, end, color=_INK, *, both=False, scale=12):
    style = "<|-|>" if both else "-|>"
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle=style, mutation_scale=scale,
                                shrinkA=0, shrinkB=0, lw=1.35, color=color, zorder=6))


def _span(ax, x1, x2, y, symbol, color=_INK):
    """Horizontal dimension line below a well pair or a fracture half."""
    for x in (x1, x2):
        _line(ax, x, y - 26, x, y, color, 1.7)
    _line(ax, x1, y, x2, y, color, 1.7)
    _label(ax, (x1 + x2) / 2, y - 17, symbol, color)


# 2. Shared confined-aquifer section and well symbols.
def _section(ax, width, top, base, pump, obs, *, finite=True, network=True):
    # An upper confining bed, a continuous basal aquiclude and a drawdown cone.
    ground = 77
    initial = 104
    level = top - 25
    ax.add_patch(Rectangle((10, ground), width - 20, top - ground, fc=_GRAY, ec="none"))
    _line(ax, 10, ground, width - 10, ground, width=2)
    for x in range(19, width - 8, 24):
        _line(ax, x, base, x - 8, base + 19, width=1.65)
    _line(ax, 10, base, width - 10, base, width=2.3, zorder=5)

    x = np.linspace(10, width - 10, 401)
    radius = 33 if finite else 0
    dist = np.maximum(abs(x - pump) - radius, 0)
    head = initial + (level - initial) * np.exp(-dist / (0.25 * width))
    ax.plot(x, head, color=_HEAD, lw=1.8)
    _line(ax, 10, initial, width - 10, initial, _HEAD, 1.35, ls=(0, (7, 5)))
    xs = pump - 0.132 * width
    _arrow(ax, (xs, initial + 2), (xs, np.interp(xs, x, head) - 2), _HEAD, both=True)
    _label(ax, xs - 14, (initial + np.interp(xs, x, head)) / 2 - 4, "s(t)", _HEAD, align="right")

    if obs is not None:
        _well(ax, obs, 12, top, base, np.interp(obs, x, head))
        _label(ax, obs, 26, r"\mathrm{O}" if network else r"\mathrm{A}")
    _label(ax, pump, 20, r"\mathrm{W}")
    if finite:
        _well(ax, pump, radius, top, base, level)
        _line(ax, pump - radius, initial, pump + radius, initial, _HEAD, 1.15,
              ls=(0, (6, 4)), zorder=4)
        ax.plot([pump - 15] * 2, [initial - 6, level - 6], marker="v", ms=8,
                color=_HEAD, ls="none", zorder=5)
        _line(ax, pump, 41, pump, base, "#5e7691", 1.2, ls=(0, (4, 3)), zorder=5)
        _arrow(ax, (pump - radius, 58), (pump, 58), scale=11)
        _label(ax, pump - radius - 14, 53, "r_c" if network else "r_w", align="right")
        if network:
            _arrow(ax, (pump - radius, top + 23), (pump, top + 23), scale=11)
            _label(ax, pump - radius - 15, top + 20, "r_w", align="right", box=True)
            _arrow(ax, (pump - 85, top + 92), (pump - radius, top + 92))
            _label(ax, pump - 96, top + 92, "S_F", align="right", box=True)
    else:
        _line(ax, pump, 41, pump, base, width=2.8)
    pipe = pump + (15 if finite else 0)
    _line(ax, pipe, level + 9, pipe, 37, width=2, zorder=6)
    _arrow(ax, (pipe, 37), (pump + 89, 37))
    _label(ax, pump + 99, 37, "Q", align="left")
    _arrow(ax, (34, top + 2), (34, base - 2), both=True)
    _label(ax, 48, (top + base) / 2, "b", align="left", box=True)


def _well(ax, x, radius, top, base, level):
    ax.add_patch(Rectangle((x - radius, 41), 2 * radius, base - 41,
                           fc=_WHITE, ec="none", zorder=3))
    for k in (-1, 1):
        _line(ax, x + k * radius, 41, x + k * radius, base, width=1.95, zorder=5)
    for y in range(top, base, 9):
        _line(ax, x - radius, y, x + radius, y, "#718897", 1, zorder=4)
    _line(ax, x - radius, level, x + radius, level, _HEAD, 1.7, zorder=4)


# 3. Fracture network. Equivalent block dimension 2a is local, not spacing
# inferred from the number of blocks in the sketch.
def network_diagram(*, sphere=True, finite=True, pumping=False):
    """Return a section through connected fractures and low-permeability blocks."""
    fig, ax = _canvas(1000, 493 if not pumping else 451)
    top, base = 205, 417
    ax.add_patch(Rectangle((10, top), 980, base - top, fc="#91c5da", ec="none"))
    for y in range(top, base, 53):
        for x in range(10, 990, 49 if sphere else 980):
            block = Rectangle((x + 3.5, y + 3.5), 42 if sphere else 973, 46,
                              fc="#fdfcf8", ec="#4685a6", lw=0.85)
            ax.add_patch(block)
    _section(ax, 1000, top, base, 500, None if pumping else 780, finite=finite)

    # Matrix, interface and connected-pathway labels point to distinct features.
    if sphere:
        ax.add_patch(Circle((230.5, top + 26.5), 21, facecolor="#f9e4cd",
                            edgecolor=_ROCK, lw=1.15))
    else:
        ax.add_patch(Rectangle((188, top + 3.5), 85, 46, fc="#f9e4cd", ec="none"))
    _arrow(ax, (230.5, top + (6 if sphere else 4)), (230.5, top + (47 if sphere else 49)),
           _ROCK, both=True, scale=10)
    _label(ax, 176, top + 26.5, "2a", _ROCK, box=True)
    _label(ax, 146, 337, r"K,\ S_{s,f}", _FLOW, box=True)
    _arrow(ax, (197, 337), (255, 311), _FLOW)
    _label(ax, 873, 337, r"K_m,\ S_{s,m}", _ROCK, box=True)
    _arrow(ax, (869, 355), (867, 388), _ROCK)
    _label(ax, 619, 230, "s_f", _ROCK, box=True)
    _arrow(ax, (642, 230), (676, 254), _ROCK)
    if not pumping:
        _span(ax, 500, 780, 474, "r")
    return fig


# 5. Compact theory figures. Symbols are shared by all lesson languages.
def exchange_diagram():
    """Local matrix drainage, interface resistance and regional fracture flow."""
    fig, ax = _canvas(900, 260)
    for x in (100, 435):
        ax.add_patch(Rectangle((x, 45), 235, 135, fc="#f4e9dc", ec=_ROCK, lw=2))
        ax.add_patch(Rectangle((x-8, 37), 251, 151, fill=False, ec="#b98257", lw=4))
        _label(ax, x+117, 83, r"K_m,\ S_{s,m}", _ROCK)
        _span(ax, x, x+235, 233, "2a", _ROCK)
        _arrow(ax, (x+117, 113), (x+117, 200), _FLOW)
        _label(ax, x+165, 156, "s_f", _ROCK, box=True)
    _line(ax, 65, 201, 802, 201, _BLUE, 6)
    _arrow(ax, (365, 201), (410, 201), _BLUE)
    _arrow(ax, (708, 201), (754, 201), _BLUE)
    _label(ax, 390, 25, r"K,\ S_{s,f}", _BLUE)
    _line(ax, 390, 48, 390, 179, _BLUE, 6)
    _arrow(ax, (390, 153), (390, 190), _BLUE)
    _line(ax, 802, 201, 802, 46, _INK, 3)
    _arrow(ax, (802, 101), (802, 39), _INK)
    _label(ax, 835, 48, "Q")
    _label(ax, 802, 234, r"\mathrm{W}")
    return fig


def well_boundary_diagram():
    """Well storage/skin and image-source signs, schematic and not to scale."""
    fig, ax = _canvas(1000, 300)
    # Left: a well control volume, distinct from the matrix-interface skin.
    ax.add_patch(Rectangle((75, 58), 110, 162, fc="#e8f1fb", ec=_INK, lw=2))
    _line(ax, 76, 110, 184, 110, _HEAD, 2)
    _line(ax, 76, 76, 184, 76, _HEAD, 1.4, ls="--")
    _arrow(ax, (130, 106), (130, 30))
    _label(ax, 160, 29, "Q")
    _arrow(ax, (17, 179), (70, 179), _FLOW)
    _arrow(ax, (243, 179), (190, 179), _FLOW)
    _label(ax, 266, 179, "Q_a", _FLOW)
    _label(ax, 131, 146, r"C_w=\pi r_c^2", box=True)
    _label(ax, 218, 112, "S_F", _ROCK)
    _label(ax, 157, 265, r"Q=Q_a+C_w\,\mathrm{d}s_w/\mathrm{d}t")
    _line(ax, 360, 20, 360, 282, "#d4dde5")
    # Right: the reflected source is outside the physical half-plane.
    boundary, pump, image, observer, y = 690, 480, 900, 585, 137
    ax.add_patch(Rectangle((boundary, 17), 292, 217, fc="#f2f4f6", ec="none"))
    _line(ax, boundary, 17, boundary, 228, _INK, 2, ls="--")
    for x, label in ((pump, "+Q"), (image, r"\pm Q")):
        ax.add_patch(Circle((x, y), 10, fc=_WHITE, ec=_BLUE, lw=2))
        _label(ax, x, y-35, label, _BLUE)
    ax.add_patch(Circle((observer, y), 6, fc=_ROCK))
    _label(ax, observer, y-32, r"\mathrm{O}", _ROCK)
    _span(ax, pump, observer, 194, "r")
    _span(ax, pump, boundary, 245, "D")
    _span(ax, boundary, image, 245, "D")
    _label(ax, 690, 35, r"q_n=0\ :\ +Q", box=True)
    _label(ax, 690, 68, r"h=h_0\ :\ -Q", box=True)
    _label(ax, 740, 284, r"r_{\rm image}=2D-r")
    return fig


# 4. Isolated vertical fracture in section (left) and plan (right).
def vertical_diagram(angle=None, ratio=None):
    """Show observers A and B or one custom observer at angle [°], radius r/L′.

    Limit the displayed radius to keep O separate from the pump and axes.
    Preserve the side of the tip, including the on-fracture case at θ = 0°.
    """
    fig, ax = _canvas(1100, 443)
    top, base, pump, half = 203, 371, 309, 124
    ax.add_patch(Rectangle((10, top), 600, base - top, fc="#f9fbfc", hatch="...",
                           ec="#becdd6", lw=0.6))
    ax.add_patch(Rectangle((pump - half, top), 2 * half, base - top,
                           fc="#e7f1ff", ec=_BLUE, lw=2.2, zorder=2))
    _section(ax, 620, top, base, pump, 477 if angle is None else None, network=False)
    _line(ax, pump, top, pump, base, _BLUE, width=2, zorder=6)
    _label(ax, 549, 262, "T=Kb", box=True)
    _label(ax, 549, 314, "S", box=True)
    _span(ax, pump, pump + half, 427, "L'", _BLUE)
    _line(ax, 638, 12, 638, 429, "#d4dde5", width=1.3)

    x, y, r = 829, 292, 168
    ax.add_patch(Rectangle((x - half, y - 9), 2 * half, 18,
                           fc="#91baf1", ec=_BLUE, lw=1.1))
    _span(ax, x, x + half, 399, "L'", _BLUE)
    _arrow(ax, (x, y), (x, 43))
    _arrow(ax, (x, y), (1074, y))
    _label(ax, x - 19, 38, "y")
    _label(ax, 1074, y + 21, "x")
    if angle is None:
        for xx, yy in ((x + r, y), (x, y - r)):
            ax.add_patch(Circle((xx, yy), 9, facecolor=_INK, zorder=7))
        _label(ax, x + r, y - 30, r"\mathrm{A}\ (r,0)")
        _label(ax, x + 23, y - r, r"\mathrm{B}\ (0,r)", align="left")
    else:
        if not 0 <= angle <= 90:
            raise ValueError("The observation angle must be between 0 and 90 degrees.")
        if ratio is not None:
            if not np.isfinite(ratio) or ratio <= 0:
                raise ValueError("The ratio r/L′ must be finite and positive.")
            r = np.clip(ratio * half, 80, 196)
        theta = radians(angle)
        ox, oy = x + r * cos(theta), y - r * sin(theta)
        _line(ax, x, y, ox, oy, _ROCK, 2.3, zorder=7)
        ax.add_patch(Circle((ox, oy), 9, facecolor=_ROCK, zorder=8))
        _label(ax, ox + 22, oy - 20, r"\mathrm{O}", _ROCK)
        # Set the radial label on the side farther from the nearest axis.
        offset = 26 if angle < 55 else -26
        _label(ax, x + .63 * (ox - x) - offset * sin(theta),
               y + .63 * (oy - y) - offset * cos(theta), "r", _ROCK)
        if angle:
            diameter = min(104, .8 * r)
            ax.add_patch(Arc((x, y), diameter, diameter, theta1=-angle, theta2=0,
                             lw=1.8, edgecolor=_ROCK, zorder=7))
        _label(ax, 732, 87, rf"\theta={angle:g}^\circ", _ROCK)

    ax.add_patch(Circle((x, y), 12, fc=_WHITE, ec=_INK, lw=2.2, zorder=9))
    _label(ax, x - 23, y + 37, r"\mathrm{W}")
    return fig
