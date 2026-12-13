r"""figure2d.py - posed 2D mannequins for scale figures: a tiny 3D "mannequin" (skeleton + elliptical cross-sections,
all in fractions of stature S) projected orthographically and filled white on black. The same numbers can drive a
Blender skin/loft mesh later. Python + PIL only.

usage: python -I figure2d.py [BACKGROUND.png]      (run it in the folder where the two sheets should be written)
   or: import figure2d; img = figure2d.render(figure2d.back_lookup(), yaw)   -> an 'L' mask at S px per stature

BACKGROUND.png = a 1080x1920 frame with the ground line near y = 1205 (default: background.png in the current
folder). Writes figure_shapes.png (the pose sheet: back_lookup, back_lookup_f, contrapposto_34, walk_contact,
astro_back, astro_side) and figure_closeup.png (figures set on the background with contact shadows).
Rules and sizes: references/figures.md 2 (the study note learning/2026-12-09-agent-figure-drawing.md is a project
file, not bundled).
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import math
from PIL import Image, ImageDraw, ImageFilter

S = 1600                      # px per stature at hi-res (sheet is shown at S/4 = 400 px)
import sys
MARS = sys.argv[1] if len(sys.argv) > 1 else "background.png"  # a 1080x1920 frame; feet near y=1205

# ---------- tiny vector kit ----------
def add(a, b): return (a[0]+b[0], a[1]+b[1], a[2]+b[2])
def sub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def mul(a, k): return (a[0]*k, a[1]*k, a[2]*k)
def dot(a, b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def ln(a): return math.sqrt(dot(a, a))
def nrm(a): l = ln(a) or 1; return mul(a, 1/l)
def lerp(a, b, t): return add(a, mul(sub(b, a), t))
def rx(p, d):  # pitch about lateral x axis (+ = top tips forward, toward +y)
    c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); x, y, z = p
    return (x, y*c + z*s, -y*s + z*c)
def ry(p, d):  # roll about forward y axis (+ = top tips toward +x)
    c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); x, y, z = p
    return (x*c + z*s, y, -x*s + z*c)
def rz(p, d):  # yaw about vertical
    c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); x, y, z = p
    return (x*c - y*s, x*s + y*c, z)

def ik(a, t, l1, l2, pole):
    """two-bone IK: returns middle joint (knee/elbow) and the reached end point"""
    d = sub(t, a); dl = min(ln(d), (l1+l2)*0.9995); dn = nrm(d); t = add(a, mul(dn, dl))
    k = (l1*l1 - l2*l2 + dl*dl) / (2*dl); h = math.sqrt(max(l1*l1 - k*k, 0))
    pp = nrm(sub(pole, mul(dn, dot(pole, dn))))
    return add(add(a, mul(dn, k)), mul(pp, h)), t

def hull(pts):
    pts = sorted(set(pts))
    if len(pts) < 3: return pts
    def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

# ---------- body description (fractions of stature; Drillis & Contini + NASA-STD-3000 averages) ----------
# torso rings: (height z, half-width a, half-depth b, forward offset of ring centre)
TORSO_M = [(.470, .088, .062, -.004), (.505, .100, .068, -.012), (.535, .103, .066, -.010),
           (.585, .093, .058, .000), (.625, .084, .055, .006), (.670, .089, .060, .010),
           (.720, .095, .068, .012), (.760, .099, .066, .006), (.792, .104, .058, -.004),
           (.806, .088, .050, -.008), (.822, .066, .044, -.010), (.838, .046, .040, -.010), (.850, .036, .036, -.010)]
TORSO_F = [(.470, .090, .062, -.006), (.505, .104, .072, -.016), (.535, .105, .068, -.012),
           (.585, .090, .056, .000), (.625, .074, .052, .006), (.670, .080, .058, .010),
           (.715, .088, .076, .018), (.755, .090, .064, .008), (.788, .092, .054, -.004),
           (.804, .080, .046, -.008), (.820, .060, .042, -.010), (.836, .042, .038, -.010), (.850, .033, .033, -.010)]

class Fig:
    def __init__(s): s.rings = []; s.balls = []      # lofts (lists of rings) and spheres
    def sweep(s, pts, radii, step=.006):
        """sphere sweep along a polyline (limbs): like Blender's skin modifier / metaball chain"""
        for i in range(len(pts)-1):
            a, b = pts[i], pts[i+1]; n = max(2, int(ln(sub(b, a))/step))
            for k in range(n+1):
                t = k/n; s.balls.append((lerp(a, b, t), radii[i] + (radii[i+1]-radii[i])*t))
    def loft(s, rings): s.rings.append(rings)

def ring(c, u, w, a, b, n=2.0, N=28):
    out = []
    for k in range(N):
        t = 2*math.pi*k/N; ct, st = math.cos(t), math.sin(t)
        x = a*math.copysign(abs(ct)**(2/n), ct); y = b*math.copysign(abs(st)**(2/n), st)
        out.append(add(c, add(mul(u, x), mul(w, y))))
    return out

def ellipsoid(f, c, frame, a, b, h, n=2.0, k=20):
    """ellipsoid (or rounded box with n>2) as a loft of rings along the frame's up axis"""
    u, w, up = frame; rs = []
    for i in range(k+1):
        t = -1 + 2*i/k; sc = max(math.sqrt(max(1 - abs(t)**n, 0)), .05) if n == 2 else (1 if abs(t) < .85 else .93)
        rs.append(ring(add(c, mul(up, t*h)), u, w, a*sc, b*sc, n))
    f.loft(rs)

def body(sex="m", suit=False, pelvis_x=0, pelvis_z=.530, pelvis_roll=0, chest_roll=0, chest_x=0,
         lean=0, chest_pitch=0, head_pitch=0, head_yaw=0, head_roll=0,
         feet=((.055, 0, 0, 0), (-.055, 0, 0, 0)), hands=None, hair=False):
    """returns Fig in body space: x = figure's left(+)/right(-), y = forward, z = up, ground z=0.
    feet: per leg (x, y, heel_lift_deg, toe_out_deg); leg 0 = left (+x)."""
    f = Fig(); T = TORSO_F if sex == "f" else TORSO_M
    sw = 1.0; K = (lambda r: r*1.22 + .007) if suit else (lambda r: r)     # suit bulk on limbs
    pel = (pelvis_x, 0, pelvis_z)
    def frame_at(z):     # torso frame blends pelvis -> chest
        t = min(max((z - .53) / (.80 - .53), 0), 1)
        roll = pelvis_roll + (chest_roll - pelvis_roll)*t; pit = lean + chest_pitch*t
        u = ry(rx((1, 0, 0), pit), roll); w = ry(rx((0, 1, 0), pit), roll); up = ry(rx((0, 0, 1), pit), roll)
        return u, w, up, t
    def tpos(z, fwd=0., lat=0.):  # point on the torso axis at stature height z
        u, w, up, t = frame_at(z); xo = pelvis_x + (chest_x - pelvis_x)*t
        rel = (0, 0, z - pelvis_z); p = ry(rx(rel, lean + chest_pitch*t*.5), pelvis_roll + (chest_roll-pelvis_roll)*t*.5)
        return add(add(add((xo, 0, pelvis_z), p), mul(w, fwd)), mul(u, lat))
    rings = []
    for z, a, b, o in T:
        u, w, up, t = frame_at(z)
        if suit: a, b = a*1.08 + .010, b*1.2 + .012
        rings.append(ring(tpos(z, o), u, w, a, b))
    f.loft(rings)
    # ---- legs ----
    LTH, LSH = .245, .246                       # thigh, shin (hip joint .53, knee .285, ankle .039)
    for i, (fx, fy, heel, toe_out) in enumerate(feet):
        sg = 1 if i == 0 else -1
        u, w, up, _ = frame_at(.53)
        hip = add(tpos(.515), mul(u, sg*.049))
        ank_t = (fx, fy, .039 + .11*math.sin(math.radians(heel))*0.9)
        knee, ank = ik(hip, ank_t, LTH, LSH, (sg*.15, 1, 0))
        f.sweep([hip, lerp(hip, knee, .45), knee, lerp(knee, ank, .35), ank],
                [K(.047), K(.039), K(.027), K(.031), K(.019)])
        # foot: heel -> ball -> toe, rotated by toe_out and heel lift
        L = .17 if suit else .152; d = rz((0, 1, 0), sg*toe_out)
        hl = math.radians(heel); fwd = (d[0]*math.cos(hl), d[1]*math.cos(hl), -math.sin(hl))
        heelp = add(ank, add(mul(fwd, -.035), (0, 0, -.018)))
        ball = add(heelp, mul(fwd, L*.68)); toep = add(heelp, mul(fwd, L*.92))
        if heel > 0: ball = (ball[0], ball[1], max(ball[2], .012)); toep = (toep[0], toep[1], .01)
        r0 = .030 if suit else .021
        f.sweep([ank, heelp, ball, toep], [K(.021) if not suit else .036, r0, r0*.85, r0*.55])
    # ---- arms (hand targets in body space) ----
    hands = hands or [((.125, .012, .47), (1, -1, 0)), ((-.125, .012, .47), (-1, -1, 0))]
    for i, (tgt, pole) in enumerate(hands):
        sg = 1 if i == 0 else -1; u, w, up, _ = frame_at(.80)
        sh = add(tpos(.784, -.006), mul(u, sg*(.086 if sex == "m" else .078)*(1.12 if suit else 1)))
        el, wr = ik(sh, tgt, .143, .126, pole)
        fd = nrm(sub(wr, el)); tip = add(wr, mul(fd, .095))
        f.sweep([sh, lerp(sh, el, .3), el, lerp(el, wr, .3), wr],
                [K(.027) if not suit else .046, K(.027), K(.020), K(.021), K(.015)])
        f.sweep([wr, lerp(wr, tip, .55), tip], [K(.017), K(.016) if not suit else .03, K(.011)])
    # ---- neck + head / helmet ----
    u, w, up, _ = frame_at(.84)
    nb = tpos(.846, -.010)
    ext = max(head_pitch, 0)*.25                              # part of a look-up is neck (cervical) extension
    piv = add(nb, add(mul(up, .040*math.cos(math.radians(ext))), mul(w, .004 - .040*math.sin(math.radians(ext)))))
    hu, hw, hup = [ry(rz(rx(v, -head_pitch + lean + chest_pitch), head_yaw), head_roll + chest_roll)
                   for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    if suit:
        hc = add(nb, mul(up, .085))      # helmet centre: sphere-ish, neck ring at shoulder line
        ellipsoid(f, add(hc, mul(w, .010)), (u, w, up), .086, .090, .094)
        # PLSS backpack (xEMU-like): top just above shoulders, bottom below waist, 0.40 x 0.25 x 0.62 m
        bc = tpos(.735, -.140); bu, bw, bup, _ = frame_at(.735)
        ellipsoid(f, bc, (bu, bw, bup), .128, .070, .180, n=5)
        dc = tpos(.735, .118); ellipsoid(f, dc, (bu, bw, bup), .060, .030, .032, n=6)   # chest DCM box
    else:
        f.sweep([nb, add(nb, mul(up, .032)), piv], [.034, .031, .030])
        chin = add(piv, add(mul(hup, -.012), mul(hw, .046)))
        f.sweep([add(nb, mul(w, .012)), chin], [.028, .020])      # throat: a diagonal edge when the chin lifts
        hc = add(piv, add(mul(hup, .052), mul(hw, .004)))
        ellipsoid(f, hc, (hu, hw, hup), .044, .053, .064)                       # cranium + face
        ellipsoid(f, add(piv, add(mul(hup, .008), mul(hw, .030))), (hu, hw, hup), .033, .036, .030)  # jaw
        ellipsoid(f, add(piv, add(mul(hup, .050), mul(hw, .060))), (hu, hw, hup), .006, .008, .010)  # nose
        if hair:   # long hair falls straight down (gravity) from the back of the head
            top = add(hc, mul(hw, -.022)); bot = (top[0], top[1] - .006, nb[2] - .045)
            f.sweep([add(hc, mul(hup, .02)), top, bot], [.050, .047, .040])
    return f

def render(f, yaw, W=1.0, H=1.12, scale=S):
    """orthographic camera at -Y looking +Y. yaw: 0 = back view (figure faces away), 180 = front,
    -90 = side facing image right, -45 = 3/4 back, -135 = 3/4 front (facing right)."""
    im = Image.new("L", (int(W*scale), int(H*scale)), 0); d = ImageDraw.Draw(im)
    cx, gy = W*scale/2, H*scale - .05*scale
    P = lambda p: (round(cx + rz(p, yaw)[0]*scale, 1), round(gy - p[2]*scale, 1))
    for lof in f.rings:
        for i in range(len(lof)-1):   # hull of 3 consecutive rings: overlapping pieces, no seams
            d.polygon(hull([P(p) for r in lof[i:i+3] for p in r]), fill=255, outline=255)
    for c, r in f.balls:
        x, y = P(c); rr = r*scale; d.ellipse([x-rr, y-rr, x+rr, y+rr], fill=255)
    return im, (cx, gy)

# ---------- poses ----------
def back_lookup():        # MAIN: viewer behind, person looks up at the sky, weight on right leg
    return body("m", pelvis_x=-.014, pelvis_z=.521, pelvis_roll=-4, chest_roll=2.5, chest_x=-.004,
                lean=-1, chest_pitch=-3, head_pitch=42,
                feet=((.085, .02, 0, 12), (-.050, -.005, 0, 8)),
                hands=[((.138, -.012, .478), (1, -1, 0)), ((-.130, -.004, .470), (-1, -1, 0))])
def back_lookup_f():      # woman, hand shading eyes, hair down
    return body("f", pelvis_x=.016, pelvis_z=.521, pelvis_roll=5, chest_roll=-3, chest_x=.004,
                lean=-1, chest_pitch=-5, head_pitch=28, hair=True,
                feet=((.055, -.01, 0, 10), (-.092, .03, 0, 14)),
                hands=[((.128, .0, .48), (1, -1, 0)), ((-.035, .07, .918), (-1, -.3, -.8))])
def contrapposto_34():    # 3/4 front, weight on figure's right leg, free left knee bent
    return body("m", pelvis_x=-.024, pelvis_z=.521, pelvis_roll=-8, chest_roll=5, chest_x=.000,
                head_roll=-3, head_yaw=-12,
                feet=((.100, .07, 0, 22), (-.040, 0, 0, 8)),
                hands=[((.112, -.025, .585), (1, -.5, -.2)), ((-.128, .04, .49), (-1, -1, 0))])  # left hand on hip
def walk_contact():       # side view, left heel strikes in front, right toe pushes behind
    st = .205               # half step: step length ~0.41 S
    return body("m", pelvis_z=.512, lean=4, chest_pitch=0, head_pitch=-4,
                feet=((.050, st, -18, 0), (-.050, -st, 28, 0)),
                hands=[((.11, -.12, .505), (1, -1, 0)), ((-.11, .115, .53), (-1, -1, 0))])
def astro_back():
    return body("m", suit=True, pelvis_z=.500, lean=3, head_pitch=0,
                feet=((.095, .01, 0, 10), (-.09, -.01, 0, 10)),
                hands=[((.20, .05, .50), (1, -1, 0)), ((-.195, .04, .50), (-1, -1, 0))])
def astro_side():
    return body("m", suit=True, pelvis_z=.492, lean=7,
                feet=((.075, .08, 0, 0), (-.075, -.07, 0, 0)),
                hands=[((.17, .10, .53), (1, -1, 0)), ((-.17, .06, .52), (-1, -1, 0))])

FIGS = [("man, 3/4 back, looking up", back_lookup, -55), ("man, back, looking up", back_lookup, 0),
        ("woman, back, shading eyes", back_lookup_f, -15),
        ("3/4 contrapposto", contrapposto_34, -140), ("walk, contact", walk_contact, -90),
        ("astronaut, back", astro_back, 0), ("astronaut, side", astro_side, -90)]

if __name__ == "__main__":
    ims = [(n,) + render(fn(), yaw) for n, fn, yaw in FIGS]
    # --- sheet: silhouettes at ~400 px stature ---
    tiles = [im.resize((im.width//4, im.height//4), Image.LANCZOS) for _, im, _ in ims]
    sheet = Image.new("L", (sum(t.width for t in tiles) + 20*(len(tiles)+1), tiles[0].height + 40), 0)
    dd = ImageDraw.Draw(sheet); x = 20
    for (n, _, _), t in zip(ims, tiles):
        sheet.paste(t, (x, 0)); dd.text((x + 6, t.height + 10), n, fill=150); x += t.width + 20
    sheet.save("figure_shapes.png")

    # --- Mars: two plates (29 px and 90 px stature), feet on the plain at y ~1205 ---
    base = Image.open(MARS).convert("RGB")
    def place(bg, items, h):
        lum = base.convert("L")
        for (n, im, (cx, gy)), x in items:
            k = h / S
            sm = im.resize((max(1, round(im.width*k)), max(1, round(im.height*k))), Image.BOX)
            feet = 1205; bx = sm.getbbox()
            def darkpx(x0):
                ox, oy = round(x0 - cx*k), round(feet - gy*k)
                return sum(1 for yy in range(oy+bx[1]-1, oy+bx[3]-2) for xx in range(ox+bx[0]-2, ox+bx[2]+2)
                           if lum.getpixel((xx, yy)) < 70)
            for dx in sorted(range(-8, 9), key=abs):      # nearest clean spot (never in front of rocks)
                if darkpx(x + dx) == 0: x += dx; break
            else: print("WARNING rock behind", n, h, "px")
            ox, oy = round(x - cx*k), round(feet - gy*k)
            # soft contact shadow (painters: 'anchor them with a shadow'), slightly wider than the stance
            sw, sh = max(4, bx[2]-bx[0]) * 1.05, max(1.6, h*.045)
            sx, sy = ox + (bx[0]+bx[2])/2, feet - .3
            m = Image.new("L", bg.size, 0); ImageDraw.Draw(m).ellipse([sx-sw/2, sy-sh/2, sx+sw/2, sy+sh/2], fill=150)
            m = m.filter(ImageFilter.GaussianBlur(max(.7, h*.018)))
            bg.paste(Image.new("RGB", bg.size, (40, 28, 22)), (0, 0), m)
            # aerial perspective: the far (small) figure is a little lighter than the near one
            col = (52, 40, 33) if h < 50 else (30, 22, 18)
            bg.paste(Image.new("RGB", sm.size, col), (ox, oy), sm)
        return bg
    xs29 = [690, 716, 742, 768, 880, 910, 940]
    xs90 = [522, 680, 724, 762, 810, 866, 918]
    p29 = place(base.copy(), list(zip(ims, xs29)), 29)
    p90 = place(base.copy(), list(zip(ims, xs90)), 90)
    c29 = p29.crop((650, 1150, 980, 1222)).resize((1320, 288), Image.LANCZOS)
    c90 = p90.crop((490, 1095, 950, 1222)).resize((1320, 364), Image.LANCZOS)
    out = Image.new("RGB", (1320, 288 + 372 + 8), (0, 0, 0)); out.paste(c29, (0, 0)); out.paste(c90, (0, 296))
    out.save("figure_closeup.png")
