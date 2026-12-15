from scoremap import *
from scipy.signal import find_peaks


def keys(i, a, b, p0, p1):
    sr = 16000
    y = audio(i, a - 0.25, b - a + 0.45, sr, 2)
    t = np.arange(a - 0.12, b + 0.1, 0.005)
    n = 8192
    L = 1400
    mids = np.lib.stride_tricks.sliding_window_view(y, L, axis=0)[
        np.round((t - a + 0.25) * sr - L // 2).astype(int)
    ]
    z = np.fft.rfft(mids * np.hanning(L), n, axis=2)
    fr = np.arange(p0, p1)
    fq = 440 * 2 ** ((fr - 69) / 12)
    ids = np.rint(fq * n / sr).astype(int)
    amp = abs(z[:, :, ids]).max(1)
    onset = np.maximum(0, amp[9:] - amp[:-9])
    events = []
    for ix, p in enumerate(fr):
        for j in find_peaks(onset[:, ix], distance=22, prominence=2.1)[0]:
            tt = t[j + 5]
            peak = amp[j + 9 : j + 20, ix].max()
            prom = onset[j, ix]
            if tt < a or tt > b or peak < 6 or prom < max(peak * 0.38, 3):
                continue
            if np.max(amp[j + 7 : j + 14, ix]) < 0.6 * np.max(
                amp[j + 7 : j + 14, max(0, ix - 1) : ix + 2]
            ):
                continue
            events.append((round(tt, 3), pitch(p), round(float(peak))))
    return sorted(events)


if __name__ == "__main__":
    import sys

    for t, n, p in keys(2, *map(float, sys.argv[1:3]), 67, 86):
        print(t, n, p)
