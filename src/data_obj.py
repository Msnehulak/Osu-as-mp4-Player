from dataclasses import dataclass, field
from pathlib import Path

OSU_RESOLUTION = {"w": 512, "h": 384}


@dataclass
class Args:
    ar: float = 5.0
    cs: float = 5.0
    hp: float = 5.0
    od: float = 5.0
    use_hd: bool = False

    file: Path | None = None

    colors_pallet: list = field(
        default_factory=lambda: [
            [100, 100, 100],
            [255, 255, 255],
            [0, 0, 0],
        ]
    )

    @property
    def circle_r(self):
        return 54.4 - (4.48 * self.cs)

    @property
    def circle_d(self):
        diameter = self.circle_r * 2
        if diameter <= 0:
            raise ValueError(
                f"CS={self.cs} produces a non-positive circle diameter ({diameter:.2f}). "
                f"CS must be < {54.4 / 4.48:.2f}."
            )
        return diameter

    def _grid_size(self) -> tuple[int, int]:
        diameter = self.circle_d
        width = int(OSU_RESOLUTION["w"] // diameter)
        height = int(OSU_RESOLUTION["h"] // diameter)

        if width < 1 or height < 1:
            min_cs = (108.8 - OSU_RESOLUTION["h"]) / 8.96
            raise ValueError(
                f"CS={self.cs} gives circles too large for the "
                f"{OSU_RESOLUTION['w']}x{OSU_RESOLUTION['h']} playfield "
                f"(diameter={diameter:.2f}, grid={width}x{height}). "
                f"Minimum supported CS is {min_cs:.2f}."
            )

        return width, height

    @property
    def width(self):
        return self._grid_size()[0]

    @property
    def height(self):
        return self._grid_size()[1]

    @property
    def offset(self):
        if self.ar < 5:
            t = 1200 + 120 * (5 - self.ar)
        elif self.ar == 5:
            t = 1200
        else:
            t = 1200 - 150 * (self.ar - 5)

        if self.use_hd:
            return t * 0.7

        w50 = 200 - 10 * self.od
        return t + w50  # <-- Tady chyběl return
