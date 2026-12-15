import os
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

OUT_WAV = r"D:\AI_temp_tool\logo_animations\moonlight_logo_sfx.wav"
SR = 44100
DUR = 9.0
N = int(SR * DUR)
t = np.arange(N, dtype=np.float64) / SR

L = np.zeros(N, dtype=np.float64)
R = np.zeros(N, dtype=np.float64)

def add_stereo(sig_l, sig_r, start_s=0.0):
    i0 = int(start_s * SR)
    i1 = min(N, i0 + len(sig_l))
    if i1 > i0:
        L[i0:i1] += sig_l[:i1 - i0]
        R[i0:i1] += sig_r[:i1 - i0]

def crystal_chime(freq, dur, amp=0.14, pan=0.0, attack_s=0.012, brightness=0.88):
    """Silky, ethereal floating crystal-glass chime (pure smooth envelope, zero click/glitch)."""
    n = int(dur * SR)
    tt = np.arange(n, dtype=np.float64) / SR
    att = np.sin(np.clip(tt / attack_s, 0.0, 1.0) * (np.pi * 0.5)) ** 2
    env1 = att * np.exp(-tt / (dur * 0.36))
    env2 = att * np.exp(-tt / (dur * 0.18))
    env3 = att * np.exp(-tt / (dur * 0.08))

    det = 0.0022
    s_l = (
        1.00 * env1 * np.sin(2 * np.pi * freq * (1 - det) * tt) +
        0.28 * brightness * env2 * np.sin(2 * np.pi * (freq * 2.0) * tt + 0.3) +
        0.10 * brightness * env3 * np.sin(2 * np.pi * (freq * 3.002) * tt + 1.0)
    )
    s_r = (
        1.00 * env1 * np.sin(2 * np.pi * freq * (1 + det) * tt + 0.2) +
        0.28 * brightness * env2 * np.sin(2 * np.pi * (freq * 2.001) * tt + 0.7) +
        0.10 * brightness * env3 * np.sin(2 * np.pi * (freq * 2.998) * tt + 1.4)
    )
    tail_fade = np.clip((dur - tt) / 0.14, 0.0, 1.0)
    pl = np.sqrt(0.5 * (1.0 - pan))
    pr = np.sqrt(0.5 * (1.0 + pan))
    return s_l * tail_fade * amp * pl, s_r * tail_fade * amp * pr

def stardust_grain(freq, dur, amp, pan):
    n = int(dur * SR)
    tt = np.arange(n, dtype=np.float64) / SR
    win = np.sin(np.pi * tt / dur) ** 2
    ph = 2 * np.pi * freq * (tt + 0.008 * tt * tt)
    s = np.sin(ph) * win * amp
    return s * np.sqrt(0.5 * (1.0 - pan)), s * np.sqrt(0.5 * (1.0 + pan))

rng = np.random.default_rng(202612)

# ==============================================================================
# 1. COSMIC DEEP BASS BED & MYSTERIOUS ETHEREAL SPACE PAD (0.0s -> 9.0s)
# ==============================================================================
bass_env = (1.0 - np.exp(-t / 0.55)) * np.clip((DUR - t) / 1.1, 0.0, 1.0)
bass_swell = 0.62 + 0.38 * np.exp(-((t - 1.48) / 1.25) ** 2) + 0.14 * np.sin(2 * np.pi * 0.26 * t)
bass_l = (
    0.20 * np.sin(2 * np.pi * 73.42 * t) +
    0.09 * np.sin(2 * np.pi * 110.00 * t + 0.3) +
    0.06 * np.sin(2 * np.pi * 146.83 * t + 0.6) * (0.6 + 0.4 * np.sin(2*np.pi*0.18*t))
)
bass_r = (
    0.20 * np.sin(2 * np.pi * 73.42 * t + 0.08) +
    0.09 * np.sin(2 * np.pi * 110.08 * t + 0.5) +
    0.06 * np.sin(2 * np.pi * 146.75 * t + 0.9) * (0.6 + 0.4 * np.cos(2*np.pi*0.18*t))
)
L += bass_l * bass_env * bass_swell
R += bass_r * bass_env * bass_swell

pad_env = (1.0 - np.exp(-t / 0.75)) * np.clip((DUR - t) / 1.25, 0.0, 1.0)
pad_l, pad_r = np.zeros(N), np.zeros(N)
pad_voices = [
    (220.00, 0.044, 0.18),
    (293.66, 0.042, 0.21),
    (329.63, 0.036, 0.25),
    (440.00, 0.032, 0.16),
    (523.25, 0.022, 0.29),
    (659.25, 0.024, 0.22),
    (739.99, 0.017, 0.20),
]
for idx, (freq, amp, lfo_hz) in enumerate(pad_voices):
    mod = 0.72 + 0.28 * np.sin(2 * np.pi * lfo_hz * t + idx * 1.1)
    if freq > 700:
        mod *= np.clip((t - 1.20) / 0.85, 0.0, 1.0)
    elif 500 < freq < 550:
        mod *= (1.0 - 0.65 * np.clip((t - 1.35) / 1.0, 0.0, 1.0))
    pad_l += amp * mod * np.sin(2 * np.pi * freq * 0.9982 * t + idx)
    pad_r += amp * mod * np.sin(2 * np.pi * freq * 1.0018 * t + idx + 0.6)
L += pad_l * pad_env
R += pad_r * pad_env

# ==============================================================================
# 2. FLOATING COSMIC STARDUST SHIMMER BED (continuous 0.0s -> 9.0s)
# ==============================================================================
dust_scale = [2217.46, 2349.32, 2637.02, 2959.96, 3520.00, 3951.07, 4434.92, 5274.04, 5919.91, 6644.88]
for _ in range(135):
    t0 = rng.uniform(0.04, 8.35)
    density_amp = 1.28 if (0.10 < t0 < 3.0) else 0.72
    freq = float(rng.choice(dust_scale)) * rng.uniform(0.996, 1.004)
    gdur = rng.uniform(0.13, 0.36)
    gamp = rng.uniform(0.006, 0.018) * density_amp
    gpan = rng.uniform(-0.85, 0.85)
    gl, gr = stardust_grain(freq, gdur, gamp, gpan)
    add_stereo(gl, gr, t0)

space_l = sosfilt(butter(3, [1800, 6200], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(N))
space_r = sosfilt(butter(3, [1800, 6200], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(N))
space_env = (0.014 + 0.012 * np.sin(2 * np.pi * 0.28 * t)) * np.clip(t / 0.55, 0.0, 1.0) * np.clip((DUR - t) / 1.0, 0.0, 1.0)
L += space_l * space_env
R += space_r * space_env

# ==============================================================================
# 3. BEAT 1 (0.08s - 1.08s): SNAPPY SILKY MOON-BOW DRAW FROM UPPER-LEFT TIP
# ==============================================================================
n_m = int(1.25 * SR)
tm = np.arange(n_m, dtype=np.float64) / SR
m_air_l = sosfilt(butter(4, [420, 1850], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(n_m))
m_air_r = sosfilt(butter(4, [420, 1850], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(n_m))
m_env = np.sin(np.clip(tm / 1.12, 0.0, 1.0) * np.pi) ** 1.5 * 0.16
add_stereo(m_air_l * m_env, m_air_r * m_env, 0.06)

trace_notes = [
    (0.09, 1174.66, 1.8, 0.068, -0.65),
    (0.28, 1318.51, 1.7, 0.062, -0.35),
    (0.48, 1479.98, 1.7, 0.064,  0.00),
    (0.70, 1760.00, 1.8, 0.070,  0.30),
    (0.92, 1975.53, 1.9, 0.058,  0.48),
]
for t0, f, d, a, p in trace_notes:
    cl, cr = crystal_chime(f, d, amp=a, pan=p, attack_s=0.018, brightness=0.82)
    add_stereo(cl, cr, t0)

# ==============================================================================
# 4. BEAT 2 (0.62s - 1.38s): PUNCHY BOW-SHOT SWOOP -> STAR CLIMAX AT t = 1.36s!
# ==============================================================================
n_g = int(1.05 * SR)
tg = np.arange(n_g, dtype=np.float64) / SR
g_low_l = sosfilt(butter(4, [240, 1100], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(n_g))
g_low_r = sosfilt(butter(4, [240, 1100], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(n_g))
g_hi_l  = sosfilt(butter(4, [1600, 5200], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(n_g))
g_hi_r  = sosfilt(butter(4, [1600, 5200], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(n_g))
# Snappy bow-release acceleration peaking right into t = 1.36s (0.72s into buffer)
g_env1 = np.exp(-((tg - 0.64) / 0.26) ** 2) * np.clip(tg / 0.16, 0.0, 1.0)
g_env2 = np.exp(-((tg - 0.72) / 0.14) ** 2) * np.clip(tg / 0.22, 0.0, 1.0)
add_stereo(g_low_l * g_env1 * 0.28 + g_hi_l * g_env2 * 0.15,
           g_low_r * g_env1 * 0.28 + g_hi_r * g_env2 * 0.15, 0.62)

# PUNCHY VELVETY COSMIC BASS IMPACT at t = 1.35s (86 Hz -> 55 Hz glide!)
n_sub = int(2.8 * SR)
ts = np.arange(n_sub, dtype=np.float64) / SR
sub_att = np.sin(np.clip(ts / 0.026, 0.0, 1.0) * np.pi * 0.5) ** 2
sub_env = sub_att * np.exp(-ts / 1.05)
inst_f = 55.0 + 31.0 * np.exp(-ts / 0.16)
sub_phase = 2 * np.pi * np.cumsum(inst_f) / SR
sub_sig = (0.38 * np.sin(sub_phase) + 0.15 * np.sin(sub_phase * 2.0)) * sub_env
add_stereo(sub_sig, sub_sig, 1.35)

# Crisp luminous star-ignition glass-harp chord at t = 1.36s
star_chord = [
    (880.00,  3.8, 0.18, -0.18, 0.92),
    (1174.66, 3.6, 0.16,  0.15, 0.92),
    (1318.51, 3.5, 0.16, -0.22, 0.96),
    (1479.98, 3.3, 0.15,  0.24, 1.00),
    (1760.00, 3.1, 0.14, -0.10, 1.08),
    (2637.02, 2.5, 0.085, 0.20, 0.92),
]
for idx, (f, d, a, p, br) in enumerate(star_chord):
    cl, cr = crystal_chime(f, d, amp=a, pan=p, attack_s=0.011, brightness=br)
    add_stereo(cl, cr, 1.355 + idx * 0.012)

# ==============================================================================
# 5. BEAT 3 (1.68s - 2.85s): SECOND VFX MOONLIGHT SHIMMER & CRYSTAL CASCADE
# ==============================================================================
n_sh = int(1.5 * SR)
tsh = np.arange(n_sh, dtype=np.float64) / SR
sh_l = sosfilt(butter(4, [2600, 7800], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(n_sh))
sh_r = sosfilt(butter(4, [2600, 7800], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(n_sh))
sh_env = np.exp(-((tsh - 0.56) / 0.34) ** 2) * 0.075
add_stereo(sh_l * sh_env, sh_r * sh_env, 1.66)

shimmer_cascade = [
    (1.70, 1760.00, 2.0, 0.068, -0.50),
    (1.82, 1975.53, 1.9, 0.064, -0.30),
    (1.95, 2217.46, 1.9, 0.062, -0.08),
    (2.09, 2637.02, 1.8, 0.060,  0.14),
    (2.24, 2959.96, 1.8, 0.058,  0.34),
    (2.40, 3520.00, 1.8, 0.050,  0.50),
    (2.58, 2959.96, 2.0, 0.044,  0.20),
    (2.76, 2637.02, 2.2, 0.038, -0.10),
]
for t0, f, d, a, p in shimmer_cascade:
    cl, cr = crystal_chime(f, d, amp=a, pan=p, attack_s=0.014, brightness=0.82)
    add_stereo(cl, cr, t0)

# ==============================================================================
# 6. BEAT 4 (3.2s - 8.2s): LIVING IDLE COSMIC CHIME DROPS
# ==============================================================================
for t0, f, p in [
    (4.10, 2637.02, -0.38),
    (5.35, 2959.96,  0.35),
    (6.60, 2217.46, -0.22),
    (7.65, 3520.00,  0.28),
]:
    cl, cr = crystal_chime(f, 1.8, amp=0.026, pan=p, attack_s=0.022, brightness=0.65)
    add_stereo(cl, cr, t0)

# ==============================================================================
# 7. LUSH COSMIC CATHEDRAL STEREO REVERB
# ==============================================================================
def apply_cosmic_reverb(sig_l, sig_r):
    sos_hp = butter(2, 160, btype='highpass', fs=SR, output='sos')
    mid_l, mid_r = sosfilt(sos_hp, sig_l), sosfilt(sos_hp, sig_r)
    wet_l, wet_r = np.zeros_like(sig_l), np.zeros_like(sig_r)
    taps = [
        (0.053, 0.34, 0.25), (0.107, 0.28, 0.32), (0.173, 0.24, 0.21),
        (0.263, 0.20, 0.23), (0.389, 0.16, 0.18), (0.547, 0.13, 0.14),
        (0.761, 0.10, 0.11), (1.033, 0.07, 0.08), (1.381, 0.045, 0.05),
    ]
    for d_s, gl, gr in taps:
        shift = int(d_s * SR)
        if shift < len(sig_l):
            wet_l[shift:] += mid_l[:-shift] * gl + mid_r[:-shift] * (gr * 0.45)
            wet_r[shift:] += mid_r[:-shift] * gr + mid_l[:-shift] * (gl * 0.45)
    sos_lp = butter(2, 5800, btype='lowpass', fs=SR, output='sos')
    return sig_l * 0.82 + sosfilt(sos_lp, wet_l) * 0.62, sig_r * 0.82 + sosfilt(sos_lp, wet_r) * 0.62

L, R = apply_cosmic_reverb(L, R)

fade_end = np.clip((DUR - t) / 0.85, 0.0, 1.0)
L *= fade_end
R *= fade_end
peak = max(np.max(np.abs(L)), np.max(np.abs(R)), 1e-6)
gain = 0.86 / peak
stereo = np.stack([L * gain, R * gain], axis=1)
wavfile.write(OUT_WAV, SR, np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16))
print("Resynced punchy 9s cosmic SFX:", OUT_WAV)
