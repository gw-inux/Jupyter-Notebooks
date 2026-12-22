"""Fully penetrating vertical fracture in a confined aquifer.

Integrate Theis point sinks of equal strength along a segment of length 2L.
The prescribed flux per unit length is uniform. Head along the segment need
not be constant. See the accompanying lesson for the relation to guide §2.6.5.
"""

from __future__ import annotations

import numpy as np
from scipy.special import erf, exp1, roots_legendre


# Integrate on [0,1] with x = v**5. This concentrates nodes close to the
# observer's projection or the nearer tip, where E1 can vary logarithmically.
_v, _w = roots_legendre(48)
_v = (_v + 1.0) / 2.0
_NODES = _v**5
_WEIGHTS = 2.5 * _w * _v**4


def _segment_average(diffusion_length, x, y, L):
    """Average E1(u) and exp(-u) over the segment. x and y are nonnegative."""
    if x < L:
        # Split at the projection, so both integrals run outwards.
        start = 0.0
        spans = (L - x, L + x)
    else:
        start = x - L
        spans = (2.0 * L,)

    a = start / diffusion_length
    b = y / diffusion_length
    # Beyond this width the Gaussian factor has fallen by exp(-40)
    # relative to the closest point. Resolve even very early, local flow.
    cutoff = diffusion_length * (40.0 / (np.sqrt(a*a + 40.0) + a))
    s = np.zeros_like(diffusion_length)
    d = np.zeros_like(diffusion_length)
    for span in spans:
        width = np.minimum(span, cutoff)
        z = a[:, None] + (width / diffusion_length)[:, None] * _NODES
        u = z*z + b[:, None]**2
        fraction = width / (2.0 * L)
        s += fraction * (exp1(u) @ _WEIGHTS)
        d += fraction * (np.exp(-u) @ _WEIGHTS)
    return s, d


def vertical_fracture_response(time, Q, T, S, L, r=0.0, theta=0.0):
    """Return drawdown and ds/dln(t) [m] at a point in the aquifer.

    time [s] must be positive. Q [m³/s] is positive for extraction, T [m²/s]
    is transmissivity, S is storativity and L [m] is the fracture half-length.
    r [m] is distance from the fracture midpoint (zero for the pumping well).
    theta [degrees] is the angle from the fracture strike to the observer.
    Results have the same shape as time. No skin or well storage is added.
    """
    t = np.asarray(time, dtype=float)
    if not np.all(np.isfinite(t)) or np.any(t <= 0):
        raise ValueError("Elapsed times must be finite and positive.")
    if not np.all(np.isfinite([Q, T, S, L, r, theta])):
        raise ValueError("All fracture parameters must be finite.")
    if Q <= 0 or T <= 0 or S <= 0 or L <= 0 or r < 0:
        raise ValueError("Q, T, S and half-length must be positive and r must be nonnegative.")

    scale = Q / (4.0 * np.pi * T)
    if r == 0:
        # Closed form at the centre, with uf = T t / (S L²).
        uf = T * t / (S * L**2)
        d = np.sqrt(np.pi * uf) * erf(0.5 / np.sqrt(uf))
        return scale * (2.0 * d + exp1(0.25 / uf)), scale * d

    angle = np.deg2rad(theta % 180.0)
    x, y = r * abs(np.cos(angle)), r * abs(np.sin(angle))
    ell = np.sqrt((4.0 * T / S) * t.ravel())
    s, d = np.empty_like(ell), np.empty_like(ell)
    for first in range(0, ell.size, 2048):
        batch = slice(first, first + 2048)
        s[batch], d[batch] = _segment_average(ell[batch], x, y, L)
    return scale * s.reshape(t.shape), scale * d.reshape(t.shape)
