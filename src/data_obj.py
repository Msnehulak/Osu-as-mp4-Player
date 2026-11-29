from dataclasses import dataclass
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

    @property
    def circle_r(self):
        return 54.4 - (4.48 * self.cs)

    @property
    def circle_d(self):
        return self.circle_r * 2

    @property
    def width(self):
        return int(OSU_RESOLUTION["w"] // self.circle_d)

    @property
    def height(self):
        return int(OSU_RESOLUTION["h"] // self.circle_d)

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
