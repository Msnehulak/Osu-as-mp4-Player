import opymapper
from rich.console import Console

from . import data_obj


class MapGenerator:
    def __init__(self, args: data_obj.Args) -> None:
        self.args = args
        self.console = Console()

    def process_frame(self, frame):
        f = []
        for y in frame:
            line = []
            for x in y:
                r, g, b = self.args.colors_pallet[x]
                line.append(f"[rgb({r},{g},{b})]##[/]")
            f.append("".join(line))

        # Vypíše celý snímek najednou a zabrání zalamování řádků (overflow="crop")
        self.console.print("\n".join(f), overflow="crop", no_wrap=True)
