"""Piste d'effets sonores short-bleu, SOBRE par défaut (retours du 2026-11-21 et du 2026-11-25).
Usage : copier en sfx_build.py dans le projet, régler T et la liste d'événements, puis python sfx_build.py -> assets/sfx.wav
Règle : ~1 son par moment clé (15 à 25 pour 60 s), jamais de trains de ticks / touches, gain 0.25, data-volume 0.35.
Modèle validé : video-projects/10-outils-seo (16 sons). Temps = voix d'origine, convertis par timewarp.json s'il existe."""
import numpy as np, wave

SR = 44100
T = 58.1
rng = np.random.default_rng(7)


def env(n, a=0.002, d=0.08):
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    na = max(1, int(a * SR))
    e[:na] *= np.linspace(0, 1, na)
    return e


def sweep(f0, f1, dur):
    n = int(dur * SR)
    f = np.linspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def bp_noise(dur, lo, hi):
    n = int(dur * SR)
    x = rng.standard_normal(n)
    X = np.fft.rfft(x)
    fr = np.fft.rfftfreq(n, 1 / SR)
    X[(fr < lo) | (fr > hi)] = 0
    return np.fft.irfft(X, n)


def norm(x, p=1.0):
    return x / (np.abs(x).max() + 1e-9) * p


S = {}
S['pop'] = norm(sweep(700, 330, .08) * env(int(.08 * SR), .002, .02), .6)
S['tick'] = norm(bp_noise(.03, 2500, 7000) * env(int(.03 * SR), .0005, .006), .7)
S['click'] = norm(sweep(1800, 1200, .04) * env(int(.04 * SR), .0005, .008) + .5 * bp_noise(.04, 3000, 8000) * env(int(.04 * SR), .0005, .004), .8)
n = int(.42 * SR); w = bp_noise(.42, 300, 4000) * np.sin(np.linspace(0, np.pi, n)) ** 2
S['whoosh'] = norm(w, .55)
d = .7; n = int(d * SR); t = np.arange(n) / SR
S['ding'] = norm((np.sin(2 * np.pi * 1318 * t) + .4 * np.sin(2 * np.pi * 2637 * t)) * env(n, .002, .22), .55)
S['key'] = norm(bp_noise(.035, 1500, 6000) * env(int(.035 * SR), .0005, .007) + .6 * sweep(220, 120, .035) * env(int(.035 * SR), .0005, .01), .6)
S['crack'] = norm(bp_noise(.3, 800, 9000) * env(int(.3 * SR), .0005, .05) + .8 * sweep(160, 60, .3) * env(int(.3 * SR), .001, .09), .9)
S['err'] = norm(np.sign(np.sin(2 * np.pi * 180 * np.arange(int(.18 * SR)) / SR)) * env(int(.18 * SR), .002, .06), .35)
d = .9; n = int(d * SR); t = np.arange(n) / SR
a = np.sin(2 * np.pi * 880 * t) * env(n, .002, .18)
b = np.zeros(n); k = int(.12 * SR); b[k:] = np.sin(2 * np.pi * 1318 * t[:n - k]) * env(n - k, .002, .3)
S['chime'] = norm(a + b, .55)

# ---- sons ElevenLabs de la bibliothèque (tools/short_bleu/sfx_lib, sfx_eleven.py) : superposés aux sons de synthèse ----
# sons dispo : whoosh click pop tick ding key typing err unplug plug crack slot drop stamp chime
from pathlib import Path as _P
_LIB = _P.home() / "skills-video" / "tools" / "short_bleu" / "sfx_lib"
for _f in _LIB.glob('*.wav'):
    with wave.open(str(_f)) as _w:
        _x = np.frombuffer(_w.readframes(_w.getnframes()), dtype='<i2').astype(np.float32) / 32768
    _i = np.flatnonzero(np.abs(_x) > .02)
    if len(_i): _x = _x[max(0, _i[0] - 40):]
    _f8 = int(.03 * SR); _x[-_f8:] *= np.linspace(1, 0, _f8)
    _x = norm(_x, .8)
    if _f.stem in S:                                  # son de synthèse existant : on superpose les deux (retour du 2026-11-16)
        _a = S[_f.stem]; _n = max(len(_a), len(_x)); _m = np.zeros(_n, np.float32)
        _m[:len(_a)] += _a * .8; _m[:len(_x)] += _x * .8; S[_f.stem] = norm(_m, .85)
    else:
        S[_f.stem] = _x
S['snip'] = norm(bp_noise(.06, 3000, 10000) * env(int(.06 * SR), .0005, .01), .7)

# ---------------- événements (temps de la voix d'origine, convertis par timewarp.json) ----------------
import json as _j
import os as _o
_TW = np.array(_j.load(open('timewarp.json'))) if _o.path.exists('timewarp.json') else None
E = []
def ev(t, s, g=1.0): E.append((float(np.interp(t, _TW[:, 0], _TW[:, 1])) if _TW is not None else t, s, g))
def train(t0, dur, s='key', step=.07, g=.6):
    k = 0
    while k * step < dur:
        ev(t0 + k * step, s, g * (0.85 + 0.3 * rng.random())); k += 1

# version sobre (retour du 2026-11-25 : « trop d'effets, trop fort ») : ~1 son par moment clé, pas de trains
ev(.4, 'typing', .3)                                       # prompt tapé
ev(6.18, 'err', .5)                                        # Claude ne voit pas
ev(8.2, 'whoosh', .5)                                      # chapitre 10 OUTILS
ev(13.28, 'ding', .45)                                     # gratuits
ev(15.29, 'whoosh', .5)                                    # MESURER
ev(19.45, 'whoosh', .5)                                    # CHERCHER
ev(26.72, 'ding', .4)                                      # ça monte
ev(37.43, 'whoosh', .5)                                    # RÉPARER
ev(41.5, 'err', .45)                                       # 404
ev(50.66, 'pop', .5)                                       # le prix apparaît
ev(56.72, 'click', .5)                                     # Publier
ev(57.33, 'whoosh', .5)                                    # TA FICHE
ev(63.5, 'pop', .5)                                        # 0 €
ev(64.15, 'whoosh', .4)                                    # CTA
ev(65.38, 'click', .5)                                     # S'abonner
ev(68.3, 'chime', .4)                                      # fin

out = np.zeros(int(T * SR) + SR)
for t, s, g in E:
    x = S[s] * g; i = int(t * SR); out[i:i + len(x)] += x
out = out[:int(T * SR)] * 0.25
out = np.clip(out, -1, 1)
with wave.open('assets/sfx.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype('<i2').tobytes())
print(len(E), 'événements -> assets/sfx.wav')
