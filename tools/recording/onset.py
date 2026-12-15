from scoremap import *
from scipy.signal import find_peaks
from scipy.ndimage import maximum_filter1d


def attacks(i, a, b, mode="mono", lo=54, hi=91):
    sr = 20000
    y = audio(i, a - 0.5, b - a + 1, sr, 2)
    t = np.arange(a - 0.3, b, 0.01)
    n = 8192
    L = 1600
    mids = np.lib.stride_tricks.sliding_window_view(y, L, axis=0)[
        np.round((t - a + 0.5) * sr - L // 2).astype(int)
    ]
    z = np.fft.rfft(mids * np.hanning(L), n, axis=2)
    m = abs(z.mean(1))
    s = abs(z[:, 0] - z[:, 1]) / 2
    h = {
        "mono": m,
        "side": s,
        "mid": np.maximum(m - 0.99 * s, 0.1 * m),
        "L": abs(z[:, 0]),
        "R": abs(z[:, 1]),
    }[mode]
    fr = np.arange(lo, hi)
    fq = 440 * 2 ** ((fr - 69) / 12)
    ids = np.rint(fq * n / sr).astype(int)
    peaks = h == maximum_filter1d(h, 7, axis=1)
    amp = np.max((h * (peaks + 0.06))[:, ids[:, None] + np.arange(-3, 4)], 2)
    onset = np.maximum(0, amp[5:] - amp[:-5])
    f = onset.max(1)
    ix = find_peaks(f, distance=7, prominence=4)[0]
    events = []
    for j in ix:
        if t[j + 3] < a:
            continue
        which = np.argsort(-onset[j])[:4]
        events.append(
            (
                round(t[j + 3], 3),
                [
                    (pitch(fr[q]), int(round(onset[j, q])), int(round(amp[j + 5, q])))
                    for q in which
                    if onset[j, q] > 2
                ],
            )
        )
    return events


if __name__ == "__main__":
    import sys

    for t, what in attacks(
        int(sys.argv[1]),
        float(sys.argv[2]),
        float(sys.argv[3]),
        sys.argv[4],
        int(sys.argv[5]),
    ):
        print(f"{t:.2f}", " ".join(f"{p}:{v}" for p, v, d in what))
