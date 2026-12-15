import os
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

BASE = r"D:\AI_temp_tool\logo_animations"
OUT_GAMING_1 = os.path.join(BASE, "moonlight_logo_sfx_gaming.wav")
OUT_GAMING_2 = os.path.join(BASE, "moonlight_logo_sfx_gaming_pierce.wav")

SR = 44100
DUR = 9.0
N = int(SR * DUR)
t = np.arange(N, dtype=np.float64) / SR

def make_crystal_chime(freq, dur, amp=0.14, pan=0.0, attack_s=0.010, brightness=0.90):
    n = int(dur * SR)
    tt = np.arange(n, dtype=np.float64) / SR
    att = np.sin(np.clip(tt / attack_s, 0.0, 1.0) * (np.pi * 0.5)) ** 2
    env1 = att * np.exp(-tt / (dur * 0.35))
    env2 = att * np.exp(-tt / (dur * 0.16))
    env3 = att * np.exp(-tt / (dur * 0.07))
    det = 0.0024
    sl = (
        1.00 * env1 * np.sin(2*np.pi * freq*(1-det) * tt) +
        0.30 * brightness * env2 * np.sin(2*np.pi * (freq*2.0) * tt + 0.3) +
        0.12 * brightness * env3 * np.sin(2*np.pi * (freq*3.002) * tt + 1.0)
    )
    sr = (
        1.00 * env1 * np.sin(2*np.pi * freq*(1+det) * tt + 0.2) +
        0.30 * brightness * env2 * np.sin(2*np.pi * (freq*2.001) * tt + 0.7) +
        0.12 * brightness * env3 * np.sin(2*np.pi * (freq*2.998) * tt + 1.4)
    )
    fade = np.clip((dur - tt) / 0.14, 0.0, 1.0)
    return sl * fade * amp * np.sqrt(0.5*(1-pan)), sr * fade * amp * np.sqrt(0.5*(1+pan))

def make_metallic_glint(base_freq, dur, amp=0.17, pan=0.0, crispness=1.0):
    n = int(dur * SR)
    tt = np.arange(n, dtype=np.float64) / SR
    att = np.sin(np.clip(tt / 0.0025, 0.0, 1.0) * (np.pi * 0.5)) ** 2
    ratios = [(1.0, 1.0, 0.42), (2.0, 0.55*crispness, 0.25), (2.756, 0.30*crispness, 0.15), (3.998, 0.20*crispness, 0.10), (5.404, 0.10*crispness, 0.055)]
    sl, sr = np.zeros(n), np.zeros(n)
    for r, a, dec in ratios:
        env = att * np.exp(-tt / (dur * dec))
        sl += a * env * (1.0 + 0.11*np.sin(2*np.pi*10.5*tt)) * np.sin(2*np.pi * base_freq*r*0.999 * tt)
        sr += a * env * (1.0 + 0.11*np.cos(2*np.pi*10.5*tt)) * np.sin(2*np.pi * base_freq*r*1.001 * tt + 0.4)
    fade = np.clip((dur - tt) / 0.12, 0.0, 1.0)
    return sl * fade * amp * np.sqrt(0.5*(1-pan)), sr * fade * amp * np.sqrt(0.5*(1+pan))

def make_stardust_grain(freq, dur, amp, pan):
    n = int(dur * SR)
    tt = np.arange(n, dtype=np.float64) / SR
    win = np.sin(np.pi * tt / dur) ** 2
    s = np.sin(2*np.pi * freq * (tt + 0.008 * tt * tt)) * win * amp
    return s * np.sqrt(0.5*(1-pan)), s * np.sqrt(0.5*(1+pan))

def apply_cosmic_reverb(sig_l, sig_r):
    # Keep sub-bass (<150 Hz) ultra-clean, deep, and tight while soaking mids/highs in vast eerie cosmic cathedral reverb!
    sos_hp = butter(2, 155, btype='highpass', fs=SR, output='sos')
    mid_l, mid_r = sosfilt(sos_hp, sig_l), sosfilt(sos_hp, sig_r)
    wet_l, wet_r = np.zeros_like(sig_l), np.zeros_like(sig_r)
    taps = [
        (0.053, 0.36, 0.27), (0.109, 0.30, 0.34), (0.179, 0.25, 0.22),
        (0.271, 0.21, 0.24), (0.401, 0.17, 0.19), (0.569, 0.135, 0.145),
        (0.787, 0.10, 0.11), (1.061, 0.07, 0.08), (1.423, 0.045, 0.05),
    ]
    for d_s, gl, gr in taps:
        shift = int(d_s * SR)
        if shift < len(sig_l):
            wet_l[shift:] += mid_l[:-shift]*gl + mid_r[:-shift]*(gr*0.48)
            wet_r[shift:] += mid_r[:-shift]*gr + mid_l[:-shift]*(gl*0.48)
    sos_lp = butter(2, 6000, btype='lowpass', fs=SR, output='sos')
    return sig_l*0.84 + sosfilt(sos_lp, wet_l)*0.62, sig_r*0.84 + sosfilt(sos_lp, wet_r)*0.62

def build_sfx(out_path, is_pierce=False, seed=202699):
    rng = np.random.default_rng(seed)
    L = np.zeros(N, dtype=np.float64)
    R = np.zeros(N, dtype=np.float64)

    def add(sl, sr, start_s=0.0):
        i0 = int(start_s * SR)
        i1 = min(N, i0 + len(sl))
        if i1 > i0:
            L[i0:i1] += sl[:i1-i0]
            R[i0:i1] += sr[:i1-i0]

    # Impact timing: Edition 1 (bird swoop 1.35s) vs Edition 2 (FASTER, POWERFUL Star-Pierce at 1.06s!)
    t_impact = 1.06 if is_pierce else 1.35
    t_beat3  = 1.85 if is_pierce else 1.68

    # ==========================================================================
    # 1. HEAVY VELVETY COSMIC SUB-BASS & EERIE HAUNTING SPACE CHOIR PAD (0s -> 9s)
    # ==========================================================================
    bass_env = (1.0 - np.exp(-t / 0.40)) * np.clip((DUR - t) / 1.1, 0.0, 1.0)
    bass_swell = 0.65 + 0.35 * np.exp(-((t - (t_impact + 0.12)) / 1.1) ** 2) + 0.13 * np.sin(2*np.pi*0.24*t)
    # Deeper, heavier chest-felt sub-bass: D1/A1 hybrid (49Hz/55Hz) + D2 (73.42Hz) + dark fifth A2 (110Hz)
    bass_l = (
        0.16 * np.sin(2*np.pi * 55.00 * t) +                        # Deep A1 dark sub floor
        0.24 * np.sin(2*np.pi * 73.42 * t) +                        # Heavy D2 cosmic bass core
        0.11 * np.sin(2*np.pi * 110.00 * t + 0.25) +                # Resonant dark fifth
        0.06 * np.tanh(1.6 * np.sin(2*np.pi * 146.83 * t + 0.5)) * (0.55 + 0.45*np.sin(2*np.pi*0.17*t))
    )
    bass_r = (
        0.16 * np.sin(2*np.pi * 55.00 * t + 0.05) +
        0.24 * np.sin(2*np.pi * 73.42 * t + 0.09) +
        0.11 * np.sin(2*np.pi * 110.10 * t + 0.45) +
        0.06 * np.tanh(1.6 * np.sin(2*np.pi * 146.72 * t + 0.8)) * (0.55 + 0.45*np.cos(2*np.pi*0.17*t))
    )
    L += bass_l * bass_env * bass_swell
    R += bass_r * bass_env * bass_swell

    # Haunting / Eerie Cosmic Pad ("ma mị vũ trụ hơn nữa"):
    # Dark D minor add9 + subtle eerie minor-6th (Bb4) / glass-choir shimmer slowly morphing into wide cosmic mystery
    pad_env = (1.0 - np.exp(-t / 0.65)) * np.clip((DUR - t) / 1.3, 0.0, 1.0)
    pad_l, pad_r = np.zeros(N), np.zeros(N)
    eerie_voices = [
        (146.83, 0.042, 0.14),  # D3 dark root
        (220.00, 0.044, 0.17),  # A3
        (261.63, 0.026, 0.23),  # C4 (mysterious minor 7th)
        (293.66, 0.040, 0.19),  # D4
        (329.63, 0.038, 0.26),  # E4 (haunting add9 tension)
        (349.23, 0.028, 0.21),  # F4 (eerie minor third -> dark arcane mood!)
        (466.16, 0.018, 0.31),  # Bb4 (brief eerie cosmic mystery before impact, fades softly after)
        (659.25, 0.022, 0.20),  # E5
        (880.00, 0.015, 0.16),  # A5 high ethereal glass veil
    ]
    for idx, (freq, amp, lfo_hz) in enumerate(eerie_voices):
        mod = 0.68 + 0.32 * np.sin(2*np.pi * lfo_hz * t + idx * 1.3)
        if 460 < freq < 475:  # Bb4 haunts the opening & gently recedes on star bloom
            mod *= (1.0 - 0.72 * np.clip((t - t_impact) / 1.4, 0.0, 1.0))
        # Subtle slow eerie pitch-shimmer vibrato (±0.2%)
        vib = 1.0 + 0.0020 * np.sin(2*np.pi * (0.28 + 0.04*idx) * t + idx)
        pad_l += amp * mod * np.sin(2*np.pi * freq * 0.9978 * vib * t + idx)
        pad_r += amp * mod * np.sin(2*np.pi * freq * 1.0022 * vib * t + idx + 0.7)
    # Warm lowpass on eerie pad so it sounds ghostly & velvety
    sos_pad = butter(2, 2400, btype='lowpass', fs=SR, output='sos')
    L += sosfilt(sos_pad, pad_l) * pad_env
    R += sosfilt(sos_pad, pad_r) * pad_env

    # ==========================================================================
    # 2. PRESERVED FLOATING COSMIC STARDUST SHIMMER BED (0.0s -> 9.0s)
    # ==========================================================================
    dust_scale = [2217.46, 2349.32, 2637.02, 2959.96, 3520.00, 3951.07, 4434.92, 5274.04, 5919.91, 6644.88]
    for _ in range(145):
        t0 = rng.uniform(0.04, 8.35)
        dens = 1.25 if (0.10 < t0 < 3.1) else 0.78
        freq = float(rng.choice(dust_scale)) * rng.uniform(0.996, 1.004)
        gl, gr = make_stardust_grain(freq, rng.uniform(0.13, 0.36), rng.uniform(0.0065, 0.0185)*dens, rng.uniform(-0.85, 0.85))
        add(gl, gr, t0)

    sp_l = sosfilt(butter(3, [1800, 6200], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(N))
    sp_r = sosfilt(butter(3, [1800, 6200], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(N))
    sp_env = (0.014 + 0.012*np.sin(2*np.pi*0.28*t)) * np.clip(t/0.45, 0, 1) * np.clip((DUR-t)/1.0, 0, 1)
    L += sp_l * sp_env
    R += sp_r * sp_env

    # ==========================================================================
    # 3. GAMING TENSION RISER & MOON-BOW TRACE (0.06s -> t_impact)
    # ==========================================================================
    rise_dur = t_impact - 0.04
    n_r = int(rise_dur * SR)
    tr = np.arange(n_r, dtype=np.float64) / SR
    pr = np.clip(tr / (rise_dur - 0.04), 0.0, 1.0)
    # Dark tense metallic-energy riser sweeping sharply right up to impact!
    f_r = 220.0 * np.power(4.0, pr ** 1.85)
    ph_r = 2*np.pi * np.cumsum(f_r) / SR
    fm_r = 0.32 * (pr ** 1.4) * np.sin(ph_r * 2.0)
    r_env = (np.sin(np.clip(tr/0.18, 0, 1)*np.pi*0.5)**2) * (pr ** 1.3) * np.clip((rise_dur - tr)/0.025, 0, 1)
    spin_ph = 2*np.pi * np.cumsum(5.0 + 18.0*(pr**1.7)) / SR
    add(np.sin(ph_r*0.998 + fm_r) * r_env * (0.75 + 0.25*np.sin(spin_ph)) * 0.13,
        np.sin(ph_r*1.002 + fm_r + 0.3) * r_env * (0.75 + 0.25*np.cos(spin_ph)) * 0.13, 0.04)

    # Low pulsing dark sub-riser building anticipation into impact
    sub_r_f = 55.0 + 45.0 * (pr ** 2.2)
    sub_r_sig = np.sin(2*np.pi * np.cumsum(sub_r_f) / SR) * (pr ** 1.6) * np.clip((rise_dur - tr)/0.02, 0, 1) * 0.18
    add(sub_r_sig, sub_r_sig, 0.04)

    # Crisp moon-arc trace chimes
    t_scale = 0.78 if is_pierce else 1.0
    for t0, f, d, a, p in [
        (0.08, 1174.66, 1.5, 0.062, -0.68),
        (0.26*t_scale, 1318.51, 1.5, 0.058, -0.35),
        (0.46*t_scale, 1479.98, 1.5, 0.062,  0.00),
        (0.68*t_scale, 1760.00, 1.6, 0.066,  0.32),
        (0.88*t_scale, 1975.53, 1.6, 0.058,  0.50),
    ]:
        cl, cr = make_crystal_chime(f, d, amp=a, pan=p, attack_s=0.011, brightness=0.92)
        add(cl, cr, t0)

    # ==========================================================================
    # 4. SUPERSONIC LAUNCH WHOOSH -> DECISIVE HEAVY-BASS GAMING IMPACT AT t_impact!
    # ==========================================================================
    whoosh_start = 0.70 if is_pierce else 0.62
    whoosh_dur = (t_impact - whoosh_start) + 0.18
    n_g = int(whoosh_dur * SR)
    tg = np.arange(n_g, dtype=np.float64) / SR
    wr_l, wr_r = rng.standard_normal(n_g), rng.standard_normal(n_g)
    wb_l = sosfilt(butter(4, [240, 1650], btype='bandpass', fs=SR, output='sos'), wr_l)
    wb_r = sosfilt(butter(4, [240, 1650], btype='bandpass', fs=SR, output='sos'), wr_r)
    ws_l = sosfilt(butter(4, [2200, 7800], btype='bandpass', fs=SR, output='sos'), wr_l)
    ws_r = sosfilt(butter(4, [2200, 7800], btype='bandpass', fs=SR, output='sos'), wr_r)
    t_pk = t_impact - whoosh_start
    pan_g = np.clip(-0.82 + 1.58 * (tg / max(t_pk, 0.08)), -0.82, 0.76)
    pl_g, pr_g = np.sqrt(0.5*(1-pan_g)), np.sqrt(0.5*(1+pan_g))
    env_b = np.exp(-((tg - (t_pk - 0.035)) / (0.11 if is_pierce else 0.22)) ** 2) * np.clip(tg/0.045, 0, 1)
    env_s = np.exp(-((tg - (t_pk - 0.006)) / (0.055 if is_pierce else 0.11)) ** 2) * np.clip(tg/0.06, 0, 1)
    # Blazing high-velocity supersonic star-meteor zip whistle on pierce edition!
    meteor_l = meteor_r = 0.0
    if is_pierce:
        pm = np.clip(tg / max(t_pk, 0.08), 0.0, 1.0)
        fm = 880.0 + 2500.0 * (pm ** 1.9)
        me = (np.sin(pm * np.pi) ** 1.1) * np.clip((t_pk + 0.015 - tg)/0.015, 0, 1) * 0.13
        m_sig = np.sin(2*np.pi * np.cumsum(fm) / SR) * me
        meteor_l, meteor_r = m_sig * pl_g, m_sig * pr_g

    add((wb_l*env_b*(0.40 if is_pierce else 0.34) + ws_l*env_s*(0.36 if is_pierce else 0.22)) * pl_g + meteor_l,
        (wb_r*env_b*(0.40 if is_pierce else 0.34) + ws_r*env_s*(0.36 if is_pierce else 0.22)) * pr_g + meteor_r, whoosh_start)

    # --- MASSIVE HEAVY-BASS DECISIVE GAMING IMPACT AT t_impact ---
    n_pk = int(0.40 * SR)
    tpk = np.arange(n_pk, dtype=np.float64) / SR
    pk_att = np.sin(np.clip(tpk / 0.003, 0, 1) * np.pi * 0.5) ** 2
    pk_env = pk_att * np.exp(-tpk / 0.095)
    pk_f = 42.0 + 195.0 * np.exp(-tpk / 0.022)
    pk_amp = 0.64 if is_pierce else 0.52
    pk_sig = np.tanh(2.2 * np.sin(2*np.pi * np.cumsum(pk_f) / SR)) * pk_env * pk_amp
    add(pk_sig, pk_sig, t_impact)

    # B) Heavy Deep Sub-Bass Drop (46 Hz seismic chest floor + 73.4 Hz D2 + saturated dark gaming braam!)
    n_sub = int(3.6 * SR)
    ts = np.arange(n_sub, dtype=np.float64) / SR
    sub_att = np.sin(np.clip(ts / 0.014, 0, 1) * np.pi * 0.5) ** 2
    sub_env = sub_att * np.exp(-ts / 1.35)
    f_sub_drop = 46.0 + 38.0 * np.exp(-ts / 0.13)  # drops deep to 46 Hz!
    sub_ph = 2*np.pi * np.cumsum(f_sub_drop) / SR
    sub_floor = (0.48 * np.sin(sub_ph) + 0.24 * np.sin(2*np.pi * 73.42 * ts)) * sub_env

    # Dark cinematic gaming synth-braam (D2 + A2 + F3 eerie minor color, filtered warm at 380Hz)
    br_l_raw = np.tanh(2.6 * (np.sin(2*np.pi*73.42*0.997*ts) + 0.60*np.sin(2*np.pi*110.0*ts) + 0.45*np.sin(2*np.pi*146.83*ts) + 0.25*np.sin(2*np.pi*174.61*ts)))
    br_r_raw = np.tanh(2.6 * (np.sin(2*np.pi*73.42*1.003*ts + 0.3) + 0.60*np.sin(2*np.pi*110.12*ts) + 0.45*np.sin(2*np.pi*146.95*ts) + 0.25*np.sin(2*np.pi*174.80*ts)))
    sos_br = butter(3, 390, btype='lowpass', fs=SR, output='sos')
    br_env = sub_att * np.exp(-ts / 0.95) * (0.28 if is_pierce else 0.25)
    add(sub_floor + sosfilt(sos_br, br_l_raw) * br_env,
        sub_floor + sosfilt(sos_br, br_r_raw) * br_env, t_impact)

    # C) Razor-sharp Gaming Metallic-Crystal Star-Pierce Lock-In ("SHING-TING!")
    gl1_l, gl1_r = make_metallic_glint(1760.0, 2.8, amp=(0.24 if is_pierce else 0.20), pan=0.18, crispness=1.15)
    add(gl1_l, gl1_r, t_impact + 0.002)
    gl2_l, gl2_r = make_metallic_glint(2637.02, 2.3, amp=(0.15 if is_pierce else 0.13), pan=-0.14, crispness=1.15)
    add(gl2_l, gl2_r, t_impact + 0.012)

    # D) Eerie Majestic Celestial Impact Chord
    chord = [
        (880.00,  3.8, 0.14, -0.22, 0.90),
        (1174.66, 3.6, 0.13,  0.18, 0.92),
        (1318.51, 3.5, 0.14, -0.24, 0.96),
        (1479.98, 3.3, 0.12,  0.25, 1.00),
        (1760.00, 3.0, 0.11, -0.10, 1.05),
    ]
    for idx, (f, d, a, p, br) in enumerate(chord):
        cl, cr = make_crystal_chime(f, d, amp=a, pan=p, attack_s=0.009, brightness=br)
        add(cl, cr, t_impact + 0.01 + idx*0.012)

    # ==========================================================================
    # 5. EDITION-SPECIFIC POST-IMPACT PHASE
    #    - Edition 2 (Pierce): 1.24s -> 2.15s Bird Materialization Unfurl (Beak -> Tail!)
    #    - Both: Beat 3 Moonlight Shimmer Cascade + Living Idle Chimes
    # ==========================================================================
    if is_pierce:
        # Silky luminous energy unfurl sweeping RIGHT -> LEFT from beak tip down to tail tip (1.10s -> 1.92s)
        n_unf = int(0.95 * SR)
        tu = np.arange(n_unf, dtype=np.float64) / SR
        pu = np.clip(tu / 0.82, 0.0, 1.0)
        u_l = sosfilt(butter(4, [1400, 5600], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(n_unf))
        u_r = sosfilt(butter(4, [1400, 5600], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(n_unf))
        pan_u = 0.65 - 1.35 * pu
        u_env = (np.sin(pu * np.pi) ** 1.2) * 0.13
        add(u_l * u_env * np.sqrt(0.5*(1-pan_u)), u_r * u_env * np.sqrt(0.5*(1+pan_u)), 1.10)

        forge_notes = [
            (1.14, 2959.96, 1.6, 0.055,  0.55),
            (1.27, 2637.02, 1.7, 0.058,  0.30),
            (1.41, 2217.46, 1.8, 0.060,  0.05),
            (1.55, 1760.00, 1.9, 0.064, -0.22),
            (1.70, 1479.98, 2.0, 0.062, -0.45),
            (1.86, 1174.66, 2.2, 0.056, -0.62),
        ]
        for t0, f, d, a, p in forge_notes:
            cl, cr = make_crystal_chime(f, d, amp=a, pan=p, attack_s=0.012, brightness=0.88)
            add(cl, cr, t0)
        n_sb2 = int(1.2 * SR)
        ts2 = np.arange(n_sb2, dtype=np.float64) / SR
        sb2 = np.sin(2*np.pi * 73.42 * ts2) * (np.sin(np.clip(ts2/0.02, 0, 1)*np.pi*0.5)**2) * np.exp(-ts2/0.45) * 0.18
        add(sb2, sb2, 1.88)

    # Beat 3 Moonlight Shimmer Cascade
    n_sh = int(1.40 * SR)
    tsh = np.arange(n_sh, dtype=np.float64) / SR
    sh_l = sosfilt(butter(4, [2400, 7600], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(n_sh))
    sh_r = sosfilt(butter(4, [2400, 7600], btype='bandpass', fs=SR, output='sos'), rng.standard_normal(n_sh))
    sh_env = np.exp(-((tsh - 0.52) / 0.30) ** 2) * 0.075
    add(sh_l * sh_env, sh_r * sh_env, t_beat3)

    shimmer_notes = [
        (0.04, 1760.00, 1.8, 0.058, -0.48),
        (0.16, 1975.53, 1.8, 0.056, -0.26),
        (0.29, 2217.46, 1.8, 0.056, -0.05),
        (0.43, 2637.02, 1.8, 0.058,  0.18),
        (0.58, 2959.96, 1.8, 0.054,  0.38),
        (0.74, 3520.00, 1.8, 0.048,  0.52),
    ]
    for idx, (dt, f, d, a, p) in enumerate(shimmer_notes):
        cl, cr = make_crystal_chime(f, d, amp=a, pan=p, attack_s=0.010, brightness=0.88)
        add(cl, cr, t_beat3 + dt)
        if idx in (0, 3, 5):
            ml, mr = make_metallic_glint(f, 1.1, amp=a * 0.42, pan=p)
            add(ml, mr, t_beat3 + dt + 0.004)

    # Living idle delicate cosmic chimes
    for t0, f, p in [(4.25, 2637.02, -0.38), (5.50, 2959.96, 0.36), (6.75, 2217.46, -0.22), (7.80, 3520.00, 0.28)]:
        cl, cr = make_crystal_chime(f, 1.8, amp=0.025, pan=p, attack_s=0.020, brightness=0.68)
        add(cl, cr, t0)

    # Apply vast cosmic stereo reverb
    L, R = apply_cosmic_reverb(L, R)

    fade_end = np.clip((DUR - t) / 0.85, 0.0, 1.0)
    L *= fade_end
    R *= fade_end
    peak = max(np.max(np.abs(L)), np.max(np.abs(R)), 1e-6)
    # Warm gentle mastering soft-clip so heavy bass & impact hit hard cleanly without distortion
    L = np.tanh((L / peak) * 1.18) * 0.90
    R = np.tanh((R / peak) * 1.18) * 0.90
    stereo = np.stack([L, R], axis=1)
    wavfile.write(out_path, SR, np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16))
    print("Synthesized:", out_path)

build_sfx(OUT_GAMING_1, is_pierce=False, seed=202691)
build_sfx(OUT_GAMING_2, is_pierce=True,  seed=202692)
