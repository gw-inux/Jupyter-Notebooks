"""Fracture network with transient matrix diffusion (Moench, 1984).

SI units throughout. S_fr and S_m are bulk storativities, not specific
storages. tau = a**2 * Ss_m / K_m in seconds. a is the sphere radius or
slab half-thickness. A line source and a finite pumping well are supported.

1. Matrix storage in Laplace space
2. Fourier-series inversion by Euler averaging
3. Well impedance and the solution in the time domain
"""
import numpy as np
from scipy.special import comb, kve

NETWORK = "Fractured aquifer (dual porosity)"
VERTICAL = "Single vertical fracture"


def _storage_fraction(p, tau, f_skin, sphere):
    """Mean matrix drawdown divided by fracture drawdown in Laplace space."""
    if np.isposinf(f_skin):
        return 0.0
    z = p * tau
    m = np.sqrt(z)
    if sphere:
        # (m coth m - 1)/m² loses digits for long pumping times.
        h = np.empty_like(z)
        small = np.abs(z) < 1e-3
        v = z[small]
        h[small] = 1/3 - v/45 + 2*v**2/945 - v**3/4725
        h[~small] = (m[~small] / np.tanh(m[~small]) - 1) / z[~small]
        return 3 * h / (1 + f_skin * z * h)
    h = np.tanh(m) / m
    return h / (1 + f_skin * z * h)


def _euler_nodes(n=18, order=22, shift=21.0):
    """Abate–Whitt Fourier inversion with Euler-averaged partial sums."""
    j = np.arange(order + 1)
    weights = comb(order, j) / 2.0**order
    k = np.arange(n + order + 1)
    tail = np.cumsum(weights[::-1])[::-1]
    factors = tail[np.maximum(k - n, 0)] * (-1.)**k * np.exp(shift / 2)
    factors[0] *= 0.5
    return shift / 2 + 1j * np.pi * k, factors


_NODES, _WEIGHTS = _euler_nodes()


def network_response(time, Q, T, S_fr, S_m, tau, f_skin, r, *, sphere=True,
                     rw=0., rc=0., skin=0., at_well=False, image_r=None,
                     image_sign=0, boundary_distance=None):
    """Return drawdown and ds/dln(t) in m for positive, elapsed times.

    With rw=0 use the line-source solution at observation distance r.
    With rw>0 use a fully penetrating well of screen radius rw and casing
    radius rc. The positive skin drop acts at the well only. A single
    image is exact for line sources. For finite wells it approximates
    the image field as spatially constant across the screen. Include it
    in the well impedance before imposing the casing water balance.
    """
    t = np.asarray(time, dtype=float)
    if not np.all(np.isfinite(t) & (t > 0)):
        raise ValueError("Elapsed time must be finite and positive.")
    if not all(np.isfinite(x) and x > 0 for x in (Q, T, S_fr, tau, r)):
        raise ValueError("Q, T, fracture storativity, diffusion time and radius must be positive.")
    if not all(np.isfinite(x) and x >= 0 for x in (S_m, rw, rc)) or not np.isfinite(skin):
        raise ValueError("Check matrix storage, radii and well skin.")
    if not f_skin >= 0:
        raise ValueError("Fracture skin must be non-negative.")
    if (at_well and rw <= 0) or (not at_well and rw > 0 and r <= rw):
        raise ValueError("Use a positive screen radius and place the observer outside the screen.")
    if rc and (rw == 0 or skin < 0):
        raise ValueError("Casing storage requires a finite screen and non-negative well skin.")
    if skin and not at_well and not rc:
        raise ValueError("Well skin alone has no influence at the observation well.")
    if image_sign not in (-1, 0, 1):
        raise ValueError("Image sign must be −1, 0 or +1.")
    if image_sign:
        if image_r is None or not np.isfinite(image_r) or image_r <= (rw if at_well else r):
            raise ValueError("The image must be farther away than the actual source.")
        if rw and (boundary_distance is None or not np.isfinite(boundary_distance)
                   or boundary_distance < 10 * rw):
            raise ValueError("Use a boundary at least ten screen radii away for the finite-well approximation.")

    def evaluate(times):
        p = _NODES / times[:, None]
        storage = S_fr + S_m * _storage_fraction(p, tau, f_skin, sphere)
        lam = np.sqrt(p * storage / T)
        w = rw * lam
        denom = w * kve(1, w) if rw else 1.0

        def radial(distance):
            # Scaled K functions avoid dividing underflowed Bessel values.
            decay = (distance - rw) * lam
            z = distance * lam
            if np.any(np.abs(z) > 1e8):
                out = np.zeros_like(z)
                keep = decay.real < 740
                out[keep] = kve(0, z[keep]) * np.exp(-decay[keep])
                return out / denom
            return kve(0, z) * np.exp(-decay) / denom

        if at_well or rc:
            well = radial(rw) + skin
            if image_sign:
                well += image_sign * radial(2 * boundary_distance)
        if at_well:
            response = well
        else:
            response = radial(r)
            if image_sign:
                response += image_sign * radial(image_r)
        if rc:
            response /= 1 + p * (rc**2 / (2 * T)) * well
        # The step transform divides by p. For ds/dln(t), invert p*s_bar
        # and multiply by t. This also works for sparse, irregular data.
        scaled = (Q / (2 * np.pi * T)) * _WEIGHTS
        s = np.sum((response / _NODES).real * scaled, axis=-1)
        d = np.sum(response.real * scaled, axis=-1)
        if not (np.all(np.isfinite(s)) and np.all(np.isfinite(d))):
            raise ValueError("Numerical range exceeded. Check time, radii and hydraulic units.")
        # A negative constant well skin may give an unphysical early offset.
        # Preserve that signal so that the UI can warn about it.
        if skin >= 0:
            s = np.maximum(0., s)
        return s, np.maximum(0., d)

    flat = t.reshape(-1)
    s, d = np.empty_like(flat), np.empty_like(flat)
    for start in range(0, flat.size, 1024):
        sl = slice(start, start + 1024)
        s[sl], d[sl] = evaluate(flat[sl])
    return s.reshape(t.shape), d.reshape(t.shape)


def _normal_angle(position, theta):
    """Strike from outward normal. Parallel observers lie along positive y."""
    if position == "At pumping well":
        return theta
    if position == "Parallel to boundary":
        return 90.0 + theta
    if position in ("Between pumping well and boundary", "Away from boundary"):
        return theta
    raise ValueError("Unknown observation geometry.")


def min_boundary_distance(solution, r, position, params):
    """Lower limit for manual selection and inversion in the same geometry."""
    dmin = max(0.5, 1.001 * r) if position == "Between pumping well and boundary" else 0.5
    if solution == NETWORK:
        rw = r if position == "At pumping well" else params.get("rw_src", 0.)
        dmin = max(dmin, 10.001 * rw)
    if solution == VERTICAL:
        angle = _normal_angle(position, params["theta"])
        dmin = max(dmin, 1.001 * params["L"] * abs(np.cos(np.deg2rad(angle))))
    return float(dmin)


def fracture_response(solution, time, Q, r, params, position, inner, image_r, image_sign):
    """Project the common test geometry onto each fracture model."""
    at_well = position == "At pumping well"
    distance = params["D"] if image_sign else None
    if inner != "none" and not at_well:
        raise ValueError("Observation data require separate source-well settings.")
    if solution == NETWORK:
        if at_well:
            rw = r
            rc = params["rc"] if "storage" in inner else 0.
            skin = params["skin"] if "skin" in inner else 0.
            if "storage" in inner and rc <= 0:
                raise ValueError("Storage requires a positive casing radius.")
        else:
            rw = params.get("rw_src", 0.)
            rc = params.get("rc_src", 0.)
            skin = params.get("skin_src", 0.)
        return network_response(
            time, Q, params["T"], params["S_fr"], params["S_m"], params["tau"],
            params["f_skin"], r, sphere=bool(params.get("sphere", 1)),
            rw=rw, rc=rc, skin=skin, at_well=at_well, image_r=image_r,
            image_sign=image_sign, boundary_distance=distance,
        )

    from vertical_boundary import vertical_boundary_response
    if inner != "none":
        raise ValueError("The uniform-flux segment excludes additional casing storage and well skin.")
    theta = params["theta"]
    # The measured-data controls define strike counterclockwise from the
    # pump-to-observer direction (or outward normal at the pumping well).
    # Rotate to the lesson coordinate system, where fracture strike is x.
    observer_angle = 180. - theta if position == "Away from boundary" else -theta
    return vertical_boundary_response(
        time, Q, params["T"], params["S"], params["L"],
        r=0. if at_well else r, theta=observer_angle,
        image_sign=image_sign, distance=distance,
        normal_angle=-_normal_angle(position, theta),
    )
