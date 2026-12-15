import os
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

BASE = r"D:\AI_temp_tool\logo_animations"
PIERCE_WAV = os.path.join(BASE, "moonlight_logo_sfx_gaming_pierce.wav")
COSMIC_WAV = os.path.join(BASE, "moonlight_logo_sfx.wav")
OUT_WAV    = os.path.join(BASE, "moonlight_logo_sfx_final_blend.wav")

sr1, d_pierce = wavfile.read(PIERCE_WAV)
sr2, d_cosmic = wavfile.read(COSMIC_WAV)
assert sr1 == sr2 == 44100
SR = sr1

p = d_pierce.astype(np.float64) / 32767.0
c = d_cosmic.astype(np.float64) / 32767.0
N = min(len(p), len(c))
p, c = p[:N], c[:N]
t = np.arange(N, dtype=np.float64) / SR
DUR = N / float(SR)

# Separate cosmic's luminous echoing mid/highs (>160 Hz) from sub-bass so bass stays tight & phase-clean
sos_hp = butter(2, 160, btype='highpass', fs=SR, output='sos')
c_mid_l = sosfilt(sos_hp, c[:, 0])
c_mid_r = sosfilt(sos_hp, c[:, 1])

# Smooth S-curve crossfade envelope starting at 2.0s, reaching full resonant bloom at 3.0s -> 9.0s
def smoothstep(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * (3.0 - 2.0 * x)

tail_blend = smoothstep((t - 1.95) / 1.15)  # 0.0 before 1.95s -> 1.0 by 3.10s

# Pierce stays 100% punchy during 0.0-2.0s, then eases subtly to 0.62 so the vast cosmic echo breathes wide open!
pierce_gain = 1.0 - 0.36 * tail_blend
cosmic_gain = 0.92 * tail_blend

mix_l = p[:, 0] * pierce_gain + c_mid_l * cosmic_gain + c[:, 0] * (0.28 * tail_blend)
mix_r = p[:, 1] * pierce_gain + c_mid_r * cosmic_gain + c[:, 1] * (0.28 * tail_blend)

# Add a dedicated ethereal long-tail cathedral shimmer echo specifically blooming from the impact & 2.5s+ resonance
sos_band = butter(2, [340, 5200], btype='bandpass', fs=SR, output='sos')
send_env = smoothstep((t - 1.18) / 0.25)  # captures impact shimmer + forge + 3s+ cosmic tail
send_l = sosfilt(sos_band, (p[:, 0] * 0.55 + c[:, 0] * 0.75) * send_env)
send_r = sosfilt(sos_band, (p[:, 1] * 0.55 + c[:, 1] * 0.75) * send_env)

echo_l = np.zeros(N, dtype=np.float64)
echo_r = np.zeros(N, dtype=np.float64)
# Wide stereo lush echoing cathedral taps creating that haunting floating 3s->9s space tail!
long_taps = [
    (0.311, 0.28, 0.20),
    (0.563, 0.22, 0.27),
    (0.887, 0.20, 0.16),
    (1.277, 0.16, 0.19),
    (1.741, 0.13, 0.11),
    (2.267, 0.095, 0.11),
    (2.861, 0.070, 0.060),
    (3.529, 0.045, 0.052),
]
for d_s, gl, gr in long_taps:
    sh = int(d_s * SR)
    if sh < N:
        echo_l[sh:] += send_l[:-sh] * gl + send_r[:-sh] * (gr * 0.5)
        echo_r[sh:] += send_r[:-sh] * gr + send_l[:-sh] * (gl * 0.5)

# Smoothly reveal the extra cathedral echo mainly from 2.2s onward so the 1.20s impact stays razor-tight!
echo_reveal = smoothstep((t - 1.85) / 1.15)
out_l = mix_l + echo_l * (0.48 * echo_reveal)
out_r = mix_r + echo_r * (0.48 * echo_reveal)

# Gentle end fade-out over the last 1.0s & warm clean mastering limiter
fade_end = np.clip((DUR - t) / 1.0, 0.0, 1.0)
out_l *= fade_end
out_r *= fade_end

peak = max(np.max(np.abs(out_l)), np.max(np.abs(out_r)), 1e-6)
out_l = np.tanh((out_l / peak) * 1.12) * 0.90
out_r = np.tanh((out_r / peak) * 1.12) * 0.90

stereo = np.stack([out_l, out_r], axis=1)
wavfile.write(OUT_WAV, SR, np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16))
print("Created final blended SFX:", OUT_WAV)
