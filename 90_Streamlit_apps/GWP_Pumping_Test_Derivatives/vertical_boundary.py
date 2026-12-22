"""One straight boundary for the uniform-flux vertical fracture.

1. Reflect the observation point (equivalent to reflecting every source point).
2. Superpose the existing uniform-flux response with sign +1 or -1.

References: Gringarten & Witherspoon (1972), solution documented at
https://www.aqtesolv.com/grinv.htm ; Uliana (2025), Basic Hydrogeology §8.9,
https://books.gw-project.org/basic-hydrogeology-an-introduction-to-the-fundamentals-of-groundwater-science/chapter/multiple-wells-boundaries-and-image-wells/
The image construction is exact for this homogeneous, isotropic, linear model.
It does not add well storage, skin, fracture conductivity or multiple boundaries.
"""
import numpy as np
from vertical_fracture import vertical_fracture_response


def mirror_observer(r, theta, distance, normal_angle):
    """Return real and reflected (x,y), with fracture strike along x [m, degrees]."""
    if not np.all(np.isfinite([r, theta, distance, normal_angle])) or r < 0 or distance <= 0:
        raise ValueError("Use finite angles, a nonnegative observation radius and a positive boundary distance.")
    observer = r * np.array([np.cos(np.deg2rad(theta)), np.sin(np.deg2rad(theta))])
    normal = np.array([np.cos(np.deg2rad(normal_angle)), np.sin(np.deg2rad(normal_angle))])
    return observer, observer + 2 * (distance - observer @ normal) * normal


def vertical_boundary_response(time, Q, T, S, L, r=0., theta=0., *,
                               image_sign=0, distance=None, normal_angle=0.):
    """Boundary n·x=D; observer angle and outward normal angle measured from strike.

    image_sign=+1: no-flow; -1: specified initial head (zero drawdown); 0: none.
    The full fracture must be strictly inside the domain. Observations may lie
    on the boundary, allowing the zero-head and zero-normal-gradient checks.
    """
    if image_sign not in (-1, 0, 1):
        raise ValueError("Image sign must be −1, 0 or +1.")
    if not image_sign:
        return vertical_fracture_response(time, Q, T, S, L, r, theta)
    if distance is None:
        raise ValueError("A positive boundary distance D is required.")
    real, reflected = mirror_observer(r, theta, distance, normal_angle)
    normal = np.array([np.cos(np.deg2rad(normal_angle)), np.sin(np.deg2rad(normal_angle))])
    if distance <= L * abs(normal[0]):
        raise ValueError("The entire fracture must lie inside the aquifer.")
    if real @ normal > distance + 1e-12 * max(1., distance):
        raise ValueError("The observation point must lie inside the aquifer or on its boundary.")
    base_s, base_d = vertical_fracture_response(time, Q, T, S, L, r, theta)
    image_s, image_d = vertical_fracture_response(
        time, Q, T, S, L, np.linalg.norm(reflected), np.rad2deg(np.arctan2(reflected[1], reflected[0])))
    return base_s + image_sign * image_s, base_d + image_sign * image_d


def boundary_plan(L, r, theta, distance, normal_angle):
    """Scaled plan view; symbols avoid font/shaping differences between languages."""
    from matplotlib.figure import Figure
    fig = Figure(figsize=(7.6, 3.8))
    ax = fig.subplots()
    point, _ = mirror_observer(r, theta, distance, normal_angle)
    n = np.array([np.cos(np.deg2rad(normal_angle)), np.sin(np.deg2rad(normal_angle))])
    tangent = np.array([-n[1], n[0]])
    extent = max(L, r, .35 * distance) * 1.15
    line = distance*n + np.array([-extent, extent])[:, None]*tangent
    ax.plot(line[:, 0], line[:, 1], '--', color='.3', label=r'$\mathbf{n}\cdot\mathbf{x}=D$')
    ax.plot([-L, L], [0, 0], color='#1764b0', lw=4, label=r"$2L'$")
    ax.scatter([0], [0], color='#1764b0', marker='s', label='W', zorder=3)
    if r:
        ax.scatter([point[0]], [point[1]], color='#a35b22', label='O', zorder=3)
    ax.plot([0, distance*n[0]], [0, distance*n[1]], ':', color='.5')
    ax.annotate('$D$', distance*n*.5, xytext=(5, 6), textcoords='offset points')
    ax.set(xlabel='$x$ [m]', ylabel='$y$ [m]', aspect='equal')
    ax.grid(alpha=.2)
    ax.legend(loc='upper center', bbox_to_anchor=(.5, -.22), ncol=4, frameon=False)
    fig.subplots_adjust(bottom=.27, top=.95)
    return fig
