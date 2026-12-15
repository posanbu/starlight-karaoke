from scoremap import *
import sys
from scipy import signal
from scipy.ndimage import maximum_filter1d


def estimate(i, a, b, step=0.02):
    sr = 20000
    y = audio(i, a - 0.1, b - a + 0.25, sr, 2)
    t = np.arange(a, b, step)
    freqs = np.arange(48, 79, 0.05)
    hz = 440 * 2 ** ((freqs - 69) / 12)
    n = 8192
    L = 1600
    mids = np.lib.stride_tricks.sliding_window_view(y, L, axis=0)[
        np.round((t - a + 0.1) * sr - L // 2).astype(int)
    ]
    F = abs(0)
    z = np.fft.rfft(mids * np.hanning(L), n, axis=2)
    a = abs(z.mean(1))
    side = abs(z[:, 0] - z[:, 1]) / 2
    amp = np.maximum(a - side * 1.1, a * 0.1)
    ids = np.rint(hz[:, None] * np.arange(1, 16) * n / sr).astype(int).clip(1, n // 2)
    # Detect the regular bright partials in the mono saxophone. Suppress low-octave aliases.
    fund = amp[:, ids]
    v = np.minimum(1, fund / 4) ** 0.8 * fund**0.5
    weighted = (v[:, :, 3:].sum(2) + v[:, :, :3].sum(2) * 0.27) * (
        0.35 + 0.65 * np.minimum(v[:, :, 2::2].sum(2) / 5, 1)
    )
    best = np.argmax(weighted, axis=1)
    return t, freqs[best], weighted.max(1), fund[np.arange(len(t)), best]


t, p, s, f = estimate(3, 364, 381.4)
for j in range(0, len(t), 5):
    print(
        "%.2f" % t[j],
        " ".join(
            (pitch(round(a)) if b > 7 else " . ").ljust(3)
            for a, b in zip(p[j : j + 5], s[j : j + 5])
        ),
        round(max(s[j : j + 5])),
        "".join(str(min(9, round(u))) for u in f[j][:12]),
    )
