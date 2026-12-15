from source import *
import numpy as np, subprocess


def audio(i, ss=0, dur=None, sr=22050, channels=1):
    args = (
        [
            "ffmpeg",
            "-v",
            "error",
            "-nostdin",
            "-ss",
            str(ss),
            "-i",
            str(P / "docs/audio" / f"0{i}.mp3"),
        ]
        + (["-t", str(dur)] if dur else [])
        + ["-ac", str(channels), "-ar", str(sr), "-f", "f32le", "-"]
    )
    return (
        np.frombuffer(subprocess.check_output(args), np.float32)
        .reshape(-1, channels)
        .squeeze()
    )
