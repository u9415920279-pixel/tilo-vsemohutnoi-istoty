"""Make still volumes move in a numpy comp: tileable noise, two-phase flow-map advection, a cloud deck projected from
the ground (study 11, 2026-12-12; the note learning/2026-12-12-flowmaps.md is a project file, not bundled; rules:
references/motion.md 3v).

usage: import flowmap (put scripts/ on sys.path)     |     python -I flowmap.py  = self-test (prints the contrast
       swing of four blend variants; the variance-preserving ones must pulse less than the plain one)

First decide whether the motion is real at the shot's time rate (the stream / blur / still test):
    px_per_frame = v / d * rate / fps * f_px        (v speed m/s, d distance m, rate = timelapse factor, f_px focal in px)
    < ~0.2 px/frame: still (draw it static)      0.2 .. SOFT (width / (7 fps)): STREAM it (this module)
    > ~25 px/frame: a long exposure sees steady streaks (draw it static, streaked); a short one sees it boil (avoid)
Examples: Enceladus grains 100 m/s at 600 m, 46-670x: 400+ px/frame -> static streaks (what our comp does).
Mars twilight CO2 clouds 30 m/s at 60 km height, seen at 10 deg elevation (~300 km), 53x: ~0.4 px/frame -> STREAM.
(A worked example. The probe we measured is in references/motion.md 3v: 65 km, 38 m/s, 53x = 0.3 px/frame on
1920, and it read as still.)

API (all numpy float32):
    tex = fbm_tile(n, beta, seed, aniso=(sx, sy))      periodic noise in [0, 1], power ~ k^-beta
    sample_wrap(tex, u, v)                              bilinear lookup, u, v in texture periods (wraps)
    flow_sample(tex, u, v, fu, fv, t, period, jump, toff)
        two-phase flow map (Vlachos 2010 / Catlike Coding): each phase slides the texture along the flow for one
        period, restarts with a jump while its weight 1 - |1 - 2 p| is zero; phase B is half a period later, so the
        two weights always sum to 1; toff (a low-frequency noise field, 0..1) spreads the restarts so they do not
        pulse everywhere at once. fu, fv = flow in texture periods per unit of t.
    deck_coords(elev, az, h_km, R_km)                    where rays from the ground meet a layer h km up (km east/north)
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import numpy as np


def fbm_tile(n=512, beta=3.0, seed=1, aniso=(1.0, 1.0), kmin=2.0):
    """Gaussian random field on an n x n torus with power ~ k^-beta (beta 2.7-3.3 looks like cloud), mapped to 0..1."""
    rng = np.random.default_rng(seed)
    kx = np.fft.fftfreq(n) * n * aniso[0]
    ky = np.fft.fftfreq(n) * n * aniso[1]
    K = np.sqrt(kx[None, :] ** 2 + ky[:, None] ** 2)
    amp = np.where(K < kmin * 0.5, 0.0, np.maximum(K, kmin) ** (-beta / 2.0))
    f = np.fft.ifft2(amp * np.exp(2j * np.pi * rng.random((n, n)))).real
    f = (f - f.mean()) / (f.std() + 1e-9)
    return (0.5 + 0.18 * f).clip(0.0, 1.0).astype(np.float32)


def sample_wrap(tex, u, v):
    """Bilinear lookup with wrap; u, v in texture periods (1.0 = one tile)."""
    n_y, n_x = tex.shape
    x = (np.asarray(u, np.float64) % 1.0) * n_x
    y = (np.asarray(v, np.float64) % 1.0) * n_y
    x0 = np.floor(x).astype(np.int64)
    y0 = np.floor(y).astype(np.int64)
    fx = (x - x0).astype(np.float32)
    fy = (y - y0).astype(np.float32)
    x0 %= n_x
    y0 %= n_y
    x1 = (x0 + 1) % n_x
    y1 = (y0 + 1) % n_y
    a = tex[y0, x0] * (1 - fx) + tex[y0, x1] * fx
    b = tex[y1, x0] * (1 - fx) + tex[y1, x1] * fx
    return a * (1 - fy) + b * fy


def flow_sample(tex, u, v, fu, fv, t, period=1.0, jump=(0.24, 0.2), toff=None, preserve=True):
    """Texture advected along a (possibly varying) flow without stretching forever: two phases, triangle weights."""
    mu = float(tex.mean())
    out, w2 = 0.0, 0.0
    tt = t / period + (0.0 if toff is None else toff)
    for ph in (0.0, 0.5):
        p = (tt + ph) % 1.0                       # progress of this phase, 0..1
        cyc = np.floor(tt + ph)                   # restart count: jump the texture when the weight is 0
        w = 1.0 - np.abs(1.0 - 2.0 * p)
        uu = u - fu * p * period + ph + cyc * jump[0]
        vv = v - fv * p * period + ph + cyc * jump[1]
        out = out + w * (sample_wrap(tex, uu, vv) - mu)
        w2 = w2 + w * w
    if not preserve:
        return mu + out
    # variance-preserving blend (Heitz & Neyret 2018): two half-weighted samples have 1/sqrt(2) of the contrast;
    # dividing by sqrt(sum w^2) keeps the texture equally crisp through the crossfade
    return mu + out / np.sqrt(np.maximum(w2, 1e-6))


def uniformize(x):
    """Rank-map a field to a uniform 0..1 spread (phase offsets must cover the whole cycle)."""
    r = np.argsort(np.argsort(x.ravel()))
    return (r / max(r.size - 1, 1)).reshape(x.shape).astype(np.float32)


def deck_coords(elev_deg, az_deg, h_km, R_km=3389.5):
    """Ground observer, spherical layer h km up: horizontal position (east, north km) of the point each ray hits, and
    the slant range (km). elev/az arrays in degrees, az from north toward east."""
    e = np.radians(elev_deg)
    a = np.radians(az_deg)
    Rh = R_km + h_km
    d = np.sqrt(np.maximum(Rh ** 2 - (R_km * np.cos(e)) ** 2, 0.0)) - R_km * np.sin(e)
    ang = np.arcsin(np.clip(d * np.cos(e) / Rh, -1, 1))          # angle at the planet's centre
    s = R_km * ang                                                # ground distance under the hit point
    return s * np.sin(a), s * np.cos(a), d


def px_per_frame(v_ms, dist_m, rate, fps, f_px):
    """Apparent motion of something moving at v across the line of sight (the stream / blur / still test)."""
    return v_ms / dist_m * rate / fps * f_px


if __name__ == "__main__":
    # self-test: a uniform flow of 0.004 periods per frame on a 512 tile = 2.05 px/frame; pulsing with and without toff
    tex = fbm_tile(256, 3.0, 3)
    yy, xx = np.mgrid[0:256, 0:256].astype(np.float32) / 256.0
    toff = uniformize(sample_wrap(fbm_tile(64, 4.0, 9), xx, yy))
    for name, to, pr in (("plain (Catlike)", None, False), ("noise offset", toff, False),
                         ("variance-preserving", None, True), ("both", toff, True)):
        sd = [float(flow_sample(tex, xx, yy, 0.004 * 24, 0.0, f / 24.0, 1.0, toff=to, preserve=pr).std())
              for f in range(48)]
        print(f"{name:20s}: contrast (std) over 2 s min {min(sd):.4f} max {max(sd):.4f} "
              f"swing {100 * (max(sd) - min(sd)) / max(sd):.1f} %")
