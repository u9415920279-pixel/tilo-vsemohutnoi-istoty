"""Measure the sun-glitter path on a water plate (.npy scene-linear RGBA, rows top-down) against Cox-Munk.
The JSON beside it holds the camera: focal_mm, sensor_mm, sensor_fit, shift_y (lens shift), bh_alt (light source
elevation, deg), cam_z (m), optional shore_y.

usage: python -I glitter_measure.py <plate.npy> <plate.json> [wind_m_s=3]
Prints: horizon row, water rows, mirror-point row, the glitter's full width at half maximum (px and deg) at that row
and the Cox-Munk prediction FWHM = 270 deg * sigma * sin(h), sigma = per-axis rms slope (water-ice study R11, R13:
ids of the original study note, which is not bundled; the tested rule is references/camera-finish.md 3d and the
block "TESTED in our renders" of references/water-ice.md).
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import json
import math
import sys

import numpy as np

plate, meta_p = sys.argv[1], sys.argv[2]
U = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
P = np.load(plate).astype(np.float32)
M = json.load(open(meta_p))
H, W = P.shape[:2]
f_px = M["focal_mm"] / M["sensor_mm"] * (H if M.get("sensor_fit", "VERTICAL") == "VERTICAL" else W)
hor = H / 2 + M["shift_y"] * max(H, W)                     # level camera: horizon row (rows top-down)
h = M["bh_alt"]                                            # source elevation, deg
z, shore = M["cam_z"], M.get("shore_y")
mirror = hor + f_px * math.tan(math.radians(h))
lum = 0.2126 * P[..., 0] + 0.7152 * P[..., 1] + 0.0722 * P[..., 2]
alpha = P[..., 3]
print(f"plate {W}x{H}, f {f_px:.0f} px, horizon row {hor:.0f}, mirror row {mirror:.0f} ({h:.2f} deg below)")
water_rows = [r for r in range(int(hor) + 1, H) if alpha[r, W // 2] > 0.5]
# the water/sand boundary straight ahead: find where the mean colour changes from water to sand going down
col = P[:, W // 2, :3]
print(f"opaque from row {water_rows[0] if water_rows else None}")
sig = math.sqrt(0.003 + 0.00192 * U)                         # crosswind per-axis rms slope (Cox-Munk)
pred_deg = 270 * sig * math.sin(math.radians(h))
print(f"Cox-Munk {U} m/s: crosswind sigma {sig:.3f} -> predicted FWHM {pred_deg:.2f} deg = {pred_deg * f_px * math.pi / 180:.0f} px")
for r in [int(round(mirror)) + d for d in (-6, 0, 6)]:
    if r >= H:
        continue
    row = lum[r]
    bg = np.median(row)
    peak = row.max()
    xpk = int(row.argmax())
    half = bg + 0.5 * (peak - bg)
    above = np.where(row >= half)[0]
    if peak <= bg * 1.2 or len(above) == 0:
        print(f"row {r}: no glitter peak (peak/bg {peak / max(bg, 1e-9):.2f})")
        continue
    # contiguous run around the peak
    l = xpk
    while l > 0 and row[l - 1] >= half:
        l -= 1
    rr = xpk
    while rr < W - 1 and row[rr + 1] >= half:
        rr += 1
    fw = rr - l + 1
    print(f"row {r}: peak/bg {peak / max(bg, 1e-9):6.1f}  FWHM {fw:4d} px = {fw / f_px * 180 / math.pi:.2f} deg  centre x {xpk}")
# the vertical profile of the path straight ahead: is the bright part on water or on sand?
prof = lum[int(hor):, W // 2]
top = int(np.argmax(prof)) + int(hor)
print(f"brightest row straight ahead: {top} ({math.degrees(math.atan((top - hor) / f_px)):.2f} deg below the horizon)")
