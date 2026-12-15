from scoremap import *
import sys

sr = 24000
i = int(sys.argv[1])
a, b, step = map(float, sys.argv[2:5])
n = 16384
x = audio(i, a - 0.1, b - a + 0.3, sr, 2)
f = np.arange(54, 83, 0.1)
hz = 440 * 2 ** ((f - 69) / 12)
harm = np.arange(1, 14)
idx = np.rint(hz[:, None] * harm * n / sr).astype(int).clip(0, n // 2)


def mids(t):
    pos = round((t - a + 0.1) * sr)
    w = 1080
    z = np.fft.rfft(x[pos - w : pos + w] * np.hanning(w * 2)[:, None], n, axis=0)
    mono = np.abs(z.mean(axis=1))
    side = abs(z[:, 0] - z[:, 1]) / 2
    amp = np.maximum(mono - 0.88 * side, mono * 0.09)
    return amp


lines = []
for t in np.arange(a, b, step):
    amp = mids(t)
    v = amp[idx] ** 0.72
    val = (
        v[:, 2:].sum(1) * 0.83
        + np.minimum(v[:, 1], 8) * 0.4
        + np.minimum(v[:, 0], 8) * 0.2
    )
    j = np.argmax(val)
    p = f[j]
    lines.append((t, p, val[j], list(map(round, amp[idx[j, :8]]))))
for j, (t, p, s, v) in enumerate(lines):
    print(f"{t:.2f} {pitch(round(p)):3} {p:4.1f} {s:3.0f}", *v)
