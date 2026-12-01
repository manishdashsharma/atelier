import sys

import numpy as np
from PIL import Image


def cells(path: str, grid: int = 4) -> np.ndarray:
    img = Image.open(path).convert("RGB").resize((256, 144)).convert("HSV")
    hsv = np.asarray(img).astype(float) / 255.0
    h, w = hsv.shape[:2]
    out = []
    for y in range(grid):
        for x in range(grid):
            c = hsv[y * h // grid:(y + 1) * h // grid, x * w // grid:(x + 1) * w // grid]
            out.append((c[..., 1].mean(), c[..., 2].mean()))
    return np.array(out)


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit("usage: color_check.py reference.png render.png")
    delta = cells(sys.argv[2]) - cells(sys.argv[1])
    for name, col in (("saturation", 0), ("brightness", 1)):
        worst = delta[np.abs(delta[:, col]).argmax(), col]
        print(f"{name}: mean delta {delta[:, col].mean():+.3f}, worst cell {worst:+.3f}")


if __name__ == "__main__":
    main()
