from scoremap import *
from scipy import fft, ndimage
import json, hashlib

SR = 12000
hop = 360
nfft = 4096
L = 1536
for i in range(1, 7):
    real = rows("器乐实音", i)
    vocal = rows("人声逐音", i)
    assert (
        hashlib.sha256(path(i).read_bytes()).hexdigest()
        == json.load((K / "原始对齐/谱面" / f"{i}.json").open())["sha"]
    )
    x = audio(i, sr=SR)
    frames = np.lib.stride_tricks.sliding_window_view(np.pad(x, L // 2), L)[::hop]
    pitches = np.arange(42, 97)
    freq = 440 * 2 ** ((pitches - 69) / 12)
    ff = fft.rfftfreq(nfft, 1 / SR)

    def raw(o):
        return (
            np.rint(
                freq[:, None] * o * 2 ** (np.arange(-0.34, 0.36, 0.17) / 12) * nfft / SR
            )
            .astype(int)
            .clip(0, len(ff) - 1)
        )

    lookup = np.stack([raw(n) for n in range(1, 5)])
    w = np.hanning(L).astype(np.float32)
    exp = np.zeros((len(frames), len(pitches)), dtype=np.float32)
    lead = np.zeros(len(frames), bool)
    vocals = np.zeros(len(frames), bool)
    for r in real + vocal:
        if not r["起ms"] or not r["MIDI"]:
            continue
        a, b = [int(float(r[k]) / 30) for k in ("起ms", "止ms")]
        p = int(r["MIDI"])
        if "角色" in r:
            vocals[max(a - 2, 0) : b + 3] = 1
        if p >= 58:
            lead[max(a - 2, 0) : b + 3] = 1
        for offset, e in [(0, 1), (12, 0.72), (19, 0.35), (24, 0.4), (-12, 0.2)]:
            k = p + offset - 42
            if 0 <= k < len(pitches):
                exp[max(a - 4, 0) : b + 6, k] = np.maximum(
                    exp[max(a - 4, 0) : b + 6, k], e
                )
    h = np.zeros((len(frames), 4, len(pitches)), dtype=np.float32)
    for a in range(0, len(frames), 300):
        M = np.abs(fft.rfft(frames[a : a + 300] * w, nfft, workers=2))
        peaks = ndimage.maximum_filter1d(M, 5, axis=1) == M
        A = M * np.where(peaks, 1, 0.18)
        h[a : a + 300] = A[:, lookup].max(3)
    f = h[:, 0]
    # Rank fundamentals supported by upper partials, discount octaves of stronger pitches.
    s = f**0.6 * (0.17 * f + 0.5 * h[:, 1] + 0.45 * h[:, 2] + 0.18 * h[:, 3]) ** 0.4
    s[:, 12:] *= 1 - 0.77 * np.minimum(1, f[:, :-12] / (f[:, 12:] + 0.001))
    s[:, 19:] *= 1 - 0.6 * np.minimum(1, f[:, :-19] / (f[:, 19:] + 0.001))
    t = np.arange(len(s)) * 0.03
    s[:, :10] *= 0.1
    score = ndimage.uniform_filter1d(s, 4, axis=0)
    peak = np.argmax(score, axis=1)
    salience = score / (score.max(axis=1, keepdims=True) + 0.65)
    residual = salience * (1 - exp)
    residual[vocals] *= 0.55
    np.savez(
        X / f"scan{i}.npz", t=t, score=score, peak=peak, exp=exp, residual=residual, h=h
    )
    summary = []
    for m, (a, b) in times(i).items():
        if not np.isfinite(a + b):
            continue
        sl = (t > a) & (t < b)
        fr = residual[sl]
        if not len(fr):
            continue
        u = fr.max(1)
        notes = fr.argmax(1) + 42
        notes = notes[u > 0.67]
        hints = " ".join(
            pitch(p) for j, p in enumerate(notes) if j == 0 or notes[j - 1] != p
        )
        summary.append(
            (
                m,
                round(a, 3),
                round(b, 3),
                round(float(np.mean(u)), 3),
                round(float(np.mean(lead[sl])), 3),
                round(float(np.mean(vocals[sl])), 3),
                hints[:75],
            )
        )
    with (X / f"scan{i}.csv").open("w") as fp:
        csv.writer(fp).writerows(summary)
    print(
        i,
        len(x) / SR,
        len(real),
        len(vocal),
        len(summary),
        [m[0] for m in sorted(summary, key=lambda a: -a[3])[:20]],
        flush=True,
    )
