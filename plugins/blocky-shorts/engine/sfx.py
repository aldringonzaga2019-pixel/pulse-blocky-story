"""Sound effects made with code (Python standard library only): nothing is downloaded.
make_all(folder) writes whoosh, pop, thud, boing, ding, sting, tick, crash, swish and gasp as 44.1 kHz WAV files."""
import math
import os
import random
import struct
import wave

RATE = 44100


def _write(path, samples):
    peak = max(1e-6, max(abs(s) for s in samples))
    k = 0.89 / peak
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1.0, min(1.0, s * k)) * 32767)) for s in samples))


def _env(i, n, attack=0.01, release=None):
    t = i / RATE
    a = min(1.0, t / attack) if attack > 0 else 1.0
    r = 1.0 - i / n if release is None else math.exp(-t / release)
    return a * r


def _noise(n, seed):
    rnd = random.Random(seed)
    return [rnd.uniform(-1, 1) for _ in range(n)]


def _lowpass(x, cutoff_fn):
    y, prev = [], 0.0
    for i, v in enumerate(x):
        a = min(1.0, 2 * math.pi * cutoff_fn(i) / RATE)
        prev += a * (v - prev)
        y.append(prev)
    return y


def whoosh(sec=0.45, seed=1):
    n = int(sec * RATE)
    lp = _lowpass(_noise(n, seed), lambda i: 300 + 5000 * math.sin(math.pi * i / n) ** 2)
    return [v * math.sin(math.pi * i / n) ** 1.5 for i, v in enumerate(lp)]


def swish(sec=0.22, seed=2):
    n = int(sec * RATE)
    lp = _lowpass(_noise(n, seed), lambda i: 1500 + 7000 * (i / n))
    return [v * math.sin(math.pi * i / n) for i, v in enumerate(lp)]


def pop(sec=0.12):
    n, ph, out = int(sec * RATE), 0.0, []
    for i in range(n):
        f = 900 * math.exp(-i / RATE * 30) + 220
        ph += 2 * math.pi * f / RATE
        out.append(math.sin(ph) * _env(i, n, 0.002, 0.03))
    return out


def thud(sec=0.35, seed=3):
    n, ph, nz, out = int(sec * RATE), 0.0, _noise(int(sec * RATE), seed), []
    for i in range(n):
        f = 110 * math.exp(-i / RATE * 8) + 45
        ph += 2 * math.pi * f / RATE
        out.append(math.sin(ph) * _env(i, n, 0.002, 0.09) + nz[i] * 0.25 * _env(i, n, 0.001, 0.015))
    return out


def boing(sec=0.6):
    n, ph, out = int(sec * RATE), 0.0, []
    for i in range(n):
        t = i / RATE
        f = 180 + 140 * math.exp(-t * 4) * math.sin(2 * math.pi * 14 * t)
        ph += 2 * math.pi * f / RATE
        out.append(math.sin(ph) * _env(i, n, 0.003, 0.22))
    return out


def ding(sec=1.0):
    n, out = int(sec * RATE), []
    for i in range(n):
        t = i / RATE
        v = sum(a * math.sin(2 * math.pi * f * t) * math.exp(-t * d) for f, a, d in ((1320, 1.0, 3.0), (2640, 0.4, 5.0), (3960, 0.2, 8.0)))
        out.append(v * min(1.0, t / 0.002))
    return out


def sting(sec=1.1):
    n, out = int(sec * RATE), []
    for i in range(n):
        t = i / RATE
        v = sum(math.sin(2 * math.pi * f * (1 + 0.04 * t) * t) for f in (220, 277.2, 329.6, 440))
        out.append(v * min(1.0, t / 0.03) * math.exp(-t * 2.2))
    return out


def tick(sec=0.05, seed=4):
    n, nz = int(sec * RATE), _noise(int(sec * RATE), seed)
    return [nz[i] * _env(i, n, 0.0005, 0.006) + math.sin(2 * math.pi * 2200 * i / RATE) * _env(i, n, 0.0005, 0.01) for i in range(n)]


def crash(sec=0.9, seed=5):
    n = int(sec * RATE)
    lp = _lowpass(_noise(n, seed), lambda i: 4000 * math.exp(-i / n * 2) + 400)
    return [v * _env(i, n, 0.002, 0.25) for i, v in enumerate(lp)]


def gasp(sec=0.4, seed=6):
    n = int(sec * RATE)
    lp = _lowpass(_noise(n, seed), lambda i: 900 + 1600 * (i / n))
    return [v * math.sin(math.pi * min(1.0, i / n * 1.3)) * 0.8 for i, v in enumerate(lp)]


SOUNDS = {"whoosh": whoosh, "swish": swish, "pop": pop, "thud": thud, "boing": boing, "ding": ding,
          "sting": sting, "tick": tick, "crash": crash, "gasp": gasp}


def make_all(folder):
    """Writes every sound once into folder (skips the ones that are there). Returns {name: path}."""
    os.makedirs(folder, exist_ok=True)
    out = {}
    for name, fn in SOUNDS.items():
        p = os.path.join(folder, name + ".wav")
        if not os.path.exists(p):
            _write(p, fn())
        out[name] = p
    return out


if __name__ == "__main__":
    import sys
    print(make_all(sys.argv[1] if len(sys.argv) > 1 else "sfx"))
