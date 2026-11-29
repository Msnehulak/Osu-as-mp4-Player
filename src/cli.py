import argparse
import sys
from pathlib import Path

from . import data_obj

DEFAULT_VALUERS = {}


def main(args: data_obj.Args):
    parser = argparse.ArgumentParser(description="Osu as mp4 player")
    parser.add_argument(
        "-ar", "--ApproachRate", help="AR setup", dest="ar", type=float, default=args.ar
    )
    parser.add_argument(
        "-cs", "--CircleSize", help="CS setup", dest="cs", type=float, default=args.cs
    )
    parser.add_argument(
        "-hp", "--HPDrainRate", help="HP setup", dest="hp", type=float, default=args.hp
    )
    parser.add_argument(
        "-od",
        "--OverallDifficulty",
        help="OD setup",
        dest="od",
        type=float,
        default=args.od,
    )
    parser.add_argument("-f", "--file", help="Input file", type=Path, default=args.file)

    parser.parse_args(namespace=args)

    if args.file is None:
        import tkinter as tk

        from native_file_dialog import tkinter as dialogs

        root = tk.Tk()
        root.withdraw()

        paths = dialogs.open_file(
            master=root, filters=[("Videa", "*.mp4 *.mkv *.avi *.mov *.webm")]
        )

        if paths:
            if len(paths) > 1:
                sys.exit("ERROR: Pleas select 1 vido file!!")
            args.file = Path(paths[0])
        else:
            sys.exit("ERROR: Pleas select vido file!!")

    args.file = args.file.expanduser().resolve()

    if not args.file.is_file():
        sys.exit(f"ERROR: File '{args.file}' does not exist!!")

    return args
