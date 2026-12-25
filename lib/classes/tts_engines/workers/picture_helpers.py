# Shared by image_worker.py and motion_worker.py, which import it from beside them like worker_helpers.py. numpy and Pillow are
# the ones of e2v's python_env
from typing import Any

# all in shares of the picture. border_max: deeper than that, the plain part is a wall or the sky, not a border
border_max = 0.14
border_min = 0.004
# the borders looked for. tolerance: how far from its color a pixel may be, 0 to 255, plain: how much of the edge has it,
# light: the darkest it may be, straight: how many of its lines are as deep as the others
borders = [
    # paper left around a painting, torn or brushed over
    {"tolerance": 30, "plain": 0.8, "light": 185, "straight": 0},
    # flat bars of any color. The night is as dark, but never as straight
    {"tolerance": 8, "plain": 0.97, "light": 0, "straight": 0.85}
]

def trim_border(image:Any)->Any:
    # An image model that paints likes to leave white paper around its painting. The slow zoom shows it, and a video model
    # invents what is behind it. The painting alone, in the size and the shape of the picture; the same picture without a border
    box = find_border(image)
    if box is None:
        return image
    from PIL import Image
    left, top, right, bottom = box
    ratio = image.width / image.height
    width, height = min(right - left, (bottom - top) * ratio), min(bottom - top, (right - left) / ratio)
    # what is lost to keep the shape: as much on the left as on the right, less at the top, where the heads are
    left += (right - left - width) * 0.5
    top += (bottom - top - height) * 0.3
    return image.resize(image.size, Image.Resampling.LANCZOS, box=(left, top, left + width, top + height))

def find_border(image:Any)->Any:
    # (left, top, right, bottom) of the painting in its border, None when the picture has none: one is the same color on two
    # opposite sides at least, and it ends near the edge all along
    import numpy as np
    from PIL import Image
    # small: the grain of the paper is gone, and the work is the same for every picture
    small = image.convert('RGB').resize((384, max(16, round(384 * image.height / image.width))), Image.Resampling.BOX)
    pixels = np.asarray(small).astype('int16')
    # each side seen as the left one: a line per row, from the edge to the middle
    sides = {"left": pixels, "right": pixels[:, ::-1], "top": pixels.transpose(1, 0, 2), "bottom": pixels[::-1].transpose(1, 0, 2)}
    colors = {side: np.median(lines[:, :2].reshape(-1, 3), axis=0) for side, lines in sides.items()}
    for border in borders:
        for first, second in (('left', 'right'), ('top', 'bottom')):
            color = (colors[first] + colors[second]) / 2
            if color.min() < border['light'] or np.abs(colors[first] - colors[second]).max() > border['tolerance']:
                continue
            # the painting may cover a part of the border on the two other sides
            depths = {side: _depth(lines, color, border, border['plain'] if side in (first, second) else border['plain'] * 0.6) for side, lines in sides.items()}
            if depths[first] and depths[second]:
                return (
                    depths['left'] * image.width, depths['top'] * image.height,
                    (1 - depths['right']) * image.width, (1 - depths['bottom']) * image.height
                )
    return None

def _depth(lines:Any, color:Any, border:dict, plain:float)->float:
    # how deep the border goes in from this side, a share of the picture. 0: none there
    import numpy as np
    # not the lines of the corners: they are inside the border of the next side
    corner = round(len(lines) * border_max)
    is_border = np.abs(lines[corner:len(lines) - corner] - color).max(axis=2) <= border['tolerance']
    if is_border[:, :2].all(axis=1).mean() < plain:
        return 0.0
    length = is_border.shape[1]
    # the border of each line, from the edge to the first pixel of the painting
    runs = np.where(is_border.all(axis=1), length, np.argmin(is_border, axis=1)) / length
    usual = np.median(runs)
    if usual < border_min or (runs > border_max).mean() > 0.12 or (np.abs(runs - usual) <= 0.01).mean() < border['straight']:
        return 0.0
    # up to the deepest hollow of a torn edge, without the few lines where the painting itself has this color
    return float(min(np.quantile(runs[runs <= border_max], 0.97) + 2 / length, border_max))
