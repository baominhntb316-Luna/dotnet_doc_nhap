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
START_MOON = np.deg2rad(-157.0)
REL_ANG_MOON = (ANG_MOON - START_MOON) % (2 * np.pi)
START_ORB = np.deg2rad(-78.0)
REL_ANG_ORB = (ANG_MOON - START_ORB) % (2 * np.pi)

# Distance from beak tip (872, 326) backward along bird's exact flight axis (-35 deg)
UX, UY = 0.819, -0.574
PX, PY = 0.574,  0.819
# Projection from beak (872, 326) backward toward tail (140, 852):
# At beak: 0px; at tail: ~900px
PROJ_FROM_BEAK = (872.0 - xx) * UX + (326.0 - yy) * UY

BG_BASE = np.zeros((H, W, 3), dtype=np.float32)
BG_BASE[:, :] = np.array([13.0, 17.0, 26.0], dtype=np.float32) / 255.0
BG_RADIAL = np.exp(-((np.hypot(xx - 530.0, yy - 490.0) / 390.0) ** 2))
TIP_RADIAL = np.exp(-((np.hypot(xx - 136.0, yy - 357.0) / 115.0) ** 2))

def make_gauss_stamp(radius, soft=True):
    sz = radius * 2 + 1
    gy, gx = np.mgrid[0:sz, 0:sz].astype(np.float32) - radius
    d = np.hypot(gx, gy)
    if soft:
        return np.exp(-((d / max(radius * 0.48, 1.0)) ** 2)).astype(np.float32)
    return np.clip((radius * 0.72 - d) / 1.2, 0.0, 1.0).astype(np.float32)

STAMPS_SOFT = {r: make_gauss_stamp(r, True) for r in (6, 9, 13, 17, 24, 34)}
STAMPS_DOT  = {r: make_gauss_stamp(r, False) for r in (2, 3, 4)}
HALO_STAMP  = make_gauss_stamp(116, True)
FLASH_STAMP = make_gauss_stamp(300, True)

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
for i in range(30):
    ang = (i / 30.0) * 2 * math.pi + rng.uniform(-0.14, 0.14)
    bursts.append((ang, rng.uniform(48, 210), int(rng.choice([2, 3, 4])), bool(rng.random() > 0.50), rng.uniform(0.0, 0.06)))

mini_stars = [
    (734, 804, 22, 34, 1.90, 0.2),
    (618, 886, 16, 24, 2.12, 1.7),
    (836, 610, 15, 23, 2.02, 3.1),
    (242, 230, 17, 26, 2.26, 4.5),
    (406, 170, 12, 18, 2.40, 2.4),
    (778, 742, 12, 18, 2.18, 5.2),
]

COL_GOLD_MOTE = np.array([0.96, 0.85, 0.52], dtype=np.float32)
COL_BLUE_MOTE = np.array([0.79, 0.89, 1.00], dtype=np.float32)
COL_WHITE     = np.array([1.00, 1.00, 1.00], dtype=np.float32)
COL_COMET     = np.array([0.98, 0.93, 0.78], dtype=np.float32)

def get_meteor_pos(t):
    # Faster, higher-power supersonic flying star (0.72s -> 1.06s, 0.34s rocket launch!)
    p = clamp01((t - 0.72) / 0.34)
    prog = p ** 1.85
    curve = 16.0 * math.sin(p * math.pi) * (1.0 - p * 0.5)
    return 62.0 + (872.0 - 62.0) * prog + PX * curve, 908.0 + (326.0 - 908.0) * prog + PY * curve, p

def composite_affine(canvas, layer_rgba, alpha_mul=1.0, dx=0.0, dy=0.0, sx=1.0, sy=1.0, rot_rad=0.0, mask=None):
    if alpha_mul <= 0.002:
        return
    need_warp = (abs(dx) > 0.01 or abs(dy) > 0.01 or abs(sx - 1.0) > 1e-4 or abs(sy - 1.0) > 1e-4 or abs(rot_rad) > 1e-5)
    if need_warp:
        M = cv2.getRotationMatrix2D((512.0, 512.0), -math.degrees(rot_rad), sx)
        M[0, 2] += dx
        M[1, 2] += dy
        warped = cv2.warpAffine(layer_rgba, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0,0,0,0))
    else:
        warped = layer_rgba
    a = warped[..., 3] * alpha_mul
    if mask is not None:
        a = a * mask
    a3 = a[..., None]
    canvas[:] = canvas * (1.0 - a3) + warped[..., :3] * a3

def draw_star(canvas, cx, cy, scale, alpha, halo_scale=1.0, stretch_flight=False):
    if alpha <= 0.004 or scale <= 0.02:
        return
    hsz = max(16, int(round(233 * halo_scale)))
    hs = cv2.resize(HALO_STAMP, (hsz, hsz), interpolation=cv2.INTER_LINEAR) if hsz != 233 else HALO_STAMP
    stamp_add(canvas, cx, cy, hs, COL_WHITE, (0.72 if stretch_flight else 0.52) * alpha)

    sz = max(6, int(round(256 * scale)))
    if stretch_flight:
        # Strong supersonic speed stretch along -35 deg flight vector (padded to avoid clipping)
        pad_sz = max(8, int(round(sz * 1.66)))
        sp_base = cv2.resize(L_star, (sz, sz), interpolation=cv2.INTER_LINEAR)
        c_in = sz / 2.0
        c_out = pad_sz / 2.0
        fa = math.radians(-35.0)
        def R(a):
            c, s = math.cos(a), math.sin(a)
            return np.array([[c,-s,0],[s,c,0],[0,0,1]], dtype=np.float64)
        def T(tx,ty):
            return np.array([[1,0,tx],[0,1,ty],[0,0,1]], dtype=np.float64)
        M3 = T(c_out, c_out) @ R(fa) @ np.array([[1.62,0,0],[0,0.64,0],[0,0,1]]) @ R(-fa) @ T(-c_in, -c_in)
        sp = cv2.warpAffine(sp_base, M3[:2], (pad_sz, pad_sz), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0,0,0,0))
        sz = pad_sz
    else:
        sp = cv2.resize(L_star, (sz, sz), interpolation=cv2.INTER_LINEAR)

    half = sz // 2
    sx0, sy0 = int(round(cx)) - half, int(round(cy)) - half
    dx0, dy0 = max(0, sx0), max(0, sy0)
    dx1, dy1 = min(W, sx0 + sz), min(H, sy0 + sz)
    if dx1 > dx0 and dy1 > dy0:
        sub = sp[dy0 - sy0:dy1 - sy0, dx0 - sx0:dx1 - sx0]
        a = sub[..., 3:4] * alpha
        canvas[dy0:dy1, dx0:dx1] = canvas[dy0:dy1, dx0:dx1] * (1.0 - a) + sub[..., :3] * a

def render_pierce_variant(mode_name, out_mp4, save_stills=False):
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    writer = cv2.VideoWriter(out_mp4, fourcc, FPS, (W, H))

    moon_l = L_smoon if mode_name == "shattered" else L_cmoon
    orb_l  = L_sorb  if mode_name == "shattered" else L_corb
    still_times = {0.94: "01_fast_star_launch", 1.08: "02_pierce_impact", 1.48: "03_bird_forging"}

    for f in range(FRAMES):
        t = f / float(FPS)
        idle_f = ease_in_out_sine((t - 2.05) / 0.95)
        breath = 0.5 + 0.5 * math.sin(t * 0.95)

        # Stronger, crisp damped cinematic camera shake on high-velocity impact (1.055s -> 1.50s)
        sh_x = sh_y = 0.0
        if 1.055 <= t < 1.50:
            st = t - 1.055
            mag = 10.5 * math.exp(-st * 10.0)
            sh_x = math.sin(st * 72.0) * mag
            sh_y = math.cos(st * 59.0 + 0.7) * mag * 0.85

        canvas = BG_BASE + BG_RADIAL[..., None] * np.array([0.52, 0.68, 0.88], dtype=np.float32) * (0.075 + 0.032 * breath)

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

        # Crescent Moon Draw starting at exact upper-left needle tip (-157 deg, 136, 357)
        moon_p = ease_in_out_sine((t - 0.08) / 0.78)
        orb_p  = ease_in_out_sine((t - 0.32) / 0.64)
        recoil = (1.0 + 0.022 * math.exp(-(t - 1.06)*9.0) * math.sin((t - 1.06)*28.0)) if (1.06 <= t < 1.52) else 1.0
        moon_sc = (1.0 + 0.0045 * math.sin(t * 1.05) * idle_f) * recoil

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

        # Shattered floating shards knocked outward on high-velocity star pierce impact at 1.065s!
        if mode_name == "shattered":
            sh_a = ease_out_cubic((t - 1.065) / 0.78)
            if sh_a > 0.002:
                b_out = 1.0 - ease_out_quart((t - 1.065) / 0.88)
                for l_im, ax, ay, spd, ph, sd, am in [
                    (L_sfar,   5.0, 5.5, 0.85, 0.4, 1.0 - 0.0624*b_out, sh_a),
                    (L_smid,   3.4, 3.8, 1.05, 1.8, 1.0 - 0.0429*b_out, sh_a),
                    (L_snear,  2.0, 2.2, 1.25, 3.0, 1.0 - 0.0273*b_out, sh_a),
                    (L_sgleam, 2.8, 3.0, 1.45, 4.2, 1.0 - 0.0351*b_out, sh_a * (0.76 + 0.24 * math.sin(t * 2.3))),
                ]:
                    ox = math.sin(t * spd + ph) * ax * idle_f
                    oy = math.cos(t * spd * 0.82 + ph) * ay * idle_f
                    composite_affine(canvas, l_im, alpha_mul=am, dx=ox, dy=oy, sx=sd, sy=sd)

        # 1) Blazing Supersonic Star Comet Trail Ribbon (0.72s -> 1.42s)
        if 0.72 <= t < 1.42:
            tf = 1.0 if t < 1.06 else ((1.0 - clamp01((t - 1.06) / 0.36)) ** 1.6)
            for i in range(28, 0, -1):
                ts = t - i * 0.009
                if 0.72 <= ts <= 1.06:
                    mx, my, _ = get_meteor_pos(ts)
                    frac = 1.0 - (i / 28.0)
                    rk = 34 if frac > 0.72 else (24 if frac > 0.45 else (17 if frac > 0.22 else 9))
                    stamp_add(canvas, mx, my, STAMPS_SOFT[rk], COL_COMET, (frac ** 1.5) * 0.60 * tf)

        # 2) Bird Materializing from BEAK (872, 326) -> TAIL (140, 852) during 1.06s -> 1.88s!
        bird_dx = (UX * math.sin(t * 1.48) * 3.5 + PX * math.cos(t * 1.08) * 2.3) * idle_f
        bird_dy = (UY * math.sin(t * 1.48) * 3.5 + PY * math.cos(t * 1.08) * 2.3) * idle_f
        bird_rot = math.sin(t * 1.22) * 0.011 * idle_f
        tail_dx = (UX * math.sin(t * 1.48 - 0.35) * 3.9 + PX * math.cos(t * 1.08 - 0.35) * 2.6) * idle_f
        tail_dy = (UY * math.sin(t * 1.48 - 0.35) * 3.9 + PY * math.cos(t * 1.08 - 0.35) * 2.6) * idle_f
        tail_rot = math.sin(t * 1.22 - 0.35) * 0.013 * idle_f

        forge_p = ease_in_out_sine((t - 1.06) / 0.82)
        tail_fp = ease_in_out_sine((t - 1.54) / 0.48)

        if tail_fp > 0.002:
            if tail_fp < 0.999:
                reach_t = 420.0 + 540.0 * tail_fp
                t_mask = np.clip((reach_t - PROJ_FROM_BEAK) / 36.0, 0.0, 1.0)
                composite_affine(canvas, L_tail, alpha_mul=clamp01(tail_fp * 1.8), dx=tail_dx, dy=tail_dy, rot_rad=tail_rot, mask=t_mask)
            else:
                composite_affine(canvas, L_tail, alpha_mul=1.0, dx=tail_dx, dy=tail_dy, rot_rad=tail_rot)

        if forge_p > 0.002:
            if forge_p < 0.999:
                reach_b = 925.0 * forge_p
                b_mask = np.clip((reach_b - PROJ_FROM_BEAK) / 42.0, 0.0, 1.0)
                composite_affine(canvas, L_bird, alpha_mul=clamp01(forge_p * 2.2), dx=bird_dx, dy=bird_dy, rot_rad=bird_rot, mask=b_mask)
                # Luminous starlight forging seam gliding cleanly from beak -> tail!
                fx, fy = 872.0 - UX * reach_b, 326.0 - UY * reach_b
                sf = math.sin(forge_p * math.pi)
                draw_star(canvas, fx, fy, 0.42 * sf + 0.08, sf * 0.82, halo_scale=0.65)
            else:
                composite_affine(canvas, L_bird, alpha_mul=1.0, dx=bird_dx, dy=bird_dy, rot_rad=bird_rot)

        # Beat 3 Moonlight Sheen Sweep (1.85s -> 2.85s + periodic idle)
        sheen_pos, sheen_str = -1.0, 0.0
        if 1.85 <= t <= 2.85:
            sheen_pos = ease_in_out_sine((t - 1.85) / 1.00)
            sheen_str = 0.58 * math.sin(sheen_pos * math.pi)
        elif t > 3.75:
            cyc = ((t - 3.75) % 4.4) / 1.45
            if 0.0 <= cyc <= 1.0:
                sheen_pos = ease_in_out_sine(cyc)
                sheen_str = 0.28 * math.sin(sheen_pos * math.pi)
        if sheen_str > 0.005:
            sx = -220.0 + sheen_pos * 1480.0
            band = np.exp(-(((xx + yy * 0.35) - sx) / 125.0) ** 2) * sheen_str
            logo_pres = np.clip(moon_l[..., 3] + L_bird[..., 3], 0.0, 1.0)
            canvas += (band * logo_pres)[..., None] * np.array([0.92, 0.96, 1.0], dtype=np.float32) * (1.0 - canvas * 0.35)

        # Brief sharp launch-charge glint at (76, 898) right before rocket launch (0.64s -> 0.74s)
        cR, sR = math.cos(bird_rot), math.sin(bird_rot)
        star_x = 512.0 + bird_dx + (872.0 - 512.0) * cR - (326.0 - 512.0) * sR
        star_y = 512.0 + bird_dy + (872.0 - 512.0) * sR + (326.0 - 512.0) * cR

        if 0.64 <= t < 0.74:
            cp = (t - 0.64) / 0.10
            gl = math.sin(cp * math.pi)
            draw_star(canvas, 76.0, 898.0, 0.54 * gl + 0.06, gl * 0.90, halo_scale=0.65 * gl + 0.12)

        # Supersonic Flying Star Meteor (0.72s -> 1.06s) -> Piercing Impact & Anchored Star (1.06s -> 9.0s)
        if 0.72 <= t < 1.06:
            mx, my, mp = get_meteor_pos(t)
            app = clamp01((t - 0.72) / 0.06)
            sc = 0.65 + 0.55 * mp
            draw_star(canvas, mx, my, sc, app, halo_scale=sc * 1.15, stretch_flight=True)

        if t >= 1.06:
            st = t - 1.06
            if st < 0.36:
                fl = ((1.0 - st / 0.36) ** 2.0) * 0.70
                stamp_add(canvas, star_x, star_y, FLASH_STAMP, COL_WHITE, fl)

            for r_del, r_max, r_ma in ((0.0, 294.0, 0.50), (0.10, 196.0, 0.30)):
                rt = st - r_del
                if 0.0 < rt < 1.22:
                    rp = ease_out_cubic(rt / 1.22)
                    rad_r = 10.0 + rp * r_max
                    rw = max(1.0, 3.6 * (1.0 - rp))
                    x0, x1 = max(0, int(star_x - rad_r - 6)), min(W, int(star_x + rad_r + 6))
                    y0, y1 = max(0, int(star_y - rad_r - 6)), min(H, int(star_y + rad_r + 6))
                    if x1 > x0 and y1 > y0:
                        d_r = np.abs(np.hypot(xx[y0:y1, x0:x1] - star_x, yy[y0:y1, x0:x1] - star_y) - rad_r)
                        rm = np.clip((rw - d_r) / rw, 0.0, 1.0) * ((1.0 - rp) * r_ma)
                        canvas[y0:y1, x0:x1] += rm[..., None] * np.array([0.88, 0.94, 1.0], dtype=np.float32)

            if st < 1.55:
                for bang, bspd, br_k, bis_g, bdel in bursts:
                    bt = st - bdel
                    if 0.0 < bt < 1.40:
                        bp = ease_out_cubic(bt / 1.40)
                        stamp_add(canvas, star_x + math.cos(bang)*bspd*1.18*bp, star_y + math.sin(bang)*bspd*1.18*bp,
                                  STAMPS_DOT[br_k], COL_GOLD_MOTE if bis_g else COL_WHITE, (1.0 - bp) * 0.85)

            star_sc = (1.36 - 0.36 * ease_out_cubic(st / 0.36)) if st < 0.36 else (1.0 + 0.05 * math.exp(-(st - 0.36)*5.0) + 0.06 * math.sin(t * 2.0) * idle_f)
            h_sc = 1.0 + 0.14 * math.sin(t * 2.0) * idle_f + 0.85 * math.exp(-st * 4.0)
            draw_star(canvas, star_x, star_y, star_sc, 1.0, halo_scale=h_sc)

        # Mini twinkling stars
        if mode_name == "shattered":
            for msx, msy, mrx, mry, mdel, mph in mini_stars:
                if t >= mdel:
                    mt = t - mdel
                    app = ease_out_cubic(mt / 0.48)
                    tw = 0.48 + 0.52 * (0.5 + 0.5 * math.sin(t * 2.1 + mph))
                    sc = (mrx / 64.0) * app * (0.76 + 0.30 * tw)
                    draw_star(canvas, msx, msy, sc, app * (0.62 + 0.38 * tw), halo_scale=max(0.22, sc * 1.15))

        # Apply subtle damped camera shake cleanly to final frame
        if abs(sh_x) > 0.05 or abs(sh_y) > 0.05:
            M_sh = np.array([[1.0, 0.0, sh_x], [0.0, 1.0, sh_y]], dtype=np.float32)
            canvas = cv2.warpAffine(canvas, M_sh, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

        bgr = np.clip(canvas[:, :, ::-1] * 255.0, 0, 255).astype(np.uint8)
        writer.write(bgr)

        if save_stills:
            for st_t, tag in still_times.items():
                if abs(t - st_t) < (0.5 / FPS):
                    cv2.imwrite(os.path.join(BASE, f"_pierce_check_{tag}.jpg"), bgr, [cv2.IMWRITE_JPEG_QUALITY, 94])

    writer.release()
    print("Rendered NEW Pierce MP4:", out_mp4)

render_pierce_variant("shattered", os.path.join(BASE, "logo_shattered_pierce_anim.mp4"), save_stills=True)
render_pierce_variant("clean",     os.path.join(BASE, "logo_clean_pierce_anim.mp4"),     save_stills=False)
