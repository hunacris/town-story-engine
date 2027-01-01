"""Narration where every character has their own built-in (Kokoro) voice, with exact word timings.

    python audio_tools/cast_voice.py <clip_dir> <lines.json> [target_seconds]

lines.json: {"narrator": "am_puck", "lines": [["words as in script.txt", voice or null, {"say": "...", "speed": 1.0, "gap": 0.3, "gain": 1.0}]]}
The joined lines must equal script.txt. Writes audio/vo.wav, audio/vo_raw.wav and timings.json.
"""
import json, os, sys, wave
import numpy as np
from scipy.signal import resample_poly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import narrate as N
SR = N.SR


def main():
    clip, cfg = sys.argv[1], json.load(open(sys.argv[2], encoding="utf8"))
    target = float(sys.argv[3]) if len(sys.argv) > 3 else 0
    from kokoro_onnx import Kokoro
    c = os.path.join(os.path.expanduser("~"), ".cache", "kokoro")
    tts, align = Kokoro(os.path.join(c, "kokoro-v1.0.onnx"), os.path.join(c, "voices-v1.0.bin")), N.aligner()
    want = open(os.path.join(clip, "script.txt"), encoding="utf8").read().split()
    got = " ".join(l[0] for l in cfg["lines"]).split()
    assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))

    def run(k):
        out, words, times, pos = [np.zeros(int(.02 * SR), np.float32)], [], [], .02
        for text, voice, o in [(l + [None, {}])[:3] if len(l) < 3 else l for l in cfg["lines"]]:
            a, sr = tts.create(o.get("say", text), voice=voice or cfg["narrator"], speed=float(o.get("speed", 1) * k), lang="en-us")
            a = N.tidy(np.asarray(a, np.float32), SR, .2)
            rms = np.sqrt(np.mean(a[np.abs(a) > .02] ** 2)); a = np.clip(a * (.13 * o.get("gain", 1) / rms), -.98, .98)
            f = int(.004 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
            toks = text.split(); d = len(a) / SR
            T = N.fill(align(a, toks), toks, d)
            for i in range(len(T)):                    # a squashed word: share out the time with its neighbours
                nx = T[i + 1][0] if i + 1 < len(T) else d
                if nx - T[i][0] < .07 and len(T) > 1:
                    a0, b0 = max(0, i - 1), min(len(T), i + 2); s0, e0 = T[a0][0], (T[b0][0] if b0 < len(T) else d)
                    ws = [N.weight(x) for x in toks[a0:b0]]; u = s0
                    for j, w_ in zip(range(a0, b0), ws): T[j] = [u, u + (e0 - s0) * w_ / sum(ws)]; u = T[j][1]
            words += toks; times += [[pos + s, pos + e] for s, e in T]
            g = o.get("gap", .24) / k; out += [a, np.zeros(int(g * SR), np.float32)]; pos += d + int(g * SR) / SR
        return np.concatenate(out), words, times
    k = 1.0; A, words, times = run(k)
    if target and len(A) / SR > target:
        k = min(1.25, len(A) / SR / target); A, words, times = run(k)
    for i in range(1, len(times)):
        times[i][0] = max(times[i][0], times[i - 1][0] + .034); times[i][1] = max(times[i][1], times[i][0] + .02)
    x = resample_poly(A / np.abs(A).max() * .89, 2, 1)
    for n in ("vo.wav", "vo_raw.wav"):
        w = wave.open(os.path.join(clip, "audio", n), "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    json.dump(dict(words=words, times=[[round(a, 3), round(b, 3)] for a, b in times], duration=round(len(A) / SR, 3)), open(os.path.join(clip, "timings.json"), "w"))
    print("%d words, %.1f s, pace x%.2f" % (len(words), len(A) / SR, k))


main()
