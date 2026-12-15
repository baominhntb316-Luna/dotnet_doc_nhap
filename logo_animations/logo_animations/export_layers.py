import os
import numpy as np
import cv2
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt

OUT_DIR = r"D:\AI_temp_tool\logo_animations\layers"
os.makedirs(OUT_DIR, exist_ok=True)

src_path = r"D:\AI_temp_tool\studio_logo_moon_bow_dart_minimal.jpg"
img = Image.open(src_path).convert("RGB")
arr = np.array(img).astype(np.float32)
h, w, _ = arr.shape
bg = arr[10, 10]
diff = np.linalg.norm(arr - bg, axis=2)
fg_mask = diff > 22

n, lbl, stats, _ = cv2.connectedComponentsWithStats(fg_mask.astype(np.uint8))
bird_idx = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
bird_only = (lbl == bird_idx)

tail_extras = np.zeros((h, w), dtype=bool)
for i in range(1, n):
    if i == bird_idx:
        continue
    area = stats[i, cv2.CC_STAT_AREA]
    x0, y0 = stats[i, 0], stats[i, 1]
    if 300 < area < 6000 and x0 < 400 and y0 > 550:
        tail_extras |= (lbl == i)

rb_diff = arr[:, :, 0] - arr[:, :, 2]
gold_mask = bird_only & (rb_diff > 60.0)
ng, lg, sg, _ = cv2.connectedComponentsWithStats((gold_mask.astype(np.uint8) * 255))
clean_gold = np.zeros_like(gold_mask)
for i in range(1, ng):
    if sg[i, cv2.CC_STAT_AREA] >= 25:
        clean_gold |= (lg == i)
strong_white = bird_only & (arr[:, :, 0] > 215) & (arr[:, :, 1] > 215) & (arr[:, :, 2] > 205)
gold_dil = cv2.dilate((clean_gold.astype(np.uint8) * 255), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))) > 0
clean_gold = clean_gold | (gold_dil & (~strong_white))

yy_idx, xx_idx = np.mgrid[0:h, 0:w]
head_box = (xx_idx >= 690) & (xx_idx <= 780) & (yy_idx >= 330) & (yy_idx <= 405)
br_diff = arr[:, :, 2] - arr[:, :, 0]
eye_mask = bird_only & head_box & (br_diff > 18.0)

def catmull_rom_chain(pts, closed=False, samples_per_seg=12):
    pts = np.asarray(pts, dtype=np.float64)
    np_len = len(pts)
    if np_len < 2:
        return pts
    if np_len == 2:
        t = np.linspace(0, 1, samples_per_seg, endpoint=not closed)[:, None]
        return pts[0] * (1 - t) + pts[1] * t
    if closed:
        ext = np.vstack([pts[-1:], pts, pts[:2]])
        num_segs = np_len
    else:
        ext = np.vstack([(2*pts[0]-pts[1])[None], pts, (2*pts[-1]-pts[-2])[None]])
        num_segs = np_len - 1
    out = []
    for i in range(num_segs):
        p0, p1, p2, p3 = ext[i], ext[i+1], ext[i+2], ext[i+3]
        t0 = 0.0
        t1 = t0 + max(np.linalg.norm(p1 - p0), 1e-4) ** 0.5
        t2 = t1 + max(np.linalg.norm(p2 - p1), 1e-4) ** 0.5
        t3 = t2 + max(np.linalg.norm(p3 - p2), 1e-4) ** 0.5
        for t in np.linspace(t1, t2, samples_per_seg, endpoint=False):
            A1 = (t1 - t)/(t1 - t0)*p0 + (t - t0)/(t1 - t0)*p1
            A2 = (t2 - t)/(t2 - t1)*p1 + (t - t1)/(t2 - t1)*p2
            A3 = (t3 - t)/(t3 - t2)*p2 + (t - t2)/(t3 - t2)*p3
            B1 = (t2 - t)/(t2 - t0)*A1 + (t - t0)/(t2 - t0)*A2
            B2 = (t3 - t)/(t3 - t1)*A2 + (t - t1)/(t3 - t1)*A3
            out.append((t2 - t)/(t2 - t1)*B1 + (t - t1)/(t2 - t1)*B2)
    if not closed:
        out.append(pts[-1])
    return np.array(out, dtype=np.float64)

def smooth_contour(cnt, eps=1.9, corner_deg=44.0):
    pts = cnt.reshape(-1, 2).astype(np.float64)
    if len(pts) < 4:
        return pts
    approx = cv2.approxPolyDP(pts.astype(np.float32), eps, True).reshape(-1, 2).astype(np.float64)
    m = len(approx)
    if m < 3:
        return approx
    cos_t = np.cos(np.deg2rad(corner_deg))
    corners = []
    for i in range(m):
        v1 = approx[i] - approx[(i - 1) % m]
        v2 = approx[(i + 1) % m] - approx[i]
        n1, n2 = np.linalg.norm(v1), np.linalg.norm(v2)
        if n1 > 1e-6 and n2 > 1e-6 and (np.dot(v1, v2)/(n1*n2)) < cos_t and (n1 >= 4.5 or n2 >= 4.5):
            corners.append(i)
    if not corners:
        return catmull_rom_chain(approx, closed=True)
    parts = []
    for idx in range(len(corners)):
        c0, c1 = corners[idx], corners[(idx + 1) % len(corners)]
        seg, cur = [], c0
        while True:
            seg.append(approx[cur])
            if cur == c1:
                break
            cur = (cur + 1) % m
        parts.append(catmull_rom_chain(seg, closed=False)[:-1])
    return np.vstack(parts)

def extract_polys(mask_bool, eps=1.9, corner_deg=44.0, min_area=15):
    cnts, hier = cv2.findContours((mask_bool.astype(np.uint8) * 255), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    if hier is None:
        return [], []
    hier = hier[0]
    outers, holes = [], []
    for i, c in enumerate(cnts):
        if cv2.contourArea(c) < min_area:
            continue
        sm = smooth_contour(c, eps=eps, corner_deg=corner_deg)
        (outers if hier[i][3] == -1 else holes).append(sm)
    return outers, holes

bird_out, bird_holes     = extract_polys(bird_only, eps=1.9, corner_deg=44.0, min_area=20)
gold_out, gold_holes     = extract_polys(clean_gold, eps=1.6, corner_deg=42.0, min_area=15)
eye_out, eye_holes       = extract_polys(eye_mask, eps=1.0, corner_deg=38.0, min_area=10)
extras_out, extras_holes = extract_polys(tail_extras, eps=1.4, corner_deg=36.0, min_area=15)

# Export at crisp 1024x1024 (rendered at 4x SS = 4096x4096 -> Lanczos 1024x1024!)
OUT_W, OUT_H = 1024, 1024
SS = 4
RW, RH = OUT_W * SS, OUT_H * SS
S = float(SS)

def rasterize_polys_aa(outers, holes):
    m = Image.new("L", (RW, RH), 0)
    d = ImageDraw.Draw(m)
    for p in outers:
        pts = [(float(x * S), float(y * S)) for x, y in p]
        if len(pts) >= 3:
            d.polygon(pts, fill=255)
    for p in holes:
        pts = [(float(x * S), float(y * S)) for x, y in p]
        if len(pts) >= 3:
            d.polygon(pts, fill=0)
    return np.array(m.resize((OUT_W, OUT_H), resample=Image.Resampling.LANCZOS)).astype(np.float32) / 255.0

a_bird   = rasterize_polys_aa(bird_out, bird_holes)
a_gold   = rasterize_polys_aa(gold_out, gold_holes)
a_eye    = rasterize_polys_aa(eye_out, eye_holes)
a_extras = rasterize_polys_aa(extras_out, extras_holes)

gap_dist = distance_transform_edt(~(a_bird > 0.5))
cutout_gap_aa = np.clip((13.0 + 0.5 - gap_dist) / 1.0, 0.0, 1.0).astype(np.float32)

Y_n, X_n = np.mgrid[0:OUT_H, 0:OUT_W].astype(np.float32) / float(OUT_H)

ICE_LIGHT       = np.array([182.0, 212.0, 244.0], dtype=np.float32)
SLATE_DEEP      = np.array([ 98.0, 122.0, 148.0], dtype=np.float32)
GOLD_WARM       = np.array([226.0, 186.0,  78.0], dtype=np.float32)
GOLD_BRIGHT     = np.array([250.0, 228.0, 152.0], dtype=np.float32)
GOLD_DEEP       = np.array([196.0, 152.0,  48.0], dtype=np.float32)
WHITE_PURE      = np.array([252.0, 251.0, 246.0], dtype=np.float32)
PURE_STAR_WHITE = np.array([255.0, 255.0, 255.0], dtype=np.float32)
WHITE_TAIL_COOL = np.array([214.0, 225.0, 238.0], dtype=np.float32)
EYE_BRIGHT      = np.array([152.0, 194.0, 245.0], dtype=np.float32)

t_moon_gold = np.clip((Y_n - 0.55) / 0.35, 0.0, 1.0) ** 1.30
t_moon_ice  = np.clip((0.55 - Y_n + 0.35 * X_n) / 0.75, 0.0, 1.0)
base_moon_rgb = SLATE_DEEP * (1.0 - t_moon_ice[..., None]) + ICE_LIGHT * t_moon_ice[..., None]
base_moon_rgb = base_moon_rgb * (1.0 - t_moon_gold[..., None]) + GOLD_WARM * t_moon_gold[..., None]

t_bird = np.clip((X_n * 0.72 + (1.0 - Y_n) * 0.52 - 0.15) / 0.85, 0.0, 1.0)
bird_white_grad = WHITE_TAIL_COOL * (1.0 - t_bird[..., None]) + WHITE_PURE * t_bird[..., None]
t_gold = np.clip((X_n * 0.8 + (1.0 - Y_n) * 0.5 - 0.25) / 0.75, 0.0, 1.0)
bird_gold_grad = GOLD_DEEP * (1.0 - t_gold[..., None]) + GOLD_BRIGHT * t_gold[..., None]
bird_rgb = bird_white_grad * (1.0 - a_gold[..., None]) + bird_gold_grad * a_gold[..., None]
bird_rgb = bird_rgb * (1.0 - a_eye[..., None]) + EYE_BRIGHT * a_eye[..., None]

extras_rgb = base_moon_rgb * 0.92 + ICE_LIGHT * 0.08

def save_rgba(path, rgb, alpha):
    if rgb.ndim == 1:
        rgb = np.broadcast_to(rgb, (OUT_H, OUT_W, 3))
    rgba = np.concatenate([np.clip(rgb, 0, 255), np.clip(alpha[..., None] * 255.0, 0, 255)], axis=2)
    Image.fromarray(rgba.round().astype(np.uint8), mode="RGBA").save(path)

# 1. Shared bird & tail layers
save_rgba(os.path.join(OUT_DIR, "bird.png"), bird_rgb, a_bird)
save_rgba(os.path.join(OUT_DIR, "tail_extras.png"), extras_rgb, a_extras)

# 2. Pure-white beak-tip star centered in a 256x256 sprite for clean rotation/scale around its exact center!
STAR_SZ = 256
STAR_SS = 4
sy, sx = np.mgrid[0:STAR_SZ*STAR_SS, 0:STAR_SZ*STAR_SS].astype(np.float32)
sc = (STAR_SZ * STAR_SS) / 2.0
dx = np.abs(sx - sc) / (64.0 * STAR_SS)
dy = np.abs(sy - sc) / (96.0 * STAR_SS)
star_ss = (np.power(dx + 1e-9, 0.34) + np.power(dy + 1e-9, 0.34) <= 1.0).astype(np.uint8) * 255
a_star_sp = np.array(Image.fromarray(star_ss, mode="L").resize((STAR_SZ, STAR_SZ), resample=Image.Resampling.LANCZOS)).astype(np.float32) / 255.0
star_rgba = np.concatenate([np.full((STAR_SZ, STAR_SZ, 3), 255.0), a_star_sp[..., None] * 255.0], axis=2)
Image.fromarray(star_rgba.round().astype(np.uint8), mode="RGBA").save(os.path.join(OUT_DIR, "star_sprite.png"))

# 3. Clean Master Moon & Orbit layers
yy, xx = np.mgrid[0:RH, 0:RW].astype(np.float32)
angle_rad = np.deg2rad(-18.0)
ux, uy = np.cos(angle_rad), np.sin(angle_rad)
cx_out, cy_out = 496.0 * S, 514.0 * S
R_out = 392.0 * S
d_off = 44.0 * S
R_in  = 360.0 * S
cx_in, cy_in = cx_out - d_off * ux, cy_out - d_off * uy
dist_out = np.hypot(xx - cx_out, yy - cy_out)
dist_in  = np.hypot(xx - cx_in, yy - cy_in)

def base_moon_img():
    m = Image.fromarray((((dist_out <= R_out) & (dist_in >= R_in)).astype(np.uint8) * 255), mode="L")
    dm = ImageDraw.Draw(m)
    dm.polygon([(600*S, 265*S), (785*S, 110*S), (802*S, 126*S), (617*S, 281*S)], fill=0)
    dm.polygon([(640*S, 640*S), (860*S, 815*S), (844*S, 831*S), (624*S, 656*S)], fill=0)
    return m

clean_moon_img = base_moon_img()
clean_moon_a = np.array(clean_moon_img.resize((OUT_W, OUT_H), resample=Image.Resampling.LANCZOS)).astype(np.float32) / 255.0
clean_moon_a *= (1.0 - cutout_gap_aa)
edge_c = distance_transform_edt(clean_moon_a > 0.4)
rim_c = np.exp(-((edge_c - 0.8) / 2.2) ** 2) * (clean_moon_a > 0.2).astype(np.float32)
shimmer_col = WHITE_PURE * (1.0 - t_moon_gold[..., None]) + GOLD_BRIGHT * t_moon_gold[..., None]
clean_moon_rgb = base_moon_rgb * (1.0 - 0.32 * rim_c[..., None]) + shimmer_col * (0.32 * rim_c[..., None])
save_rgba(os.path.join(OUT_DIR, "clean_moon.png"), clean_moon_rgb, clean_moon_a)

star_cx, star_cy = 872.0, 326.0
R_orb_mid = np.hypot(star_cx - 496.0, star_cy - 514.0) * S
ang = np.arctan2(yy - cy_out, xx - cx_out)
a0, a1 = np.deg2rad(-76.0), np.deg2rad(50.0)
t_ang = np.clip((ang - a0) / (a1 - a0), 0.0, 1.0)
half_w = (3.4 * S) * (np.sin(np.pi * t_ang) ** 0.72)
orb_clean_ss = (ang >= a0) & (ang <= a1) & (np.abs(dist_out - R_orb_mid) <= half_w)
orb_clean_a = np.array(Image.fromarray((orb_clean_ss.astype(np.uint8) * 255), mode="L").resize((OUT_W, OUT_H), resample=Image.Resampling.LANCZOS)).astype(np.float32) / 255.0
save_rgba(os.path.join(OUT_DIR, "clean_orbit.png"), base_moon_rgb, orb_clean_a)

# 4. Shattered Sparkle Moon, Orbit, and 3 Depth Shard Layers
sh_moon_img = base_moon_img()
dm = ImageDraw.Draw(sh_moon_img)

def draw_tapered_crack(draw_ctx, pts_1k, w_start, w_end=0.4):
    pts = [np.array(p, dtype=np.float64) for p in pts_1k]
    left_s, right_s = [], []
    for i in range(len(pts)):
        t = i / float(len(pts) - 1)
        hw = 0.5 * (w_start * (1.0 - t) + w_end * t)
        tang = pts[1]-pts[0] if i==0 else (pts[-1]-pts[-2] if i==len(pts)-1 else pts[i+1]-pts[i-1])
        tn = np.linalg.norm(tang)
        if tn < 1e-6:
            continue
        perp = np.array([-tang[1], tang[0]]) / tn
        left_s.append(tuple((pts[i] + perp * hw) * S))
        right_s.append(tuple((pts[i] - perp * hw) * S))
    if len(left_s) + len(right_s) >= 3:
        draw_ctx.polygon(left_s + right_s[::-1], fill=0)

def draw_organic_chip_cut(draw_ctx, cx, cy, rx, ry, rot_deg, rng):
    angles = np.sort(rng.uniform(0, 2*np.pi, size=5))
    rad = np.deg2rad(rot_deg)
    cr, sr = np.cos(rad), np.sin(rad)
    pts = []
    for a in angles:
        rv = rng.uniform(0.65, 1.15)
        lx, ly = np.cos(a)*rx*rv, np.sin(a)*ry*rv
        pts.append(((cx + lx*cr - ly*sr)*S, (cy + lx*sr + ly*cr)*S))
    draw_ctx.polygon(pts, fill=0)

rng_cut = np.random.default_rng(42)
draw_tapered_crack(dm, [(212, 290), (242, 255), (275, 224), (308, 200)], 6.5, 0.5)
draw_tapered_crack(dm, [(268, 232), (296, 222), (322, 208)], 3.8, 0.4)
draw_tapered_crack(dm, [(374, 198), (402, 168), (434, 150), (464, 134)], 6.0, 0.4)
draw_tapered_crack(dm, [(402, 168), (428, 174), (456, 166)], 3.5, 0.4)
draw_tapered_crack(dm, [(492, 186), (516, 152), (542, 130)], 5.0, 0.4)
draw_organic_chip_cut(dm, 228, 266, 14, 7, -42, rng_cut)
draw_organic_chip_cut(dm, 294, 206, 13, 6, -32, rng_cut)
draw_organic_chip_cut(dm, 398, 178, 12, 6, -22, rng_cut)

draw_tapered_crack(dm, [(816, 514), (846, 490), (874, 472), (898, 462)], 5.0, 0.4)
draw_tapered_crack(dm, [(846, 490), (872, 506), (894, 508)], 3.4, 0.4)
draw_tapered_crack(dm, [(792, 622), (828, 598), (860, 588), (888, 592)], 6.0, 0.5)
draw_tapered_crack(dm, [(828, 598), (842, 566), (860, 548)], 3.6, 0.4)

draw_tapered_crack(dm, [(742, 704), (708, 756), (664, 804), (610, 842), (542, 874)], 8.0, 0.8)
draw_tapered_crack(dm, [(714, 748), (748, 756), (784, 750)], 5.5, 0.5)
draw_tapered_crack(dm, [(672, 796), (704, 816), (734, 834)], 6.0, 0.5)
draw_tapered_crack(dm, [(626, 832), (642, 868), (632, 902)], 6.2, 0.6)
draw_tapered_crack(dm, [(570, 858), (546, 888), (512, 908)], 5.8, 0.5)
draw_tapered_crack(dm, [(506, 868), (476, 892), (440, 906)], 5.0, 0.5)
draw_organic_chip_cut(dm, 722, 748, 18, 9, -46, rng_cut)
draw_organic_chip_cut(dm, 680, 798, 19, 9, -38, rng_cut)
draw_organic_chip_cut(dm, 628, 840, 17, 8, -28, rng_cut)
draw_organic_chip_cut(dm, 574, 868, 16, 8, -22, rng_cut)
draw_organic_chip_cut(dm, 514, 880, 14, 6, -14, rng_cut)
draw_organic_chip_cut(dm, 456, 882, 12, 5, -8, rng_cut)

sh_moon_a = np.array(sh_moon_img.resize((OUT_W, OUT_H), resample=Image.Resampling.LANCZOS)).astype(np.float32) / 255.0
sh_moon_a *= (1.0 - cutout_gap_aa)

facet_wave = 0.5 + 0.5 * np.sin((X_n * 11.5 - Y_n * 8.5) * np.pi)
facet_step = np.where(facet_wave > 0.62, 1.0, np.where(facet_wave < 0.30, -0.35, 0.0)).astype(np.float32)
sh_moon_rgb = np.clip(base_moon_rgb + facet_step[..., None] * 13.0, 0.0, 255.0)
edge_s = distance_transform_edt(sh_moon_a > 0.35)
rim_s = np.exp(-((edge_s - 0.7) / 2.0) ** 2) * (sh_moon_a > 0.15).astype(np.float32)
sh_rim_col = PURE_STAR_WHITE * (1.0 - t_moon_gold[..., None]) + GOLD_BRIGHT * t_moon_gold[..., None]
sh_moon_rgb = sh_moon_rgb * (1.0 - 0.46 * rim_s[..., None]) + sh_rim_col * (0.46 * rim_s[..., None])
save_rgba(os.path.join(OUT_DIR, "shattered_moon.png"), sh_moon_rgb, sh_moon_a)

orb_sh_img = Image.fromarray((orb_clean_ss.astype(np.uint8) * 255), mode="L")
draw_tapered_crack(ImageDraw.Draw(orb_sh_img), [(768, 818), (804, 784), (836, 756)], 18.0, 12.0)
orb_sh_a = np.array(orb_sh_img.resize((OUT_W, OUT_H), resample=Image.Resampling.LANCZOS)).astype(np.float32) / 255.0
save_rgba(os.path.join(OUT_DIR, "shattered_orbit.png"), base_moon_rgb, orb_sh_a)

# Shard depth layers (larger gently squarish shards!)
def make_natural_flake(cx, cy, length, width, rot_deg, rng):
    nv = int(rng.choice([4, 4, 4, 5]))
    base_angles = np.deg2rad([38.0, 136.0, 222.0, 316.0]) if nv == 4 else np.deg2rad([28.0, 108.0, 185.0, 255.0, 326.0])
    angles = np.sort(base_angles + rng.uniform(-0.18, 0.18, size=nv))
    rad = np.deg2rad(rot_deg)
    cr, sr = np.cos(rad), np.sin(rad)
    pts = []
    for a in angles:
        rm = rng.uniform(0.82, 1.16)
        lx, ly = np.cos(a)*(length*0.5)*rm, np.sin(a)*(width*0.5)*rm
        pts.append(((cx + lx*cr - ly*sr)*S, (cy + lx*sr + ly*cr)*S))
    return pts

drifting_shards = [
    (208, 276,  -8, -14, 24,  9, -46, 'near', False),
    (248, 234, -12, -16, 20,  8, -38, 'near', True),
    (290, 198, -10, -14, 19,  7, -30, 'near', False),
    (362, 182,  -6, -12, 17,  6, -24, 'near', False),
    (238, 274,  12,  14, 18,  7, -40, 'near', False),
    (176, 304, -18, -16, 17,  6, -54, 'mid',  False),
    (216, 232, -24, -22, 16,  6, -34, 'mid',  True),
    (264, 182, -20, -24, 15,  5, -22, 'mid',  False),
    (326, 162, -16, -22, 14,  5, -16, 'mid',  False),
    (310, 224,  14,  22, 14,  5, -28, 'mid',  False),
    (160, 342, -14,  -6, 13,  4, -62, 'mid',  True),
    (152, 266, -32, -28, 11,  4, -48, 'far',  False),
    (194, 196, -30, -32, 10,  4, -28, 'far',  False),
    (244, 152, -26, -30,  9,  3, -18, 'far',  True),
    (302, 134, -18, -28,  9,  3, -10, 'far',  False),
    (138, 316, -24, -12,  8,  3, -58, 'far',  False),
    (272, 244,  20,  28,  8,  3, -35, 'far',  False),
    (348, 212,  12,  26,  7,  3, -20, 'far',  False),
    (878, 520,  16,  -4, 18,  6, -22, 'near', False),
    (866, 608,  18,  10, 20,  7, -34, 'near', True),
    (896, 558,  26,   8, 13,  5, -15, 'mid',  False),
    (886, 650,  24,  18, 14,  5, -42, 'mid',  False),
    (912, 492,  32,  -8,  9,  3, -10, 'far',  False),
    (908, 602,  36,  16,  9,  3, -28, 'far',  True),
    (772, 742,  16,  14, 24,  9, -48, 'near', False),
    (730, 796,  14,  18, 26, 10, -40, 'near', True),
    (680, 840,  10,  20, 25,  9, -32, 'near', False),
    (626, 872,   6,  18, 22,  8, -24, 'near', True),
    (568, 892,  -4,  16, 20,  7, -16, 'near', False),
    (508, 896,  -8,  14, 17,  6,  -8, 'near', False),
    (448, 892, -10,  12, 15,  5,  -4, 'near', False),
    (804, 718,  28,  18, 17,  6, -54, 'mid',  False),
    (776, 786,  28,  28, 18,  7, -42, 'mid',  True),
    (732, 840,  22,  34, 19,  7, -34, 'mid',  False),
    (676, 878,  12,  34, 17,  6, -26, 'mid',  True),
    (614, 902,   2,  30, 16,  6, -18, 'mid',  False),
    (552, 912, -10,  26, 14,  5, -12, 'mid',  False),
    (486, 910, -18,  22, 13,  5,  -4, 'mid',  True),
    (418, 896, -22,  16, 12,  4,   4, 'mid',  False),
    (646, 804, -18, -16, 14,  5, -38, 'mid',  False),
    (706, 742, -16, -14, 13,  5, -46, 'mid',  True),
    (560, 838, -14, -12, 11,  4, -22, 'mid',  False),
    (832, 748,  42,  26, 11,  4, -48, 'far',  False),
    (808, 818,  40,  42, 12,  4, -38, 'far',  False),
    (762, 874,  30,  48, 11,  4, -30, 'far',  True),
    (704, 912,  18,  50, 11,  4, -22, 'far',  False),
    (638, 932,   4,  48, 10,  3, -16, 'far',  False),
    (572, 940, -12,  44, 10,  3,  -8, 'far',  True),
    (502, 934, -26,  38,  9,  3,  -2, 'far',  False),
    (434, 916, -34,  28,  8,  3,   8, 'far',  False),
    (378, 886, -36,  18,  8,  3,  14, 'far',  False),
    (734, 902,  24,  58,  8,  3, -25, 'far',  False),
    (664, 938,  10,  56,  8,  3, -14, 'far',  False),
    (594, 954,  -6,  52,  7,  3,  -6, 'far',  False),
    (612, 818, -28, -22,  8,  3, -32, 'far',  False),
]

sn_img, sm_img, sf_img, sg_img = [Image.new("L", (RW, RH), 0) for _ in range(4)]
dn, dm2, df, dg = [ImageDraw.Draw(im) for im in (sn_img, sm_img, sf_img, sg_img)]
rng = np.random.default_rng(2026)
for ax, ay, dx, dy, l, wid, rot, lc, ig in drifting_shards:
    poly = make_natural_flake(ax + dx*0.48, ay + dy*0.48, l*1.42, wid*1.72, rot, rng)
    (dg if ig else (dn if lc=='near' else (dm2 if lc=='mid' else df))).polygon(poly, fill=255)

def down_a(im):
    return np.array(im.resize((OUT_W, OUT_H), resample=Image.Resampling.LANCZOS)).astype(np.float32) / 255.0

gleam_rgb = WHITE_PURE * (1.0 - t_moon_gold[..., None]*0.72) + GOLD_BRIGHT * (t_moon_gold[..., None]*0.72)
save_rgba(os.path.join(OUT_DIR, "shards_near.png"), sh_moon_rgb, down_a(sn_img) * 0.96)
save_rgba(os.path.join(OUT_DIR, "shards_mid.png"), sh_moon_rgb, down_a(sm_img) * 0.78)
save_rgba(os.path.join(OUT_DIR, "shards_far.png"), base_moon_rgb*0.7 + sh_rim_col*0.3, down_a(sf_img) * 0.50)
save_rgba(os.path.join(OUT_DIR, "shards_gleam.png"), gleam_rgb, down_a(sg_img) * 0.92)

print("Exported all separated RGBA layers to:", OUT_DIR)
