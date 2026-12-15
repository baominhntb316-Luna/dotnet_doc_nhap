import os, base64, json

BASE = r"D:\AI_temp_tool\logo_animations"
LAYERS_DIR = os.path.join(BASE, "layers")
WAV_COSMIC_PATH = os.path.join(BASE, "moonlight_logo_sfx.wav")
WAV_GAMING_PATH = os.path.join(BASE, "moonlight_logo_sfx_gaming.wav")
WAV_PIERCE_PATH = os.path.join(BASE, "moonlight_logo_sfx_gaming_pierce.wav")
WAV_FINAL_PATH  = os.path.join(BASE, "moonlight_logo_sfx_final_blend.wav")
OUT_HTML = os.path.join(BASE, "logo_animation_studio.html")

def b64_file(path, mime):
    with open(path, "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode("ascii")

layer_names = [
    "bird", "tail_extras", "star_sprite",
    "clean_moon", "clean_orbit",
    "shattered_moon", "shattered_orbit",
    "shards_near", "shards_mid", "shards_far", "shards_gleam"
]
assets = {name: b64_file(os.path.join(LAYERS_DIR, f"{name}.png"), "image/png") for name in layer_names}
sfx_uris = {
    "final":  b64_file(WAV_FINAL_PATH, "audio/wav"),
    "pierce": b64_file(WAV_PIERCE_PATH, "audio/wav"),
    "gaming": b64_file(WAV_GAMING_PATH, "audio/wav"),
    "cosmic": b64_file(WAV_COSMIC_PATH, "audio/wav"),
}

html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Moonlight Studio Logo Animation Suite (60 FPS)</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    background: #06080e;
    color: #eaeff7;
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 18px;
    gap: 14px;
  }}
  .header {{ text-align: center; max-width: 820px; }}
  .header h1 {{ font-size: 20px; font-weight: 600; letter-spacing: 0.04em; color: #f4f5ef; }}
  .header p {{ margin-top: 4px; font-size: 13px; color: #93a4ba; }}
  .stage-wrap {{
    position: relative;
    width: min(74vh, 92vw, 720px);
    aspect-ratio: 1 / 1;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 24px 80px rgba(0, 0, 0, 0.8), 0 0 0 1px rgba(133, 166, 214, 0.2);
    background: #0d111a;
  }}
  canvas {{ width: 100%; height: 100%; display: block; }}
  .time-badge {{
    position: absolute;
    bottom: 12px;
    right: 14px;
    font-size: 12px;
    font-family: ui-monospace, Consolas, monospace;
    color: rgba(214, 226, 242, 0.82);
    background: rgba(13, 17, 26, 0.72);
    padding: 4px 10px;
    border-radius: 999px;
    border: 1px solid rgba(133, 166, 214, 0.24);
    pointer-events: none;
  }}
  .control-row {{ display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; align-items: center; }}
  .group-label {{ font-size: 12px; color: #7e92ac; margin-right: 4px; }}
  button {{
    background: #151c2b;
    color: #e6eef8;
    border: 1px solid rgba(133, 166, 214, 0.28);
    padding: 8px 14px;
    border-radius: 9px;
    font-size: 12.5px;
    font-weight: 500;
    cursor: pointer;
    transition: background 140ms ease, border-color 140ms ease, transform 120ms ease;
  }}
  button:hover {{ background: #1d273c; border-color: rgba(214, 173, 66, 0.65); }}
  button:active {{ transform: scale(0.97); }}
  button.active {{
    background: linear-gradient(135deg, rgba(133,166,214,0.30), rgba(211,172,64,0.26));
    border-color: #d3ac40;
    color: #fffdf7;
  }}
  button.primary {{ background: linear-gradient(135deg, #274469, #3b587a); border-color: rgba(175, 206, 238, 0.55); }}
  button.record {{ background: linear-gradient(135deg, #574318, #7b5d1f); border-color: #e6c260; }}
  .status {{ font-size: 12px; color: #9bb0ca; min-height: 18px; text-align: center; }}
</style>
</head>
<body>
  <div class="header">
    <h1>Moonlight Studio Logo Animation Suite (60 FPS)</h1>
    <p>Hỗ trợ cả 2 phong cách diễn hoạt (Sao đâm xuyên trăng → Hiện chim từ mỏ đến đuôi &amp; Chim lượn cung tên) × 2 Logo × 3 Bản SFX Bass Vũ Trụ</p>
  </div>

  <div class="stage-wrap">
    <canvas id="stage" width="1024" height="1024"></canvas>
    <div class="time-badge" id="timeBadge">0.00s</div>
  </div>

  <div class="control-row">
    <span class="group-label">Logo:</span>
    <button id="btnShattered" class="active">Logo 1: Pha lê vụn vỡ</button>
    <button id="btnClean">Logo 2: Ánh trăng trơn</button>
    <span class="group-label" style="margin-left:8px;">Hoạt ảnh:</span>
    <button id="btnAnimPierce" class="active">⚡ Sao đâm xuyên trăng → Hiện chim (Mới)</button>
    <button id="btnAnimSwoop">🏹 Chim lượn cung tên (Cũ)</button>
  </div>

  <div class="control-row">
    <span class="group-label">SFX:</span>
    <button id="btnSfxFinal" class="active">🏆 SFX Chốt (Pierce + Vang vọng)</button>
    <button id="btnSfxPierce">🎮 SFX Gaming 2</button>
    <button id="btnSfxGaming">🎮 SFX Gaming 1</button>
    <button id="btnSfxCosmic">✨ SFX Gốc</button>
    <button id="btnReplay" class="primary">▶ Phát lại + SFX</button>
    <button id="btnMute">🔊 Bật</button>
    <button id="btnRecord" class="record">⏺ Xuất WebM (9s + SFX)</button>
  </div>

  <div class="status" id="statusText">Đang chọn SFX Chốt: phần đầu Gaming Pierce bass nặng dứt khoát, từ ~0:03 trở đi hòa mượt vào âm vang vọng vũ trụ kéo dài!</div>

<script>
const ASSET_URIS = {json.dumps(assets)};
const SFX_URIS = {json.dumps(sfx_uris)};

const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const timeBadge = document.getElementById('timeBadge');
const statusText = document.getElementById('statusText');

const offMoon = document.createElement('canvas');
offMoon.width = 1024; offMoon.height = 1024;
const ctxMoon = offMoon.getContext('2d');

const offSheen = document.createElement('canvas');
offSheen.width = 1024; offSheen.height = 1024;
const ctxSheen = offSheen.getContext('2d');

const imgs = {{}};
let loadedCount = 0;
const totalImgs = Object.keys(ASSET_URIS).length;

let logoMode = 'shattered'; // 'shattered' | 'clean'
let animMode = 'pierce';    // 'pierce' | 'swoop'
let sfxMode  = 'final';     // 'final' | 'pierce' | 'gaming' | 'cosmic'
let muted = false;
let startTime = performance.now();

const fallbackAudios = {{}};
for (const [k, u] of Object.entries(SFX_URIS)) {{
  fallbackAudios[k] = new Audio(u);
  fallbackAudios[k].preload = 'auto';
}}

let audioCtx = null, mediaDest = null, sfxBuffers = {{}}, currentSource = null;

async function ensureAudioReady() {{
  if (!audioCtx) {{
    audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    mediaDest = audioCtx.createMediaStreamDestination();
    for (const [k, uri] of Object.entries(SFX_URIS)) {{
      const res = await fetch(uri);
      sfxBuffers[k] = await audioCtx.decodeAudioData(await res.arrayBuffer());
    }}
  }}
  if (audioCtx.state === 'suspended') await audioCtx.resume();
}}

async function playSfx() {{
  if (muted) return;
  try {{
    await ensureAudioReady();
    if (currentSource) {{ try {{ currentSource.stop(); }} catch(e) {{}} }}
    const src = audioCtx.createBufferSource();
    src.buffer = sfxBuffers[sfxMode];
    src.connect(audioCtx.destination);
    src.connect(mediaDest);
    src.start(0);
    currentSource = src;
  }} catch (e) {{
    const au = fallbackAudios[sfxMode];
    au.currentTime = 0;
    au.play().catch(() => {{}});
  }}
}}

function clamp01(x) {{ return x < 0 ? 0 : (x > 1 ? 1 : x); }}
function easeOutCubic(t) {{ t = clamp01(t); return 1 - Math.pow(1 - t, 3); }}
function easeOutQuart(t) {{ t = clamp01(t); return 1 - Math.pow(1 - t, 4); }}
function easeInOutSine(t) {{ t = clamp01(t); return -(Math.cos(Math.PI * t) - 1) / 2; }}
function easeOutBackSoft(t) {{
  t = clamp01(t);
  const c1 = 1.28, c3 = c1 + 1;
  return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2);
}}

function makeRng(seed) {{
  let s = seed >>> 0;
  return () => {{ s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }};
}}
const rng = makeRng(202612);

const ambientMotes = Array.from({{length: 72}}, () => ({{
  x: rng() * 1024, y: rng() * 1024, r: 1.0 + rng() * 3.0,
  vx: 7 + rng() * 16, vy: -(5 + rng() * 13),
  phase: rng() * Math.PI * 2, twinkleSpd: 1.1 + rng() * 2.3,
  isGold: rng() > 0.60, isBokeh: rng() > 0.80
}}));

const burstMotes = Array.from({{length: 30}}, (_, i) => {{
  const ang = (i / 30) * Math.PI * 2 + (rng() - 0.5) * 0.28;
  return {{ ang, spd: 48 + rng() * 165, r: 1.4 + rng() * 3.0, isGold: rng() > 0.50, delay: rng() * 0.06 }};
}});

const miniStarsSwoop = [
  {{ x: 734, y: 804, rx: 22, ry: 34, delay: 1.76, phase: 0.2 }},
  {{ x: 618, y: 886, rx: 16, ry: 24, delay: 1.98, phase: 1.7 }},
  {{ x: 836, y: 610, rx: 15, ry: 23, delay: 1.88, phase: 3.1 }},
  {{ x: 242, y: 230, rx: 17, ry: 26, delay: 2.12, phase: 4.5 }},
  {{ x: 406, y: 170, rx: 12, ry: 18, delay: 2.26, phase: 2.4 }},
  {{ x: 778, y: 742, rx: 12, ry: 18, delay: 2.04, phase: 5.2 }},
];
const miniStarsPierce = miniStarsSwoop.map(m => ({{ ...m, delay: m.delay + 0.14 }}));

function drawNeedleStar(c, cx, cy, rx, ry, alpha, glowScale=1.0) {{
  if (alpha <= 0.005 || rx <= 0.4) return;
  c.save();
  c.translate(cx, cy);
  const gR = Math.max(rx, ry) * 1.25 * glowScale;
  const grad = c.createRadialGradient(0, 0, 0, 0, 0, gR);
  grad.addColorStop(0, `rgba(255,255,255,${{0.44 * alpha}})`);
  grad.addColorStop(0.35, `rgba(210,230,255,${{0.16 * alpha}})`);
  grad.addColorStop(1, 'rgba(255,255,255,0)');
  c.fillStyle = grad;
  c.beginPath(); c.arc(0, 0, gR, 0, Math.PI * 2); c.fill();

  c.fillStyle = `rgba(255,255,255,${{alpha}})`;
  c.beginPath();
  c.moveTo(0, -ry);
  c.quadraticCurveTo(rx * 0.085, -ry * 0.085, rx, 0);
  c.quadraticCurveTo(rx * 0.085, ry * 0.085, 0, ry);
  c.quadraticCurveTo(-rx * 0.085, ry * 0.085, -rx, 0);
  c.quadraticCurveTo(-rx * 0.085, -ry * 0.085, 0, -ry);
  c.closePath();
  c.fill();
  c.restore();
}}

// Faster, higher-power supersonic flying star (0.72s -> 1.06s, only 0.34s rocket launch!)
function getMeteorStarPos(t) {{
  const p = clamp01((t - 0.72) / 0.34);
  // Explosive accelerating bow-release rocket curve into impact!
  const prog = Math.pow(p, 1.85);
  const x0 = 62, y0 = 908;
  const x1 = 872, y1 = 326;
  const px = 0.574, py = 0.819;
  const curve = 16 * Math.sin(p * Math.PI) * (1 - p * 0.5);
  return {{
    x: x0 + (x1 - x0) * prog + px * curve,
    y: y0 + (y1 - y0) * prog + py * curve,
    p, prog
  }};
}}

function computeSwoopPose(t, lagSec, idleFactor) {{
  const ux = 0.819, uy = -0.574;
  const px = 0.574, py =  0.819;
  const tRel = t - (0.62 + lagSec);
  const dur = 0.76;
  const p = clamp01(tRel / dur);

  const forwardEase = 1 - Math.pow(1 - p, 3.6);
  const settleWave = p > 0.68 ? Math.sin(((p - 0.68) / 0.32) * Math.PI) * 6.5 * (1 - p * 0.3) : 0;
  const postSettle = tRel > dur ? Math.exp(-(tRel - dur) * 3.6) * Math.sin((tRel - dur) * 4.4) * 4.4 : 0;
  const along = -245 * (1 - forwardEase) + settleWave + postSettle;

  const arcDip = 38 * Math.pow(1 - p, 1.7) * Math.sin(p * Math.PI * 0.94 + 0.18) - 8 * Math.pow(Math.sin(p * Math.PI), 2);
  const bankRad = (-0.155 * Math.pow(1 - p, 2.0) + 0.028 * Math.sin(p * Math.PI) * p)
                + (tRel > dur ? Math.exp(-(tRel - dur) * 3.8) * Math.sin((tRel - dur) * 4.0) * 0.014 : 0);

  const spdPulse = Math.pow(Math.sin(p * Math.PI), 1.3);
  const scaleAlong = (0.90 + 0.10 * easeOutCubic(p)) * (1 + 0.058 * spdPulse);
  const scalePerp  = (0.90 + 0.10 * easeOutCubic(p)) * (1 - 0.040 * spdPulse);

  const phaseLag = lagSec * 3.8;
  const idleAlong = Math.sin(t * 1.48 - phaseLag) * 3.5 * idleFactor;
  const idlePerp  = Math.cos(t * 1.08 - phaseLag) * 2.3 * idleFactor;
  const idleRot   = Math.sin(t * 1.22 - phaseLag) * 0.011 * idleFactor;

  return {{
    dx: ux * (along + idleAlong) + px * (arcDip + idlePerp),
    dy: uy * (along + idleAlong) + py * (arcDip + idlePerp),
    rot: bankRad + idleRot, scaleAlong, scalePerp, alpha: easeOutCubic(tRel / 0.24)
  }};
}}

function drawFrame(t) {{
  const isPierce = (animMode === 'pierce');
  const tImpact = isPierce ? 1.06 : 1.34;
  const idleFactor = easeInOutSine((t - (isPierce ? 2.05 : 1.55)) / 0.95);

  // Stronger, crisp damped camera shake right on the high-velocity piercing impact (t = 1.055s -> 1.50s)!
  let shakeX = 0, shakeY = 0;
  if (isPierce && t >= 1.055 && t < 1.50) {{
    const st = t - 1.055;
    const mag = 10.5 * Math.exp(-st * 10.0);
    shakeX = Math.sin(st * 72.0) * mag;
    shakeY = Math.cos(st * 59.0 + 0.7) * mag * 0.85;
  }}

  ctx.save();
  ctx.fillStyle = '#0d111a';
  ctx.fillRect(0, 0, 1024, 1024);
  ctx.translate(shakeX, shakeY);

  const breath = 0.5 + 0.5 * Math.sin(t * 0.95);
  const bgGlow = ctx.createRadialGradient(530, 490, 20, 530, 490, 560);
  bgGlow.addColorStop(0, `rgba(132, 172, 224, ${{0.075 + 0.035 * breath}})`);
  bgGlow.addColorStop(0.5, `rgba(115, 138, 168, ${{0.03 + 0.018 * breath}})`);
  bgGlow.addColorStop(1, 'rgba(13, 17, 26, 0)');
  ctx.fillStyle = bgGlow;
  ctx.fillRect(-20, -20, 1064, 1064);

  // Soft opening stardust bloom at upper-left crescent tip (136, 357)
  if (t < 0.65) {{
    const tipGlowA = Math.sin(clamp01(t / 0.14) * Math.PI * 0.5) * Math.pow(1 - clamp01(t / 0.65), 1.8) * 0.58;
    const tg = ctx.createRadialGradient(136, 357, 2, 136, 357, 165);
    tg.addColorStop(0, `rgba(235, 246, 255, ${{tipGlowA}})`);
    tg.addColorStop(0.45, `rgba(165, 202, 242, ${{tipGlowA * 0.42}})`);
    tg.addColorStop(1, 'rgba(13, 17, 26, 0)');
    ctx.fillStyle = tg;
    ctx.fillRect(-20, -20, 1064, 1064);
  }}

  // Ambient drifting stardust & bokeh
  const moteIntro = easeOutCubic(t / 0.55);
  for (const m of ambientMotes) {{
    const px = ((m.x + m.vx * t) % 1084 + 1084) % 1084 - 30;
    const py = ((m.y + m.vy * t) % 1084 + 1084) % 1084 - 30;
    const tw = 0.30 + 0.70 * (0.5 + 0.5 * Math.sin(t * m.twinkleSpd + m.phase));
    const a = (m.isBokeh ? 0.13 : 0.48) * tw * moteIntro;
    const rad = m.isBokeh ? m.r * 4.4 : m.r;
    const col = m.isGold ? `rgba(246, 218, 134, ${{a}})` : `rgba(202, 228, 255, ${{a}})`;
    if (m.isBokeh) {{
      const g = ctx.createRadialGradient(px, py, 0, px, py, rad);
      g.addColorStop(0, col); g.addColorStop(1, 'rgba(202,228,255,0)');
      ctx.fillStyle = g;
      ctx.beginPath(); ctx.arc(px, py, rad, 0, Math.PI * 2); ctx.fill();
    }} else {{
      ctx.fillStyle = col;
      ctx.beginPath(); ctx.arc(px, py, rad, 0, Math.PI * 2); ctx.fill();
    }}
  }}

  // Crescent Moon Reveal starting strictly at upper-left needle tip (-157 deg, 136, 357)
  const moonDur = isPierce ? 0.78 : 1.00;
  const moonP = easeInOutSine((t - 0.08) / moonDur);
  const orbP  = easeInOutSine((t - (isPierce ? 0.32 : 0.42)) / (isPierce ? 0.64 : 0.83));
  const moonImg = logoMode === 'shattered' ? imgs.shattered_moon : imgs.clean_moon;
  const orbImg  = logoMode === 'shattered' ? imgs.shattered_orbit : imgs.clean_orbit;

  // Stronger elastic recoil pulse on moon when high-speed star pierces through at t = 1.06s!
  const moonHitRecoil = (isPierce && t >= 1.06 && t < 1.52)
    ? 1.0 + 0.022 * Math.exp(-(t - 1.06) * 9.0) * Math.sin((t - 1.06) * 28.0)
    : 1.0;
  const moonIdleScale = (1.0 + 0.0045 * Math.sin(t * 1.05) * idleFactor) * moonHitRecoil;

  if (moonP > 0.001) {{
    ctxMoon.clearRect(0, 0, 1024, 1024);
    ctxMoon.save();
    ctxMoon.translate(512, 512);
    ctxMoon.scale(moonIdleScale, moonIdleScale);
    ctxMoon.translate(-512, -512);

    ctxMoon.beginPath();
    ctxMoon.moveTo(496, 514);
    const startAng = -157.0 * Math.PI / 180;
    const sweepAng = 278.5 * Math.PI / 180 * moonP;
    ctxMoon.arc(496, 514, 520, startAng, startAng + sweepAng);
    ctxMoon.closePath();
    ctxMoon.clip();

    ctxMoon.globalAlpha = clamp01(moonP * 3.0);
    ctxMoon.drawImage(moonImg, 0, 0);
    ctxMoon.restore();
    ctx.drawImage(offMoon, 0, 0);

    if (moonP < 0.99) {{
      const tipAng = startAng + sweepAng;
      const sx = 496 + Math.cos(tipAng) * 380;
      const sy = 514 + Math.sin(tipAng) * 380;
      const fadeTip = Math.sin(Math.min(1, moonP / 0.12) * Math.PI * 0.5) * Math.pow(1 - moonP, 0.55);
      drawNeedleStar(ctx, sx, sy, 22 * fadeTip + 6, 32 * fadeTip + 8, fadeTip * 0.92, 1.35);
    }}
  }}

  if (orbP > 0.001) {{
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(496, 514);
    const oa0 = -78 * Math.PI / 180;
    const oSweep = 132 * Math.PI / 180 * orbP;
    ctx.arc(496, 514, 520, oa0, oa0 + oSweep);
    ctx.closePath();
    ctx.clip();
    ctx.globalAlpha = clamp01(orbP * 1.8);
    ctx.drawImage(orbImg, 0, 0);
    ctx.restore();
  }}

  // Shattered Floating Crystal Shards (knocked outward on pierce impact at 1.22s, or beat 3 in swoop mode!)
  if (logoMode === 'shattered') {{
    const shStart = isPierce ? 1.065 : 1.65;
    const shAppear = easeOutCubic((t - shStart) / 0.78);
    if (shAppear > 0.001) {{
      const burstOut = 1 - easeOutQuart((t - shStart) / 0.88);
      const kick = isPierce ? 1.95 : 1.0; // punchy outward shock burst on high-speed pierce!
      const layers = [
        {{ img: imgs.shards_far,   ampX: 5.0, ampY: 5.5, spd: 0.85, ph: 0.4, scaleDrift: 1.0 - 0.032 * kick * burstOut, alpha: shAppear }},
        {{ img: imgs.shards_mid,   ampX: 3.4, ampY: 3.8, spd: 1.05, ph: 1.8, scaleDrift: 1.0 - 0.022 * kick * burstOut, alpha: shAppear }},
        {{ img: imgs.shards_near,  ampX: 2.0, ampY: 2.2, spd: 1.25, ph: 3.0, scaleDrift: 1.0 - 0.014 * kick * burstOut, alpha: shAppear }},
        {{ img: imgs.shards_gleam, ampX: 2.8, ampY: 3.0, spd: 1.45, ph: 4.2, scaleDrift: 1.0 - 0.018 * kick * burstOut, alpha: shAppear * (0.76 + 0.24 * Math.sin(t * 2.3)) }},
      ];
      for (const ly of layers) {{
        const ox = Math.sin(t * ly.spd + ly.ph) * ly.ampX * idleFactor;
        const oy = Math.cos(t * ly.spd * 0.82 + ly.ph) * ly.ampY * idleFactor;
        ctx.save();
        ctx.globalAlpha = clamp01(ly.alpha);
        ctx.translate(512 + ox, 512 + oy);
        ctx.scale(ly.scaleDrift, ly.scaleDrift);
        ctx.translate(-512, -512);
        ctx.drawImage(ly.img, 0, 0);
        ctx.restore();
      }}
    }}
  }}

  const flightAng = -35 * Math.PI / 180;
  let birdDx = 0, birdDy = 0, birdRot = 0;

  if (isPierce) {{
    // =========================================================================
    // NEW MODE: STAR METEOR PIERCES MOON (0.56s -> 1.20s) -> BIRD FORGES BEAK TO TAIL (1.20s -> 2.08s)!
    // =========================================================================
    const ux = 0.819, uy = -0.574;
    const px = 0.574, py =  0.819;
    // Living idle hover after bird finishes materializing
    birdDx = (ux * Math.sin(t * 1.48) * 3.5 + px * Math.cos(t * 1.08) * 2.3) * idleFactor;
    birdDy = (uy * Math.sin(t * 1.48) * 3.5 + py * Math.cos(t * 1.08) * 2.3) * idleFactor;
    birdRot = Math.sin(t * 1.22) * 0.011 * idleFactor;

    const tailDx = (ux * Math.sin(t * 1.48 - 0.35) * 3.9 + px * Math.cos(t * 1.08 - 0.35) * 2.6) * idleFactor;
    const tailDy = (uy * Math.sin(t * 1.48 - 0.35) * 3.9 + py * Math.cos(t * 1.08 - 0.35) * 2.6) * idleFactor;
    const tailRot = Math.sin(t * 1.22 - 0.35) * 0.013 * idleFactor;

    // 1) Blazing Supersonic Star Comet Trail Ribbon (0.72s -> 1.38s)
    if (t >= 0.72 && t < 1.42) {{
      const trailFade = t < 1.06 ? 1.0 : Math.pow(1 - clamp01((t - 1.06) / 0.36), 1.6);
      const samples = 28;
      for (let i = samples; i >= 1; i--) {{
        const ts = t - i * 0.009;
        if (ts < 0.72 || ts > 1.06) continue;
        const pos = getMeteorStarPos(ts);
        const frac = 1 - (i / samples);
        const rTrail = (3.0 + 16.5 * Math.pow(frac, 1.4)) * trailFade;
        const aTrail = Math.pow(frac, 1.5) * 0.62 * trailFade;
        const g = ctx.createRadialGradient(pos.x, pos.y, 0, pos.x, pos.y, rTrail * 2.2);
        g.addColorStop(0, `rgba(255,255,255,${{aTrail}})`);
        g.addColorStop(0.45, `rgba(248, 228, 158, ${{aTrail * 0.70}})`);
        g.addColorStop(1, 'rgba(180, 214, 248, 0)');
        ctx.fillStyle = g;
        ctx.beginPath(); ctx.arc(pos.x, pos.y, rTrail * 2.2, 0, Math.PI * 2); ctx.fill();
      }}
    }}

    // 2) Bird Materializing Smoothly from BEAK (872, 326) -> TAIL (140, 852) (1.06s -> 1.88s)
    const forgeP = easeInOutSine((t - 1.06) / 0.82);
    const tailForgeP = easeInOutSine((t - 1.54) / 0.48);

    // Distance along flight axis from beak (872, 326) backward to tail (140, 852) is ~910px
    const totalLen = 925;
    if (tailForgeP > 0.002) {{
      ctx.save();
      ctx.translate(512 + tailDx, 512 + tailDy);
      ctx.rotate(tailRot);
      ctx.translate(-512, -512);
      if (tailForgeP < 0.999) {{
        // Directional wipe along flight axis from upper-right (beak) -> lower-left (tail)
        ctx.save();
        ctx.translate(872, 326);
        ctx.rotate(flightAng);
        const reach = 420 + 540 * tailForgeP;
        ctx.beginPath();
        ctx.rect(-reach, -380, reach + 60, 760);
        ctx.clip();
        ctx.rotate(-flightAng);
        ctx.translate(-872, -326);
        ctx.globalAlpha = clamp01(tailForgeP * 1.8);
        ctx.drawImage(imgs.tail_extras, 0, 0);
        ctx.restore();
      }} else {{
        ctx.drawImage(imgs.tail_extras, 0, 0);
      }}
      ctx.restore();
    }}

    if (forgeP > 0.002) {{
      ctx.save();
      ctx.translate(512 + birdDx, 512 + birdDy);
      ctx.rotate(birdRot);
      ctx.translate(-512, -512);
      if (forgeP < 0.999) {{
        ctx.save();
        ctx.translate(872, 326);
        ctx.rotate(flightAng);
        const reach = totalLen * forgeP;
        ctx.beginPath();
        ctx.rect(-reach, -340, reach + 50, 680);
        ctx.clip();
        ctx.rotate(-flightAng);
        ctx.translate(-872, -326);
        ctx.globalAlpha = clamp01(forgeP * 2.2);
        ctx.drawImage(imgs.bird, 0, 0);
        ctx.restore();

        // Luminous stardust forging seam gliding from beak -> tail as bird materializes!
        const fx = 872 - ux * reach;
        const fy = 326 - uy * reach;
        const seamFade = Math.sin(forgeP * Math.PI);
        drawNeedleStar(ctx, fx, fy, 26 * seamFade + 4, 42 * seamFade + 6, seamFade * 0.82, 1.3);
      }} else {{
        ctx.drawImage(imgs.bird, 0, 0);
      }}
      ctx.restore();
    }}
  }} else {{
    // =========================================================================
    // CLASSIC SWOOP MODE (preserved intact!)
    // =========================================================================
    const bird = computeSwoopPose(t, 0.0, idleFactor);
    const tail = computeSwoopPose(t, 0.065, idleFactor);
    birdDx = bird.dx; birdDy = bird.dy; birdRot = bird.rot;

    if (tail.alpha > 0.002) {{
      ctx.save();
      ctx.globalAlpha = tail.alpha;
      ctx.translate(512 + tail.dx, 512 + tail.dy);
      ctx.rotate(tail.rot);
      ctx.rotate(flightAng); ctx.scale(tail.scaleAlong, tail.scalePerp); ctx.rotate(-flightAng);
      ctx.translate(-512, -512);
      ctx.drawImage(imgs.tail_extras, 0, 0);
      ctx.restore();
    }}
    if (bird.alpha > 0.002) {{
      ctx.save();
      ctx.globalAlpha = bird.alpha;
      ctx.translate(512 + bird.dx, 512 + bird.dy);
      ctx.rotate(bird.rot);
      ctx.rotate(flightAng); ctx.scale(bird.scaleAlong, bird.scalePerp); ctx.rotate(-flightAng);
      ctx.translate(-512, -512);
      ctx.drawImage(imgs.bird, 0, 0);
      ctx.restore();
    }}
  }}

  // Moonlight Sheen Sweep (Beat 3 + Periodic Idle)
  const shS = isPierce ? 1.85 : 1.68;
  let sheenPos = -1, sheenStrength = 0;
  if (t >= shS && t <= shS + 1.00) {{
    sheenPos = easeInOutSine((t - shS) / 1.00);
    sheenStrength = 0.58 * Math.sin(sheenPos * Math.PI);
  }} else if (t > shS + 1.9) {{
    const cyc = ((t - (shS + 1.9)) % 4.4) / 1.45;
    if (cyc >= 0 && cyc <= 1) {{
      sheenPos = easeInOutSine(cyc);
      sheenStrength = 0.28 * Math.sin(sheenPos * Math.PI);
    }}
  }}
  if (sheenStrength > 0.005) {{
    ctxSheen.clearRect(0, 0, 1024, 1024);
    ctxSheen.globalCompositeOperation = 'source-over';
    ctxSheen.drawImage(moonImg, 0, 0);
    ctxSheen.save();
    ctxSheen.translate(512 + birdDx, 512 + birdDy);
    ctxSheen.rotate(birdRot);
    ctxSheen.translate(-512, -512);
    ctxSheen.drawImage(imgs.bird, 0, 0);
    ctxSheen.restore();

    ctxSheen.globalCompositeOperation = 'source-in';
    const sx = -260 + sheenPos * 1540;
    const gSheen = ctxSheen.createLinearGradient(sx - 200, 0, sx + 200, 520);
    gSheen.addColorStop(0, 'rgba(255,255,255,0)');
    gSheen.addColorStop(0.45, `rgba(225, 240, 255, ${{sheenStrength}})`);
    gSheen.addColorStop(0.55, `rgba(255, 246, 215, ${{sheenStrength * 0.9}})`);
    gSheen.addColorStop(1, 'rgba(255,255,255,0)');
    ctxSheen.fillStyle = gSheen;
    ctxSheen.fillRect(0, 0, 1024, 1024);

    ctx.save();
    ctx.globalCompositeOperation = 'screen';
    ctx.drawImage(offSheen, 0, 0);
    ctx.restore();
  }}

  // Pure-White Star (✦):
  // - In Pierce mode: flies from (76,898) -> (872,326) during 0.56s..1.20s, then pierces & anchors at beak tip!
  // - In Swoop mode: ignites at beak tip at 1.34s!
  const relBx = 872 - 512, relBy = 326 - 512;
  const cR = Math.cos(birdRot), sR = Math.sin(birdRot);
  const anchorStarX = 512 + birdDx + relBx * cR - relBy * sR;
  const anchorStarY = 512 + birdDy + relBx * sR + relBy * cR;

  // Brief sharp launch-charge glint at (62, 908) right before rocket launch (0.64s -> 0.74s)
  if (isPierce && t >= 0.64 && t < 0.74) {{
    const cp = (t - 0.64) / 0.10;
    drawNeedleStar(ctx, 76, 898, 34 * Math.sin(cp * Math.PI), 48 * Math.sin(cp * Math.PI), Math.sin(cp * Math.PI) * 0.9, 1.2);
  }}

  if (isPierce && t >= 0.72 && t < 1.06) {{
    const mp = getMeteorStarPos(t);
    const appear = clamp01((t - 0.72) / 0.06);
    const sc = 0.65 + 0.55 * mp.p;
    const hg = ctx.createRadialGradient(mp.x, mp.y, 0, mp.x, mp.y, 132 * sc);
    hg.addColorStop(0, `rgba(255,255,255,${{0.72 * appear}})`);
    hg.addColorStop(0.4, `rgba(235,244,255,${{0.28 * appear}})`);
    hg.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = hg;
    ctx.beginPath(); ctx.arc(mp.x, mp.y, 132 * sc, 0, Math.PI * 2); ctx.fill();

    // Strong supersonic speed stretch along flight vector!
    ctx.save();
    ctx.globalAlpha = appear;
    ctx.translate(mp.x, mp.y);
    ctx.rotate(flightAng);
    ctx.scale(sc * 1.62, sc * 0.64);
    ctx.rotate(-flightAng);
    ctx.drawImage(imgs.star_sprite, -128, -128);
    ctx.restore();
  }}

  if (t >= tImpact) {{
    const st = t - tImpact;
    if (isPierce && st < 0.36) {{
      const fl = Math.pow(1 - st / 0.36, 2.0) * 0.70;
      const fg = ctx.createRadialGradient(anchorStarX, anchorStarY, 0, anchorStarX, anchorStarY, 310);
      fg.addColorStop(0, `rgba(255,255,255,${{fl}})`);
      fg.addColorStop(0.4, `rgba(220,238,255,${{fl * 0.48}})`);
      fg.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.fillStyle = fg;
      ctx.beginPath(); ctx.arc(anchorStarX, anchorStarY, 310, 0, Math.PI * 2); ctx.fill();
    }}

    const rScale = isPierce ? 1.40 : 1.0;
    for (const [rDelay, rMax, rMaxA] of [[0.0, 210 * rScale, 0.50], [0.10, 140 * rScale, 0.30]]) {{
      const rt = st - rDelay;
      if (rt > 0 && rt < 1.22) {{
        const rp = easeOutCubic(rt / 1.22);
        ctx.save();
        ctx.strokeStyle = `rgba(225, 240, 255, ${{(1 - rp) * rMaxA}})`;
        ctx.lineWidth = Math.max(0.7, 3.6 * (1 - rp));
        ctx.beginPath(); ctx.arc(anchorStarX, anchorStarY, 10 + rp * rMax, 0, Math.PI * 2); ctx.stroke();
        ctx.restore();
      }}
    }}

    // Crisp starlight impact sparks
    if (st < 1.55) {{
      for (const bm of burstMotes) {{
        const bt = st - bm.delay;
        if (bt <= 0 || bt > 1.40) continue;
        const bp = easeOutCubic(bt / 1.40);
        const bx = anchorStarX + Math.cos(bm.ang) * bm.spd * (isPierce ? 1.18 : 1.0) * bp;
        const by = anchorStarY + Math.sin(bm.ang) * bm.spd * (isPierce ? 1.18 : 1.0) * bp;
        const ba = (1 - bp) * 0.85;
        ctx.fillStyle = bm.isGold ? `rgba(250, 232, 165, ${{ba}})` : `rgba(245, 250, 255, ${{ba}})`;
        ctx.beginPath(); ctx.arc(bx, by, bm.r * (1 - bp * 0.45), 0, Math.PI * 2); ctx.fill();
      }}
    }}

    const starScale = st < 0.36
      ? (isPierce ? (1.36 - 0.36 * easeOutCubic(st / 0.36)) : easeOutBackSoft(st / 0.36) * 1.05)
      : 1.0 + 0.05 * Math.exp(-(st - 0.36) * 5) + 0.06 * Math.sin(t * 2.0) * idleFactor;
    const starAlpha = isPierce ? 1.0 : clamp01(st / 0.12);
    const haloScale = 1.0 + 0.14 * Math.sin(t * 2.0) * idleFactor + (isPierce ? 0.85 : 0.62) * Math.exp(-st * 4.0);

    const hg = ctx.createRadialGradient(anchorStarX, anchorStarY, 0, anchorStarX, anchorStarY, 114 * haloScale);
    hg.addColorStop(0, `rgba(255,255,255,${{0.52 * starAlpha}})`);
    hg.addColorStop(0.4, `rgba(225,238,255,${{0.18 * starAlpha}})`);
    hg.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = hg;
    ctx.beginPath(); ctx.arc(anchorStarX, anchorStarY, 114 * haloScale, 0, Math.PI * 2); ctx.fill();

    ctx.save();
    ctx.globalAlpha = starAlpha;
    ctx.translate(anchorStarX, anchorStarY);
    ctx.scale(starScale, starScale);
    ctx.drawImage(imgs.star_sprite, -128, -128);
    ctx.restore();
  }}

  // Twinkling Pure-White Mini Stars
  if (logoMode === 'shattered') {{
    const msList = isPierce ? miniStarsPierce : miniStarsSwoop;
    for (const ms of msList) {{
      if (t < ms.delay) continue;
      const mt = t - ms.delay;
      const appear = easeOutCubic(mt / 0.48);
      const twinkle = 0.48 + 0.52 * (0.5 + 0.5 * Math.sin(t * 2.1 + ms.phase));
      const sc = appear * (0.76 + 0.30 * twinkle);
      drawNeedleStar(ctx, ms.x, ms.y, ms.rx * sc, ms.ry * sc, appear * (0.62 + 0.38 * twinkle), 1.05);
    }}
  }}

  ctx.restore();

  let phaseLabel = 'Living Idle Loop';
  if (isPierce) {{
    if (t < 0.64) phaseLabel = 'Moon-Bow Draw';
    else if (t < 1.06) phaseLabel = 'Supersonic Star Launch';
    else if (t < 1.92) phaseLabel = 'Pierce & Bird Forge (Beak→Tail)';
    else if (t < 2.85) phaseLabel = 'Moonlight Shimmer';
  }} else {{
    if (t < 1.08) phaseLabel = 'Moon-Bow Draw';
    else if (t < 1.65) phaseLabel = 'Arrow Launch & Star';
    else if (t < 2.75) phaseLabel = 'Moonlight Shimmer';
  }}
  timeBadge.textContent = `${{t.toFixed(2)}}s · ${{phaseLabel}}`;
}}

function loop(now) {{
  if (loadedCount === totalImgs) drawFrame((now - startTime) / 1000.0);
  requestAnimationFrame(loop);
}}

function restart(withSound = true) {{
  startTime = performance.now();
  if (withSound) playSfx();
}}

for (const [key, uri] of Object.entries(ASSET_URIS)) {{
  const im = new Image();
  im.onload = () => {{
    imgs[key] = im;
    loadedCount++;
    if (loadedCount === totalImgs) {{ startTime = performance.now(); requestAnimationFrame(loop); }}
  }};
  im.src = uri;
}}

const btnShattered  = document.getElementById('btnShattered');
const btnClean      = document.getElementById('btnClean');
const btnAnimPierce = document.getElementById('btnAnimPierce');
const btnAnimSwoop  = document.getElementById('btnAnimSwoop');
const btnSfxFinal   = document.getElementById('btnSfxFinal');
const btnSfxPierce  = document.getElementById('btnSfxPierce');
const btnSfxGaming  = document.getElementById('btnSfxGaming');
const btnSfxCosmic  = document.getElementById('btnSfxCosmic');
const btnReplay     = document.getElementById('btnReplay');
const btnMute       = document.getElementById('btnMute');
const btnRecord     = document.getElementById('btnRecord');

function setSfxUI(m) {{
  sfxMode = m;
  btnSfxFinal.classList.toggle('active', m === 'final');
  btnSfxPierce.classList.toggle('active', m === 'pierce');
  btnSfxGaming.classList.toggle('active', m === 'gaming');
  btnSfxCosmic.classList.toggle('active', m === 'cosmic');
}}

btnShattered.onclick  = () => {{ logoMode = 'shattered'; btnShattered.classList.add('active'); btnClean.classList.remove('active'); restart(true); }};
btnClean.onclick      = () => {{ logoMode = 'clean';     btnClean.classList.add('active'); btnShattered.classList.remove('active'); restart(true); }};
btnAnimPierce.onclick = () => {{
  animMode = 'pierce';
  btnAnimPierce.classList.add('active'); btnAnimSwoop.classList.remove('active');
  setSfxUI('final');
  statusText.textContent = 'Chế độ Mới: Ngôi sao đâm xuyên + SFX Chốt (Gaming Pierce hòa âm vang vọng kéo dài).';
  restart(true);
}};
btnAnimSwoop.onclick = () => {{
  animMode = 'swoop';
  btnAnimSwoop.classList.add('active'); btnAnimPierce.classList.remove('active');
  setSfxUI('gaming');
  statusText.textContent = 'Chế độ Cũ: Chim lượn cung tên + SFX Gaming 1 (Bass nặng ma mị).';
  restart(true);
}};
btnSfxFinal.onclick  = () => {{ setSfxUI('final');  statusText.textContent = 'Đang dùng SFX Chốt (Gaming Pierce + đuôi âm vang vọng vũ trụ từ ~0:03).'; restart(true); }};
btnSfxPierce.onclick = () => {{ setSfxUI('pierce'); statusText.textContent = 'Đang dùng SFX Gaming 2 (bản Pierce trước khi hòa vang).'; restart(true); }};
btnSfxGaming.onclick = () => {{ setSfxUI('gaming'); statusText.textContent = 'Đang dùng SFX Gaming 1 (Bass nặng ma mị).'; restart(true); }};
btnSfxCosmic.onclick = () => {{ setSfxUI('cosmic'); statusText.textContent = 'Đang dùng SFX Vũ trụ êm dịu (bản gốc).'; restart(true); }};
btnReplay.onclick    = () => restart(true);
btnMute.onclick      = () => {{
  muted = !muted;
  btnMute.textContent = muted ? '🔇 Tắt' : '🔊 Bật';
  if (muted && currentSource) {{ try {{ currentSource.stop(); }} catch(e) {{}} }}
}};

btnRecord.onclick = async () => {{
  try {{
    await ensureAudioReady();
    const videoStream = canvas.captureStream(60);
    const combined = new MediaStream([...videoStream.getVideoTracks(), ...mediaDest.stream.getAudioTracks()]);
    const mime = MediaRecorder.isTypeSupported('video/webm;codecs=vp9,opus') ? 'video/webm;codecs=vp9,opus' : 'video/webm';
    const recorder = new MediaRecorder(combined, {{ mimeType: mime, videoBitsPerSecond: 12000000 }});
    const chunks = [];
    recorder.ondataavailable = e => {{ if (e.data.size > 0) chunks.push(e.data); }};
    recorder.onstop = () => {{
      const blob = new Blob(chunks, {{ type: 'video/webm' }});
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `logo_${{logoMode}}_${{animMode}}_${{sfxMode}}_9s.webm`;
      a.click();
      statusText.textContent = 'Đã xuất xong video WebM 9 giây kèm SFX!';
      btnRecord.disabled = false;
    }};
    btnRecord.disabled = true;
    statusText.textContent = 'Đang quay 9 giây (60fps + SFX)... vui lòng chờ xong sẽ tự tải file.';
    restart(true);
    recorder.start();
    setTimeout(() => recorder.stop(), 9000);
  }} catch (err) {{
    statusText.textContent = 'Lỗi quay video: ' + err.message;
    btnRecord.disabled = false;
  }}
}};
</script>
</body>
</html>
"""

with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(html)
print("Built full 4-video x 3-SFX HTML5 Studio:", OUT_HTML)
