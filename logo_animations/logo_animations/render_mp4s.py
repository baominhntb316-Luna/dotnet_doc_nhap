import os
import math
import numpy as np
import cv2
from PIL import Image

BASE = r"D:\AI_temp_tool\logo_animations"
LAYERS = os.path.join(BASE, "layers")
FPS = 60
DUR = 9.0
FRAMES = int(FPS * DUR)  # 540 frames
W, H = 1024, 1024

def load_rgba(name):
    return np.array(Image.open(os.path.join(LAYERS, f"{name}.png")).convert("RGBA")).astype(np.float32) / 255.0

L_bird   = load_rgba("bird")
L_tail   = load_rgba("tail_extras")
L_star   = load_rgba("star_sprite")
L_cmoon  = load_rgba("clean_moon")
L_corb   = load_rgba("clean_orbit")
L_smoon  = load_rgba("shattered_moon")
L_sorb   = load_rgba("shattered_orbit")
L_snear  = load_rgba("shards_near")
L_smid   = load_rgba("shards_mid")
L_sfar   = load_rgba("shards_far")
L_sgleam = load_rgba("shards_gleam")

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
ANG_MOON = np.arctan2(yy - 514.0, xx - 496.0)
START_MOON = np.deg2rad(-157.0)  # EXACT upper-left needle tip (136, 357)
REL_ANG_MOON = (ANG_MOON - START_MOON) % (2 * np.pi)
START_ORB = np.deg2rad(-78.0)
REL_ANG_ORB = (ANG_MOON - START_ORB) % (2 * np.pi)

BG_BASE = np.zeros((H, W, 3), dtype=np.float32)
BG_BASE[:, :] = np.array([13.0, 17.0, 26.0], dtype=np.float32) / 255.0
BG_RADIAL = np.exp(-((np.hypot(xx - 530.0, yy - 490.0) / 390.0) ** 2))
TIP_RADIAL = np.exp(-((np.hypot(xx - 136.0, yy - 357.0) / 115.0) ** 2))

# Precompute clean bokeh/dot Gaussian stamps for blazing-fast rendering
def make_gauss_stamp(radius, soft=True):
    sz = radius * 2 + 1
    gy, gx = np.mgrid[0:sz, 0:sz].astype(np.float32) - radius
    d = np.hypot(gx, gy)
    if soft:
        return np.exp(-((d / max(radius * 0.48, 1.0)) ** 2)).astype(np.float32)
    return np.clip((radius * 0.72 - d) / 1.2, 0.0, 1.0).astype(np.float32)

STAMPS_SOFT = {r: make_gauss_stamp(r, True) for r in (6, 9, 13, 17)}
STAMPS_DOT  = {r: make_gauss_stamp(r, False) for r in (2, 3, 4, 5)}

def stamp_add(canvas, cx, cy, stamp, color_rgb, alpha):
    if alpha <= 0.004:
        return
    r = stamp.shape[0] // 2
    ix, iy = int(round(cx)), int(round(cy))
    x0, y0 = ix - r, iy - r
    x1, y1 = x0 + stamp.shape[1], y0 + stamp.shape[0]
    dx0, dy0 = max(0, x0), max(0, y0)
    dx1, dy1 = min(W, x1), min(H, y1)
    if dx1 > dx0 and dy1 > dy0:
        sub = stamp[dy0 - y0:dy1 - y0, dx0 - x0:dx1 - x0] * alpha
        canvas[dy0:dy1, dx0:dx1] += sub[..., None] * color_rgb

def clamp01(x): return 0.0 if x < 0.0 else (1.0 if x > 1.0 else x)
def ease_out_cubic(t): t = clamp01(t); return 1.0 - (1.0 - t) ** 3
def ease_out_quart(t): t = clamp01(t); return 1.0 - (1.0 - t) ** 4
def ease_in_out_sine(t): t = clamp01(t); return -(math.cos(math.pi * t) - 1.0) * 0.5
def ease_in_out_cubic(t):
    t = clamp01(t)
    return 4*t*t*t if t < 0.5 else 1.0 - ((-2*t + 2)**3) * 0.5
def ease_out_back_soft(t):
    t = clamp01(t)
    c1, c3 = 1.25, 2.25
    return 1.0 + c3 * ((t - 1.0)**3) + c1 * ((t - 1.0)**2)

rng = np.random.default_rng(202612)
motes = []
for _ in range(72):
    is_b = bool(rng.random() > 0.80)
    rad_k = int(rng.choice([6, 9, 13, 17])) if is_b else int(rng.choice([2, 3, 4]))
    motes.append((
        rng.uniform(0, W), rng.uniform(0, H), rad_k,
        rng.uniform(7, 23), -rng.uniform(5, 18),
        rng.uniform(0, 2*math.pi), rng.uniform(1.1, 3.4),
        bool(rng.random() > 0.60), is_b
    ))

bursts = []
for i in range(26):
    ang = (i / 26.0) * 2 * math.pi + rng.uniform(-0.14, 0.14)
    bursts.append((ang, rng.uniform(42, 175), int(rng.choice([2, 3, 4])), bool(rng.random() > 0.52), rng.uniform(0.0, 0.08)))

mini_stars = [
    (734, 804, 22, 34, 1.76, 0.2),
    (618, 886, 16, 24, 1.98, 1.7),
    (836, 610, 15, 23, 1.88, 3.1),
    (242, 230, 17, 26, 2.12, 4.5),
    (406, 170, 12, 18, 2.26, 2.4),
    (778, 742, 12, 18, 2.04, 5.2),
]

COL_GOLD_MOTE = np.array([0.96, 0.85, 0.52], dtype=np.float32)
COL_BLUE_MOTE = np.array([0.79, 0.89, 1.00], dtype=np.float32)
COL_WHITE     = np.array([1.00, 1.00, 1.00], dtype=np.float32)

# Precompute halo stamp (radius 116)
HALO_STAMP = make_gauss_stamp(116, True)

def compute_bird_pose(t, lag_sec, idle_f):
    ux, uy = 0.819, -0.574
    px, py = 0.574,  0.819
    t_rel = t - (0.62 + lag_sec)
    dur = 0.76
    p = clamp01(t_rel / dur)

    fwd = 1.0 - ((1.0 - p) ** 3.6)
    settle_w = math.sin(((p - 0.68) / 0.32) * math.pi) * 6.5 * (1.0 - p * 0.3) if p > 0.68 else 0.0
    post_s = math.exp(-(t_rel - dur) * 3.6) * math.sin((t_rel - dur) * 4.4) * 4.4 if t_rel > dur else 0.0
    along = -245.0 * (1.0 - fwd) + settle_w + post_s

    arc_dip = 38.0 * ((1.0 - p) ** 1.7) * math.sin(p * math.pi * 0.94 + 0.18) - 8.0 * (math.sin(p * math.pi) ** 2)
    bank = (-0.155 * ((1.0 - p) ** 2.0) + 0.028 * math.sin(p * math.pi) * p)
    if t_rel > dur:
        bank += math.exp(-(t_rel - dur) * 3.8) * math.sin((t_rel - dur) * 4.0) * 0.014

    spd_p = math.sin(p * math.pi) ** 1.3
    base_s = 0.90 + 0.10 * ease_out_cubic(p)
    sc_along = base_s * (1.0 + 0.058 * spd_p)
    sc_perp  = base_s * (1.0 - 0.040 * spd_p)

    ph_lag = lag_sec * 3.8
    idle_a = math.sin(t * 1.48 - ph_lag) * 3.5 * idle_f
    idle_p = math.cos(t * 1.08 - ph_lag) * 2.3 * idle_f
    idle_r = math.sin(t * 1.22 - ph_lag) * 0.011 * idle_f

    dx = ux * (along + idle_a) + px * (arc_dip + idle_p)
    dy = uy * (along + idle_a) + py * (arc_dip + idle_p)
    alpha = ease_out_cubic(t_rel / 0.24)
    return dx, dy, bank + idle_r, sc_along, sc_perp, alpha

def composite_affine(canvas, layer_rgba, alpha_mul=1.0, dx=0.0, dy=0.0, sx=1.0, sy=1.0, rot_rad=0.0, axis_ang=0.0, mask=None):
    if alpha_mul <= 0.002:
        return
    need_warp = (abs(dx) > 0.01 or abs(dy) > 0.01 or abs(sx - 1.0) > 1e-4 or abs(sy - 1.0) > 1e-4 or abs(rot_rad) > 1e-5)
    if need_warp:
        # Build exact 2x3 affine matrix around center (512, 512): T(512+dx,512+dy) * R(rot) * R(axis) * S(sx,sy) * R(-axis) * T(-512,-512)
        def R(a):
            c, s = math.cos(a), math.sin(a)
            return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], dtype=np.float64)
        def T(tx, ty):
            return np.array([[1, 0, tx], [0, 1, ty], [0, 0, 1]], dtype=np.float64)
        S_m = np.array([[sx, 0, 0], [0, sy, 0], [0, 0, 1]], dtype=np.float64)
        M3 = T(512.0 + dx, 512.0 + dy) @ R(rot_rad) @ R(axis_ang) @ S_m @ R(-axis_ang) @ T(-512.0, -512.0)
        warped = cv2.warpAffine(layer_rgba, M3[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0,0,0,0))
    else:
        warped = layer_rgba
    a = warped[..., 3] * alpha_mul
    if mask is not None:
        a = a * mask
    a3 = a[..., None]
    canvas[:] = canvas * (1.0 - a3) + warped[..., :3] * a3

def draw_star(canvas, cx, cy, scale, alpha, halo_scale=1.0):
    if alpha <= 0.004 or scale <= 0.02:
        return
    hsz = max(16, int(round(233 * halo_scale)))
    if hsz != 233:
        hs = cv2.resize(HALO_STAMP, (hsz, hsz), interpolation=cv2.INTER_LINEAR)
    else:
        hs = HALO_STAMP
    stamp_add(canvas, cx, cy, hs, COL_WHITE, 0.48 * alpha)

    sz = max(4, int(round(256 * scale)))
    sp = cv2.resize(L_star, (sz, sz), interpolation=cv2.INTER_LINEAR)
    half = sz // 2
    sx0, sy0 = int(round(cx)) - half, int(round(cy)) - half
    dx0, dy0 = max(0, sx0), max(0, sy0)
    dx1, dy1 = min(W, sx0 + sz), min(H, sy0 + sz)
    if dx1 > dx0 and dy1 > dy0:
        sub = sp[dy0 - sy0:dy1 - sy0, dx0 - sx0:dx1 - sx0]
        a = sub[..., 3:4] * alpha
        canvas[dy0:dy1, dx0:dx1] = canvas[dy0:dy1, dx0:dx1] * (1.0 - a) + sub[..., :3] * a

def render_variant(mode_name, out_mp4, save_stills=False):
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    writer = cv2.VideoWriter(out_mp4, fourcc, FPS, (W, H))

    moon_l = L_smoon if mode_name == "shattered" else L_cmoon
    orb_l  = L_sorb  if mode_name == "shattered" else L_corb
    flight_ang = math.radians(-35.0)
    still_times = {0.42: "01_top_tip_start", 1.75: "02_bird_curved_swoop", 2.58: "03_star_climax", 3.65: "04_moonlight_shimmer"}

    for f in range(FRAMES):
        t = f / float(FPS)
        breath = 0.5 + 0.5 * math.sin(t * 0.95)
        canvas = BG_BASE + BG_RADIAL[..., None] * np.array([0.52, 0.68, 0.88], dtype=np.float32) * (0.075 + 0.032 * breath)

        # Soft glow right at upper-left needle tip (136, 357) as moon awakens!
        if t < 0.65:
            tga = math.sin(clamp01(t / 0.14) * math.pi * 0.5) * ((1.0 - clamp01(t / 0.65)) ** 1.8) * 0.56
            canvas += TIP_RADIAL[..., None] * np.array([0.85, 0.93, 1.0], dtype=np.float32) * tga

        # Ambient stardust & bokeh
        m_in = ease_out_cubic(t / 0.55)
        for mx, my, mr, mvx, mvy, mph, mspd, is_g, is_b in motes:
            px = (mx + mvx * t) % (W + 40) - 20
            py = (my + mvy * t) % (H + 40) - 20
            tw = 0.30 + 0.70 * (0.5 + 0.5 * math.sin(t * mspd + mph))
            a = (0.13 if is_b else 0.48) * tw * m_in
            stamp_add(canvas, px, py, STAMPS_SOFT[mr] if is_b else STAMPS_DOT[mr],
                      COL_GOLD_MOTE if is_g else COL_BLUE_MOTE, a)

        # Crescent Moon Reveal starting strictly at upper-left needle tip (-157 deg, 136, 357)
        moon_p = ease_in_out_sine((t - 0.08) / 1.00)
        orb_p  = ease_in_out_sine((t - 0.42) / 0.83)
        idle_f = ease_in_out_sine((t - 1.55) / 0.95)
        moon_sc = 1.0 + 0.0045 * math.sin(t * 1.05) * idle_f

        if moon_p > 0.001:
            sweep = np.deg2rad(278.5) * moon_p
            m_mask = np.clip((sweep - REL_ANG_MOON) / 0.09, 0.0, 1.0) if moon_p < 0.999 else None
            composite_affine(canvas, moon_l, alpha_mul=clamp01(moon_p * 3.0), sx=moon_sc, sy=moon_sc, mask=m_mask)
            if moon_p < 0.99:
                tip_ang = START_MOON + sweep
                ft = math.sin(min(1.0, moon_p / 0.12) * math.pi * 0.5) * ((1.0 - moon_p) ** 0.55)
                draw_star(canvas, 496 + math.cos(tip_ang)*380, 514 + math.sin(tip_ang)*380,
                          0.34 * ft + 0.08, ft * 0.92, halo_scale=0.55)

        if orb_p > 0.001:
            osweep = np.deg2rad(132.0) * orb_p
            o_mask = np.clip((osweep - REL_ANG_ORB) / 0.09, 0.0, 1.0) if orb_p < 0.999 else None
            composite_affine(canvas, orb_l, alpha_mul=clamp01(orb_p * 1.8), mask=o_mask)

        # Shattered floating crystal shards
        if mode_name == "shattered":
            sh_a = ease_in_out_sine((t - 1.65) / 0.85)
            if sh_a > 0.002:
                b_out = 1.0 - ease_out_quart((t - 1.65) / 0.95)
                for l_im, ax, ay, spd, ph, sd, am in [
                    (L_sfar,   5.0, 5.5, 0.85, 0.4, 1.0 - 0.026*b_out, sh_a),
                    (L_smid,   3.4, 3.8, 1.05, 1.8, 1.0 - 0.018*b_out, sh_a),
                    (L_snear,  2.0, 2.2, 1.25, 3.0, 1.0 - 0.012*b_out, sh_a),
                    (L_sgleam, 2.8, 3.0, 1.45, 4.2, 1.0 - 0.016*b_out, sh_a * (0.76 + 0.24 * math.sin(t * 2.3))),
                ]:
                    ox = math.sin(t * spd + ph) * ax * idle_f
                    oy = math.cos(t * spd * 0.82 + ph) * ay * idle_f
                    composite_affine(canvas, l_im, alpha_mul=am, dx=ox, dy=oy, sx=sd, sy=sd)

        # Punchy Curved Swooping Bird + 65ms Lagged Tail
        bdx, bdy, brot, bsa, bsp, ba = compute_bird_pose(t, 0.0, idle_f)
        tdx, tdy, trot, tsa, tsp, ta = compute_bird_pose(t, 0.065, idle_f)
        if ta > 0.002:
            composite_affine(canvas, L_tail, alpha_mul=ta, dx=tdx, dy=tdy, sx=tsa, sy=tsp, rot_rad=trot, axis_ang=flight_ang)
        if ba > 0.002:
            composite_affine(canvas, L_bird, alpha_mul=ba, dx=bdx, dy=bdy, sx=bsa, sy=bsp, rot_rad=brot, axis_ang=flight_ang)

        # Beat 3 + Periodic Idle Moonlight Sheen Sweep
        sheen_pos, sheen_str = -1.0, 0.0
        if 1.68 <= t <= 2.68:
            sheen_pos = ease_in_out_sine((t - 1.68) / 1.00)
            sheen_str = 0.58 * math.sin(sheen_pos * math.pi)
        elif t > 3.6:
            cyc = ((t - 3.6) % 4.4) / 1.45
            if 0.0 <= cyc <= 1.0:
                sheen_pos = ease_in_out_sine(cyc)
                sheen_str = 0.28 * math.sin(sheen_pos * math.pi)
        if sheen_str > 0.005:
            sx = -220.0 + sheen_pos * 1480.0
            band = np.exp(-(((xx + yy * 0.35) - sx) / 125.0) ** 2) * sheen_str
            logo_pres = np.clip(moon_l[..., 3] + L_bird[..., 3], 0.0, 1.0)
            canvas += (band * logo_pres)[..., None] * np.array([0.92, 0.96, 1.0], dtype=np.float32) * (1.0 - canvas * 0.35)

        # Pure-white Beak-Tip Star Ignition at t = 1.34s
        cR, sR = math.cos(brot), math.sin(brot)
        star_x = 512.0 + bdx + (872.0 - 512.0) * cR - (326.0 - 512.0) * sR
        star_y = 512.0 + bdy + (872.0 - 512.0) * sR + (326.0 - 512.0) * cR
        if t >= 1.34:
            st = t - 1.34
            for r_del, r_max, r_ma in ((0.0, 200.0, 0.45), (0.12, 132.0, 0.26)):
                rt = st - r_del
                if 0.0 < rt < 1.20:
                    rp = ease_out_cubic(rt / 1.20)
                    rad_r = 10.0 + rp * r_max
                    rw = max(1.0, 3.2 * (1.0 - rp))
                    x0, x1 = max(0, int(star_x - rad_r - 6)), min(W, int(star_x + rad_r + 6))
                    y0, y1 = max(0, int(star_y - rad_r - 6)), min(H, int(star_y + rad_r + 6))
                    if x1 > x0 and y1 > y0:
                        d_r = np.abs(np.hypot(xx[y0:y1, x0:x1] - star_x, yy[y0:y1, x0:x1] - star_y) - rad_r)
                        rm = np.clip((rw - d_r) / rw, 0.0, 1.0) * ((1.0 - rp) * r_ma)
                        canvas[y0:y1, x0:x1] += rm[..., None] * np.array([0.86, 0.93, 1.0], dtype=np.float32)

            if st < 1.5:
                for bang, bspd, br_k, bis_g, bdel in bursts:
                    bt = st - bdel
                    if 0.0 < bt < 1.35:
                        bp = ease_out_cubic(bt / 1.35)
                        stamp_add(canvas, star_x + math.cos(bang)*bspd*bp, star_y + math.sin(bang)*bspd*bp,
                                  STAMPS_DOT[br_k], COL_GOLD_MOTE if bis_g else COL_WHITE, (1.0 - bp) * 0.80)

            star_sc = (ease_out_back_soft(st / 0.38) * 1.05) if st < 0.38 else (1.0 + 0.05 * math.exp(-(st - 0.38)*5.0) + 0.06 * math.sin(t * 2.0) * idle_f)
            star_a = clamp01(st / 0.12)
            h_sc = 1.0 + 0.14 * math.sin(t * 2.0) * idle_f + 0.62 * math.exp(-st * 4.2)
            draw_star(canvas, star_x, star_y, star_sc, star_a, halo_scale=h_sc)

        # Mini twinkling stars
        if mode_name == "shattered":
            for msx, msy, mrx, mry, mdel, mph in mini_stars:
                if t >= mdel:
                    mt = t - mdel
                    app = ease_out_cubic(mt / 0.55)
                    tw = 0.48 + 0.52 * (0.5 + 0.5 * math.sin(t * 2.1 + mph))
                    sc = (mrx / 64.0) * app * (0.76 + 0.30 * tw)
                    draw_star(canvas, msx, msy, sc, app * (0.62 + 0.38 * tw), halo_scale=max(0.22, sc * 1.15))

        bgr = np.clip(canvas[:, :, ::-1] * 255.0, 0, 255).astype(np.uint8)
        writer.write(bgr)

        if save_stills:
            for st_t, tag in still_times.items():
                if abs(t - st_t) < (0.5 / FPS):
                    cv2.imwrite(os.path.join(BASE, f"_v2_check_{tag}.jpg"), bgr, [cv2.IMWRITE_JPEG_QUALITY, 94])

    writer.release()
    print("Rendered 12s MP4:", out_mp4)

render_variant("shattered", os.path.join(BASE, "logo_shattered_moonlight_anim.mp4"), save_stills=False)
render_variant("clean",     os.path.join(BASE, "logo_clean_moonlight_anim.mp4"),     save_stills=False)
