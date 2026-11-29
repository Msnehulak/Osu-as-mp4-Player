import subprocess
import time

import numpy as np

from . import data_obj, map_generator

THRESHOLD = 128


def ms_to_fps(ms):
    if ms <= 0:
        return 0
    return 1000 / ms


def main(args: data_obj.Args):
    mg = map_generator.MapGenerator(args)

    width = args.width
    height = args.height
    fps = ms_to_fps(args.offset)

    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        str(args.file),
        "-vf",
        f"scale={width}:{height},fps={fps}",
        "-pix_fmt",
        "rgb24",
        "-f",
        "rawvideo",
        "-",
    ]

    frame_bytes = width * height * 3

    PALETTE = np.array(
        args.colors_pallet,
        dtype=np.int16,
    )

    f = 0

    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        while True:
            raw = proc.stdout.read(frame_bytes)
            if len(raw) < frame_bytes:
                break

            # Tvar (height, width, 3)
            frame = (
                np.frombuffer(raw, np.uint8).reshape(height, width, 3).astype(np.int16)
            )

            # Spočítá rozdíl vůči každé barvě z palety a vrátí 2D pole indexů (0, 1, 2...)
            distances = np.sum(
                (frame[:, :, None, :] - PALETTE[None, None, :, :]) ** 2, axis=-1
            )
            indexed_frame = np.argmin(distances, axis=-1).astype(np.uint8)

            # indexed_frame je 2D pole (height, width) s hodnotami 0, 1, 2
            mg.process_frame(indexed_frame)

            if f > 100:
                break
            f += 1
    mg.save()
