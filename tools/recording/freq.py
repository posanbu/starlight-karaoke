from scoremap import *
from scipy.signal import find_peaks
import sys

i = int(sys.argv[1])
a, b, step = map(float, sys.argv[2:5])
sr = 22050
mode = sys.argv[5] if len(sys.argv) > 5 else "mono"
y = audio(i, a - 0.3, b - a + 0.6, sr, 2)
x = {
    "mono": y.mean(1),
    "mid": y.mean(1),
    "side": y[:, 0] - y[:, 1],
    "L": y[:, 0],
    "R": y[:, 1],
}[mode]
for t in np.arange(a, b, step):
    k = int(sr * (t - a + 0.3))
    r = int(sr * (0.048 if i == 2 else 0.068))
    nfft = 16384
    z = abs(np.fft.rfft(x[k - r : k + r] * np.hanning(2 * r), nfft))
    ids = find_peaks(z, distance=8)[0]
    ids = ids[(ids > 65) & (ids < 2000)]
    ids = ids[np.argsort(-z[ids])]

    def f(n):
        return 69 + 12 * np.log2(sr * n / nfft / 440)

    if mode == "mid":
        v = abs(
            np.fft.rfft(
                (y[k - r : k + r, 0] - y[k - r : k + r, 1]) * 0.5 * np.hanning(2 * r),
                nfft,
            )
        )
        z = np.maximum(0, z - 1.4 * v)
        ids = ids[np.argsort(-z[ids])]
    print(
        f"{t:.3f}",
        " ".join(pitch(round(f(n))) + ":" + str(round(z[n])) for n in ids[:6]),
    )
