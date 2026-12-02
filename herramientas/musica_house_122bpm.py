"""Segunda pista original para los reels de Nexus (generada por código, sin derechos de terceros).
Estilo: pop/house alegre y con más energía, 122 BPM, en Do mayor (C - G - Am - F)."""
import os
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 44100
BPM = 122
BEAT = 60 / BPM
DUR = float(os.environ.get('DUR', '42.5'))
INTRO = float(os.environ.get('INTRO', '3.6'))
OUT = os.environ.get('OUT', '/home/claude/video/musica2.wav')
OUTRO_START = DUR - 4.4
N = int(SR * DUR)
rng = np.random.default_rng(11)

def t_arr(sec): return np.arange(int(sec * SR)) / SR
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def note(n): return 440 * 2 ** ((n - 69) / 12)
def place(buf, sig, start):
    i = int(start * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(sig)); buf[i:j] += sig[:j - i]
def saw(f, t, det=0.005):
    return sum(2 * ((t * f * (1 + d)) % 1) - 1 for d in (-det, 0, det)) / 3
def sq(f, t): return np.sign(np.sin(2 * np.pi * f * t))

chords = [[60, 64, 67], [59, 62, 67], [57, 60, 64], [57, 60, 65]]   # C, G/B, Am, F
roots = [36, 43, 45, 41]
bar = 4 * BEAT
drums = np.zeros(N); bass = np.zeros(N); keys = np.zeros(N); lead = np.zeros(N)
duck = np.ones(N)

kt = t_arr(0.3); kick = np.sin(2*np.pi*(50+140*np.exp(-kt*38))*kt) * np.exp(-kt*10)
ct = t_arr(0.2); clap = hp(rng.standard_normal(len(ct)), 1500) * (np.exp(-ct*28) + 0.5*np.exp(-np.maximum(ct-0.012,0)*28)*(ct>0.012)) * 0.45
ht = t_arr(0.08); ohat = hp(rng.standard_normal(len(ht)), 6500) * np.exp(-ht*35) * 0.2
st = t_arr(0.04); chat = hp(rng.standard_normal(len(st)), 8000) * np.exp(-st*90) * 0.12

beats = int(DUR / BEAT) + 1
for b in range(beats):
    tb = b * BEAT
    if tb < INTRO - 0.01 or tb > OUTRO_START + 2.0: continue
    place(drums, kick, tb)                       # bombo en negras (four on the floor)
    i = int(tb*SR); dl = int(0.18*SR)
    if i < N:
        seg = np.linspace(0.35, 1, min(dl, N-i)); duck[i:i+len(seg)] = np.minimum(duck[i:i+len(seg)], seg)
    if b % 2 == 1: place(drums, clap, tb)
    place(drums, ohat, tb + BEAT/2)             # hi-hat abierto a contratiempo
    for k in (0.25, 0.75): place(drums, chat, tb + k*BEAT)

# Subida en la intro: ruido filtrado que crece
rt = t_arr(INTRO)
riser = hp(rng.standard_normal(len(rt)), 2000) * np.linspace(0, 1, len(rt))**2 * 0.18
place(drums, riser, 0)

bars = int(DUR / bar) + 1
melody = [76, 74, 72, 74, 79, 76, 74, 72]
for i in range(bars):
    start = i * bar; ci = i % 4
    # Teclado en acordes con ritmo sincopado
    for off in (0, 0.75, 1.5, 2.5, 3.0):
        t = t_arr(BEAT*0.45)
        s = sum(saw(note(n), t) + 0.5*sq(note(n+12), t)*0.3 for n in chords[ci])
        s = lp(s, 2600) * np.exp(-t*7) * 0.075
        place(keys, s, start + off*BEAT)
    if INTRO - 0.01 <= start < OUTRO_START + 2:
        for k in range(8):                           # bajo a contratiempo
            if k % 2 == 0: continue
            t = t_arr(BEAT*0.45); f = note(roots[ci])
            s = (np.sin(2*np.pi*f*t) + 0.5*lp(saw(f, t), 500)) * np.exp(-t*5) * 0.5
            place(bass, s, start + k*BEAT/2)
    if INTRO + 2*bar - 0.01 <= start < OUTRO_START:  # melodía tipo pluck brillante
        for k in range(8):
            n = melody[(k + i*3) % 8] - (0 if ci in (0, 1) else 2)
            t = t_arr(0.25)
            s = (np.sin(2*np.pi*note(n)*t) + 0.25*np.sin(2*np.pi*note(n)*3*t)) * np.exp(-t*14) * 0.12
            place(lead, s, start + k*BEAT/2)

keys *= (0.5 + 0.5*duck); bass *= (0.55 + 0.45*duck)
mix = drums + bass + keys + lead
d = int(BEAT*0.5*SR); echo = np.zeros_like(mix); echo[d:] = lead[:-d]*0.3 + keys[:-d]*0.12
mix += lp(echo, 3500)
fi = int(0.3*SR); fo = int(2.2*SR)
mix[:fi] *= np.linspace(0, 1, fi); mix[-fo:] *= np.linspace(1, 0, fo)
mix = np.tanh(mix*1.4); mix /= np.max(np.abs(mix)) + 1e-9; mix *= 0.89
stereo = np.stack([mix, np.roll(mix, 180)*0.98], axis=1)
wavfile.write(OUT, SR, (stereo*32767).astype(np.int16))
print('ok', DUR)
