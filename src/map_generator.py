import opymapper
from rich.console import Console

from . import data_obj


class MapGenerator:
    def __init__(self, args: data_obj.Args) -> None:
        self.map = opymapper.new_mapset()
        self.diff = opymapper.new_diff()
        self.args = args
        self.console = Console()

        self.map.ar = self.args.ar
        self.map.hp = self.args.hp
        self.map.od = self.args.od
        self.map.cs = self.args.cs
        self.map.stack_leniency = 0

        self.diff.color_combo_1 = self.args.colors_pallet[0]
        self.diff.color_combo_2 = self.args.colors_pallet[1]
        self.frame_pos = 0

    def process_frame(self, frame):
        self.frame_pos += 1
        t = int(self.args.offset * self.frame_pos)
        print(type(frame))  # frame je np.ndarray, klidně smaž

        for y, row in enumerate(frame):
            for x, palette_idx in enumerate(row):
                if palette_idx == 0:
                    continue
                if x == 0 and y == 0:
                    new_combo = True
                else:
                    new_combo = False
                self.diff.add_circle(
                    x=int(x * self.args.circle_d),
                    y=int(y * self.args.circle_d),
                    time=t,
                    new_combo=new_combo,
                )

        if False:
            for y in frame:
                line = []
                for x in y:
                    r, g, b = self.args.colors_pallet[x]
                    line.append(f"[rgb({r},{g},{b})]##[/]")
                f.append("".join(line))

            self.console.print("\n".join(f), overflow="crop", no_wrap=True)

    def save(self):
        self.map.append_diff(self.diff)
        self.map.save_all("test")
