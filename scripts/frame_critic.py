r"""frame_critic.py - measure a frame's value and colour structure against the rules from the 12-09 study
(references/values-color.md R1-R5, R7, R12, R13, R17, R18, R22; Recipe E/F). Numbers, not taste.

  python -I scripts/frame_critic.py frame.png [more.png ...] --subject 0.40,0.42,0.58,0.52
         [--mode short|long|night|fog] [--horizon 0.60] [--caption-band 0.80,0.92] [--sheet out.png] [--json out.json]

--subject  the subject's box as fractions x0,y0,x1,y1 of the frame (or pixels if > 1)
--caption-band  rows (fractions) to ignore, e.g. burned-in captions
Per frame: one line per rule with PASS / WARN / FAIL and the fix. Runs on 8-bit PNG/JPG at 480 px (< 2 s).
Reference medians (24 film/painting frames in the study): range 75 L*, peak contrast ratio 10.6, area 5 %.
The thresholds are listed as a table in references/values-color.md ("Rule table"); change both together.
It is a defect check, not a forecast: across 28 Shorts these numbers did not predict who stayed. A deliberate
one-hue frame (a red-giant sky) fails R12 on purpose; say so in the QA note instead of desaturating it.
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import argparse
import json
import math
import sys

import numpy as np
from PIL import Image, ImageDraw


def lab(rgb8):
    c = rgb8 / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    xyz = c @ np.array([[.4124, .3576, .1805], [.2126, .7152, .0722], [.0193, .1192, .9505]]).T / [.95047, 1, 1.08883]
    f = np.where(xyz > 216 / 24389, np.cbrt(xyz), (24389 / 27 * xyz + 16) / 116)
    return 116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])


def boxmean(x, r):
    p = np.pad(x, r + 1, mode="edge").cumsum(0).cumsum(1)
    n = 2 * r + 1
    return ((p[n:, n:] - p[:-n, n:] - p[n:, :-n] + p[:-n, :-n]) / n ** 2)[:x.shape[0], :x.shape[1]]


def local_contrast(L):
    Lb = boxmean(L, 1)
    r = max(3, min(L.shape) // 32)
    m = boxmean(Lb, r)
    sd = np.sqrt(np.maximum(boxmean(Lb * Lb, r) - m * m, 0))
    sd[:r] = sd[-r:] = 0
    sd[:, :r] = sd[:, -r:] = 0
    pk = np.unravel_index(int(sd.argmax()), sd.shape)
    return sd, pk, float(sd[pk]), float(sd[pk] / max(np.median(sd), 0.5)), float((sd >= 0.5 * sd[pk]).mean())


def otsu3(L, valid):
    h, _ = np.histogram(L[valid], bins=101, range=(0, 101))
    p = h / max(h.sum(), 1)
    v = np.arange(101) + 0.5
    best, bt = -1, (33, 66)
    for t1 in range(5, 96):
        for t2 in range(t1 + 5, 100):
            w = [p[:t1].sum(), p[t1:t2].sum(), p[t2:].sum()]
            if min(w) <= 0:
                continue
            mu = [(p[a:b] * v[a:b]).sum() / wi for (a, b), wi in zip(((0, t1), (t1, t2), (t2, 101)), w)]
            mt = (p * v).sum()
            bv = sum(wi * (m - mt) ** 2 for wi, m in zip(w, mu))
            if bv > best:
                best, bt = bv, (t1, t2)
    return bt


def critic(path, subject=None, mode="short", horizon=None, caption_band=None):
    im = Image.open(path).convert("RGB")
    W0, H0 = im.size
    s = 480 / max(W0, H0)
    im = im.resize((max(1, round(W0 * s)), max(1, round(H0 * s))), Image.BOX)
    rgb = np.asarray(im, dtype=np.float64)
    H, W = rgb.shape[:2]
    L, A, B = lab(rgb)
    C = np.hypot(A, B)
    hue = (np.degrees(np.arctan2(B, A)) + 360) % 360
    valid = np.ones((H, W), bool)
    if caption_band:
        valid[int(caption_band[0] * H):int(caption_band[1] * H)] = False
    if subject:
        x0, y0, x1, y1 = subject
        if max(subject) > 1:
            x0, x1, y0, y1 = x0 / W0, x1 / W0, y0 / H0, y1 / H0
        box = (int(x0 * W), int(y0 * H), int(math.ceil(x1 * W)), int(math.ceil(y1 * H)))
    else:
        box = None
    res, out = {}, []

    def rule(name, ok, warn, text):
        st = "PASS" if ok else ("WARN" if warn else "FAIL")
        res[name] = dict(status=st, text=text)
        out.append(f"  {name:4s} {st}  {text}")

    Lv = L[valid]
    p1, p50, p99 = np.percentile(Lv, [1, 50, 99])
    need = 30 if mode == "fog" else 60
    rule("R1", p99 - p1 >= need, p99 - p1 >= need - 15,
         f"value range p99-p1 {p99 - p1:.0f} L* (need >= {need}; refs 75)  p1 {p1:.0f} p50 {p50:.0f} p99 {p99:.0f}")
    t1, t2 = otsu3(L, valid)
    g = [Lv[Lv < t1], Lv[(Lv >= t1) & (Lv < t2)], Lv[Lv >= t2]]
    gm = [float(x.mean()) if x.size else float("nan") for x in g]
    sh = [x.size / Lv.size for x in g]
    rule("R2", gm[2] - gm[1] >= 15 and gm[1] - gm[0] >= 10, gm[2] - gm[1] >= 10,
         f"value families dark/mid/light means {gm[0]:.0f}/{gm[1]:.0f}/{gm[2]:.0f} L* (gaps need >= 10 and >= 15)")
    big, small = max(sh), min(sh)
    plan_a = small >= 0.15 and 0.40 <= big <= 0.60
    plan_b = big >= 0.74 and small <= 0.06
    rule("R3", plan_a or plan_b, big >= 0.38,
         f"masses {sh[0] * 100:.0f}/{sh[1] * 100:.0f}/{sh[2] * 100:.0f} % (a: smallest >= 15 %, largest 40-60 %; "
         f"b: largest >= 74 %, accent <= 6 %; never equal thirds)")
    Lc = np.where(valid, L, np.median(Lv))
    sd, pk, peak, ratio, area = local_contrast(Lc)
    rneed = 5 if mode == "fog" else 8
    rule("R4", ratio >= rneed and area <= 0.05, ratio >= rneed * 0.75 and area <= 0.08,
         f"contrast concentration: peak/median {ratio:.1f} (>= {rneed}; refs 10.6), area at >= half peak "
         f"{area * 100:.1f} % (<= 5 %)")
    if box:
        bx0, by0, bx1, by1 = box
        inside = np.zeros((H, W), bool)
        inside[by0:by1, bx0:bx1] = True
        key = L if mode != "night" else L
        thr = np.percentile(key[valid], 99.8)
        top = (key >= thr) & valid
        frac = float((top & inside).sum() / max(top.sum(), 1))
        ys, xs = np.nonzero(top)
        rule("R5", frac >= 0.8, frac >= 0.5,
             f"brightest 0.2 % inside the subject box: {frac * 100:.0f} % (centroid x {xs.mean() / W:.2f} "
             f"y {ys.mean() / H:.2f}); the subject must own the extreme")
        g_ = np.hypot(*np.gradient(boxmean(Lc, 1)))
        g_[:3] = g_[-3:] = 0
        g_[:, :3] = g_[:, -3:] = 0
        ey, ex = np.unravel_index(int(g_.argmax()), g_.shape)
        dx = max(bx0 - ex, 0, ex - bx1) / W
        dy = max(by0 - ey, 0, ey - by1) / H
        dist = math.hypot(dx, dy)
        rule("R7", dist <= 0.10, dist <= 0.2, f"sharpest edge at x {ex / W:.2f} y {ey / H:.2f}: {dist:.2f} frame "
             f"from the subject (<= 0.10)")
        pky, pkx = pk
        res["peak_in_subject"] = bool(bx0 <= pkx < bx1 and by0 <= pky < by1)
    c40 = float((C[valid] > 40).mean())
    c60 = float((C[valid] > 60).mean())
    rule("R12", c40 <= 0.02 and c60 <= 0.005, c40 <= 0.05,
         f"saturation budget: {c40 * 100:.1f} % above C* 40 (<= 2), {c60 * 100:.2f} % above C* 60 (<= 0.5)")
    m = valid & (C > 8)
    if m.sum() > 20:
        hist = np.bincount((hue[m] // 30).astype(int) % 12, weights=C[m], minlength=12)
        pair = max(hist[i] + hist[(i + 1) % 12] for i in range(12)) / max(hist.sum(), 1e-9)
        # the rule is >= 55 % always and >= 85 % only for a one-hue mood shot; it is STUDIED, so it never FAILs
        rule("R13", pair >= 0.55, True, f"hue unity: top two adjacent 30-deg bins {pair * 100:.0f} % of chroma "
             f"(>= 55 always; {'reaches' if pair >= 0.85 else 'below'} the 85 of a one-hue mood shot; refs 95.5)")
    if mode == "short" and box:
        sx0, sy0, sx1, sy1 = 48 / 1080, 288 / 1920, 888 / 1080, 1248 / 1920
        ok = box[0] / W >= sx0 and box[1] / H >= sy0 and box[2] / W <= sx1 and box[3] / H <= sy1
        rule("R17", ok, False, f"subject box inside the Shorts safe area x 0.04-0.82, y 0.15-0.65")
    if horizon is not None and mode == "short":
        rule("R18", 0.55 <= horizon <= 0.70, 0.5 <= horizon <= 0.75, f"horizon at {horizon:.2f} of height (0.55-0.70)")
    if mode != "night":
        rule("R22", p50 >= 25, p50 >= 18, f"median {p50:.0f} L* (>= 25 unless truly night)")
    sheet = None
    if True:
        notan = np.digitize(L, [t1, t2]).astype(np.float64)
        notan = (notan * 110 + 20).astype(np.uint8)
        heat = (np.clip(sd / max(peak, 1e-6), 0, 1) * 255).astype(np.uint8)
        a = Image.fromarray(rgb.astype(np.uint8))
        b = Image.fromarray(notan).convert("RGB")
        c = Image.fromarray(np.stack([heat, heat // 3, 255 - heat], -1))
        sheet = Image.new("RGB", (W * 3 + 16, H), "black")
        for i, pic in enumerate((a, b, c)):
            d = ImageDraw.Draw(pic)
            if box:
                d.rectangle(box, outline=(0, 255, 120), width=2)
            d.ellipse((pk[1] - 8, pk[0] - 8, pk[1] + 8, pk[0] + 8), outline=(255, 255, 0), width=2)
            sheet.paste(pic, (i * (W + 8), 0))
    return res, out, sheet


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frames", nargs="+")
    ap.add_argument("--subject", default="")
    ap.add_argument("--mode", default="short", choices=["short", "long", "night", "fog"])
    ap.add_argument("--horizon", type=float)
    ap.add_argument("--caption-band", default="")
    ap.add_argument("--sheet", default="")
    ap.add_argument("--json", default="")
    a = ap.parse_args()
    subj = [float(v) for v in a.subject.split(",")] if a.subject else None
    cb = [float(v) for v in a.caption_band.split(",")] if a.caption_band else None
    allres, sheets = {}, []
    for f in a.frames:
        res, out, sheet = critic(f, subj, a.mode, a.horizon, cb)
        fails = sum(1 for v in res.values() if isinstance(v, dict) and v["status"] == "FAIL")
        print(f"{f}: {fails} FAIL")
        print("\n".join(out))
        allres[f] = res
        sheets.append(sheet)
    if a.sheet and sheets:
        w = max(s.width for s in sheets)
        S = Image.new("RGB", (w, sum(s.height + 8 for s in sheets)), "black")
        y = 0
        for s in sheets:
            S.paste(s, (0, y))
            y += s.height + 8
        S.save(a.sheet)
    if a.json:
        json.dump(allres, open(a.json, "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
