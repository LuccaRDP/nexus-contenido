"""Pista original generada por código (sin derechos de terceros) para el reel de Nexus.
Estilo: pop electrónico/lo-fi tranquilo y moderno, 112 BPM, en La menor (Am - F - C - G)."""
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 44100
BPM = 112
BEAT = 60 / BPM
DUR = float(__import__('os').environ.get('DUR','48.4'))
N = int(SR * DUR)
rng = np.random.default_rng(7)

def t_arr(sec):
    return np.arange(int(sec * SR)) / SR

def lp(x, f, order=2):
    return sosfilt(butter(order, f, 'low', fs=SR, output='sos'), x)

def hp(x, f, order=2):
    return sosfilt(butter(order, f, 'high', fs=SR, output='sos'), x)

def env(n, a=0.005, d=0.2, s=0.0, r=0.05, sus_len=None):
    a_n, d_n, r_n = int(a * SR), int(d * SR), int(r * SR)
    sus_n = max(0, n - a_n - d_n - r_n) if sus_len is None else int(sus_len * SR)
    e = np.concatenate([np.linspace(0, 1, a_n, False), np.linspace(1, s, d_n, False),
                        np.full(sus_n, s), np.linspace(s, 0, r_n)])
    return np.pad(e, (0, max(0, n - len(e))))[:n]

def place(buf, sig, start):
    i = int(start * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[:j - i]

def saw(freq, t, detune=0.0):
    out = np.zeros_like(t)
    for d in (-detune, 0, detune):
        f = freq * (1 + d)
        out += 2 * ((t * f) % 1) - 1
    return out / 3

def note(n):  # MIDI -> Hz
    return 440 * 2 ** ((n - 69) / 12)

# Progresión: Am F C G (dos compases por acorde... uno por acorde, 4 tiempos)
chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
roots = [45, 41, 48, 43]
bar = 4 * BEAT

drums = np.zeros(N); bass = np.zeros(N); pad = np.zeros(N); pluck = np.zeros(N)
duck = np.ones(N)

INTRO = float(__import__('os').environ.get('INTRO','2.8'))
OUTRO_START = DUR - 4.4

# Kick
kt = t_arr(0.35)
kick = np.sin(2 * np.pi * (45 + 110 * np.exp(-kt * 30)) * kt) * np.exp(-kt * 9)
# Clap / snare
st = t_arr(0.25)
snare = hp(rng.standard_normal(len(st)), 1200) * np.exp(-st * 22) * 0.55
snare += np.sin(2 * np.pi * 190 * st) * np.exp(-st * 30) * 0.3
# Hi-hat
ht = t_arr(0.06)
hat = hp(rng.standard_normal(len(ht)), 7000) * np.exp(-ht * 70) * 0.22

beats = int(DUR / BEAT) + 1
for b in range(beats):
    tb = b * BEAT
    if tb < INTRO or tb > OUTRO_START + 1.5:
        continue
    if b % 4 in (0, 2) or (b % 8 == 7):
        place(drums, kick * 0.9, tb)
        i = int(tb * SR); dl = int(0.22 * SR)
        if i < N:
            seg = np.linspace(0.45, 1, min(dl, N - i))
            duck[i:i + len(seg)] = np.minimum(duck[i:i + len(seg)], seg)
    if b % 4 in (1, 3):
        place(drums, snare, tb)
    for k in (0, 0.5):
        vel = 1.0 if k == 0.5 else 0.6
        place(drums, hat * vel, tb + k * BEAT)

# Pad, bajo y pluck por compás
bars = int(DUR / bar) + 1
pat = [0, 2, 1, 2, 0, 2, 1, 2]  # arpegio en corcheas
for i in range(bars):
    start = i * bar
    ci = i % 4
    t = t_arr(bar + 0.3)
    p = np.zeros_like(t)
    for n in chords[ci]:
        p += saw(note(n), t, 0.004)
    p = lp(p, 1400) * env(len(t), a=0.25, d=0.1, s=0.9, r=0.3) * 0.16
    place(pad, p, start)
    if start >= INTRO - 0.01 and start < OUTRO_START + 2:
        for k in range(4):  # bajo en negras con corchea sincopada
            bt = t_arr(BEAT * 0.9)
            f = note(roots[ci] - 12 + (12 if k == 3 else 0))
            s = (np.sin(2 * np.pi * f * bt) + 0.4 * lp(saw(f, bt), 600)) * env(len(bt), 0.005, 0.25, 0.5, 0.08)
            place(bass, s * 0.42, start + k * BEAT)
    if start >= INTRO + bar * 1 - 0.01 and start < OUTRO_START:
        for k in range(8):
            n = chords[ci][pat[k]] + 12
            pt = t_arr(0.3)
            s = (np.sin(2 * np.pi * note(n) * pt) + 0.3 * np.sin(2 * np.pi * note(n) * 2 * pt)) * np.exp(-pt * 11)
            place(pluck, s * 0.14, start + k * BEAT / 2)

pad *= duck; bass *= (0.6 + 0.4 * duck)
mix = drums + bass + pad + pluck
# eco simple al pluck/pad
delay = int(BEAT * 0.75 * SR)
echo = np.zeros_like(mix); echo[delay:] = (pluck + pad * 0.3)[:-delay] * 0.25
mix += lp(echo, 3000)
# fade in/out
fi = int(0.4 * SR); fo = int(2.5 * SR)
mix[:fi] *= np.linspace(0, 1, fi); mix[-fo:] *= np.linspace(1, 0, fo)
mix = np.tanh(mix * 1.3)
mix /= np.max(np.abs(mix)) + 1e-9
mix *= 0.89
stereo = np.stack([mix, np.roll(mix, 220) * 0.98], axis=1)
wavfile.write(__import__('os').environ.get('OUT','/home/claude/video/musica_nexus.wav'), SR, (stereo * 32767).astype(np.int16))
print('ok', DUR)
