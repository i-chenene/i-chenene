"""A smiling face goes through the CNN of the notebook, and the happy output lights up.

The blocks have the output sizes of the four convolutional blocks, 64 x 24 x 24 to 512 x 3 x 3.
Their cells come from max pooling the drawn face. No trained weights are used.
"""
from io import BytesIO

from PIL import Image

from draw import (BLUE, BOTTOM, CORAL, FLOW, INK, LEFT, PAPER, RIGHT, SHADE, TOP, dot, formula,
                  frame, group, line, oval, path, rect, render, svg)

THIRD = (RIGHT - LEFT) // 3
MIDDLE = (TOP + BOTTOM) / 2
# Face on the 48 x 48 input: half-width, depth and height of the mouth, then the height of the
# eyes and their distance to the center.
HALF, DEPTH, MOUTH, EYES, APART = 15.5, 11, 33.6, 6.4, 10
# Input, then the four blocks: left side, height on the page, cells per side and thickness.
# The thickness follows the channels, 5 units for 64. The true heights would halve each time.
LAYERS = ((82, 204, 48, 0), (216, 136, 24, 5), (316, 92, 12, 10), (395, 62, 6, 20),
          (466.5, 42, 3, 40))
# Width and slant of a layer seen from the side, for a height of 1.
WIDE, SLANT = .56, .19
# Classes in the order of the notebook, with the height, bend and half-width of the mouth.
CLASSES = {'angry': (.56, -.4, .35), 'happy': (.2, .78, .5), 'neutral': (.38, 0, .42),
           'sad': (.56, -.54, .4), 'surprised': None}
OUTPUT, SMALL, LARGE = 712, 21, 30


def mouth(t):
    """Point of the mouth on the input, from its left corner (t = 0) to the right one."""
    return 24 + HALF * (2*t - 1), MOUTH + 4 * DEPTH * t * (1 - t)


def pooled():
    """The face at 48 x 48 pixels, then after each max pooling. Ink counts as 1."""
    curve = 'M{} {}Q24 {} {} {}'.format(*mouth(0), MOUTH + 2*DEPTH, *mouth(1))
    art = line(curve, INK, 2.5) + ''.join(oval(24 + side*APART, EYES, 1.7, 2.8, INK)
                                          for side in (-1, 1))
    image = Image.open(BytesIO(render(svg('', '', art, '0 0 48 48', 48, 48)))).convert('L')
    low, high = image.getextrema()
    values = [[(high - image.getpixel((x, y))) / (high - low) for x in range(48)]
              for y in range(48)]
    yield values
    while len(values) > 3:
        half = range(len(values) // 2)
        values = [[max(values[2*y + j][2*x + i] for i in (0, 1) for j in (0, 1))
                   for x in half] for y in half]
        yield values


def tint(value):
    """Paper for 0, light blue for 0.5 and blue for 1."""
    start, end, t = (PAPER, FLOW, 2*value) if value < .5 else (FLOW, BLUE, 2*value - 1)
    mix = [int(start[i:i+2], 16) * (1 - t) + int(end[i:i+2], 16) * t for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(c):02X}' for c in mix)


def place(layer, x, y, depth=0):
    """Page position of a point of the 48 x 48 grid, at some depth in the layer."""
    left, size = layer[:2]
    return left + size * WIDE * x/48 + depth, MIDDLE + size * (y/48 - .5 + SLANT * (x/48 - .5))


def polygon(*corners):
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in corners) + 'Z'


def square(layer, x=0, y=0, side=48):
    corners = (x, y), (x + side, y), (x + side, y + side), (x, y + side)
    return polygon(*(place(layer, *corner) for corner in corners))


def block(layer):
    """Block without its map: top, side with a line every 64 channels, then blank front."""
    a, b, c = (place(layer, *corner) for corner in ((0, 0), (48, 0), (48, 48)))
    d, e, f = ((x + layer[3], y) for x, y in (a, b, c))
    top, side = polygon(a, d, e, b), polygon(b, e, f, c)
    sheets = ''.join(line(f'M{b[0] + i:.1f} {b[1]:.1f}V{c[1]:.1f}', FLOW, 1.7)
                     for i in range(5, layer[3], 5))
    return (path(top, FLOW) + path(side, PAPER) + sheets + line(top + side, INK, 2.4)
            + path(square(layer), PAPER))


def cells(layer, values):
    """Map on the front of a block. The gap between two cells grows with their size."""
    _, size, n, _ = layer
    return ''.join(path(square(layer, 48*x/n, 48*y/n, 48/n), tint(value), PAPER,
                        round(.005 * (size/n)**2, 2))
                   for y, row in enumerate(values) for x, value in enumerate(row) if value > .1)


def threads(first, second):
    """Lines from the mouth and the eyes of a layer to the same points of the next one."""
    marks = [mouth(i/16) for i in range(17)]
    marks += [(24 + side*APART, EYES + y) for side in (-1, 1) for y in (-2.2, 0, 2.2)]
    return ''.join(line(polygon(place(first, *mark, first[3]), place(second, *mark))[:-1],
                        FLOW, 1.5) for mark in marks)


def camera(layer):
    """Input face in its detection box."""
    curve = polygon(*(place(layer, *mouth(i/40)) for i in range(41)))[:-1]
    eyes = [place(layer, 24 + side*APART, EYES) for side in (-1, 1)]
    return (path(square(layer), PAPER) + line(curve, INK, 3.6)
            + ''.join(oval(round(x, 1), round(y, 1), 4.1, 12, INK) for x, y in eyes)
            + line(square(layer), CORAL, 2.8))


def output(name, y):
    """Output neuron with the face of its class. Only the happy one is on."""
    on = name == 'happy'
    r, fill, edge, color, w = ((LARGE, BLUE, BLUE, PAPER, 4.2) if on else
                               (SMALL, PAPER, FLOW, FLOW, 2.2))
    eyes = y - (.12 if name == 'angry' else .24) * r
    art = dot(OUTPUT, y, r, fill, f'stroke="{edge}" stroke-width="2.2"')
    for side in (-1, 1):
        art += oval(round(OUTPUT + side*.34*r, 1), round(eyes, 1), round(.095*r, 1),
                    round(.155*r, 1), color)
        if name == 'angry':
            art += line(f'M{OUTPUT + side*.58*r:.1f} {y - .5*r:.1f}'
                        f'L{OUTPUT + side*.18*r:.1f} {y - .32*r:.1f}', color, w)
    if name == 'surprised':
        return art + oval(OUTPUT, round(y + .38*r, 1), round(.15*r, 1), round(.21*r, 1), 'none',
                          f'stroke="{color}" stroke-width="{w}"')
    level, bend, half = (r * value for value in CLASSES[name])
    return art + line(f'M{OUTPUT - half:.1f} {y + level:.1f}Q{OUTPUT} {y + level + bend:.1f} '
                      f'{OUTPUT + half:.1f} {y + level:.1f}', color, w)


def illustration():
    maps, last = list(pooled()), LAYERS[-1]
    # From back to front, so that the lines leave from behind each block. They land on the
    # face of the next one, except on the last map, which is too small.
    network = ''
    for i in range(len(LAYERS) - 1, 0, -1):
        parts = [block(LAYERS[i]), threads(LAYERS[i-1], LAYERS[i])]
        network += (''.join(parts[::-1] if LAYERS[i] is last else parts)
                    + cells(LAYERS[i], maps[i]) + line(square(LAYERS[i]), INK, 2.4))
    network += camera(LAYERS[0])

    # Each of the nine cells is connected to each output. The happy lines go on top.
    heights = {name: TOP + 40 + i * (BOTTOM - TOP - 80) / 4 for i, name in enumerate(CLASSES)}
    starts = [place(last, x, y, last[3]) for x in (8, 24, 40) for y in (8, 24, 40)]
    links = ''
    for name in sorted(CLASSES, key='happy'.__eq__):
        on, y = name == 'happy', heights[name]
        end = OUTPUT - (LARGE if on else SMALL)
        links += ''.join(line(f'M{a:.1f} {b:.1f}C{a+72:.1f} {b:.1f} {end-80} {y} {end} {y}',
                              BLUE if on else FLOW, 1.7 if on else 1.5) for a, b in starts)

    art = (rect(RIGHT - THIRD, TOP, THIRD, BOTTOM - TOP, SHADE) + group(links, name='links')
           + ''.join(output(name, y) for name, y in heights.items())
           + group(network, name='network') + frame()
           + formula(r'48\times 48', LAYERS[0][0] + WIDE*LAYERS[0][1]/2, 414, 31, CORAL)
           + formula(r'512\times 3\times 3', last[0] + (WIDE*last[1] + last[3])/2, 414, 31, INK)
           + formula(r'\mathrm{happy}', OUTPUT, 414, 31, BLUE))
    return svg('Facial Emotion Recognition',
               'A smiling face enters a convolutional network. Through four blocks that get '
               'smaller and thicker, it turns into a 3 by 3 grid. Lines connect this grid to '
               'five output faces: angry, happy, neutral, sad and surprised. The happy one is '
               'lit.', art)
