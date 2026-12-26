"""A question about a scene, and its answer.

The lines rise from the question, pass behind the other objects and wrap around the cube.
Sphere, cylinder and cube are the three shapes of CLEVR, seen slightly from above.
"""
from math import asin, cos, pi, radians, sin, tan

from draw import (BLUE, BOTTOM, CORAL, FLOW, INK, LEFT, PAPER, RIGHT, SHADE, TOP, dot, formula,
                  frame, group, line, oval, path, rect, svg)

THIRD = (RIGHT - LEFT) // 3
ANSWER = RIGHT - THIRD//2
# Lines from the question to the cube, and the width of the question they start from.
LINES, START, END = 12, 74, 350
# Angle of the view above the horizon, and the turn of the cube.
VIEW, TURN = radians(24), radians(35)
UP, DEPTH = cos(VIEW), sin(VIEW)


def points(*corners, close=False):
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in corners) + 'Z' * close


def sphere(x, y, r, color, rings):
    """Sphere standing at height y on the page, with evenly spaced parallels."""
    y -= r * UP
    art = dot(x, round(y, 1), r, PAPER)
    for i in range(1, rings):
        latitude = pi * (i/rings - .5)
        rx, level = r * cos(latitude), y - r * sin(latitude) * UP
        ry, seen = rx * DEPTH, tan(latitude) * tan(VIEW)
        if seen >= 1:    # the whole circle faces the viewer
            art += oval(x, round(level, 1), round(rx, 1), round(ry, 1), 'none',
                        f'stroke="{FLOW}" stroke-width="1.7"')
        elif seen > -1:  # the back of the circle is hidden
            a, b = rx * cos(asin(seen)), level - ry * seen
            art += line(f'M{x-a:.1f} {b:.1f}A{rx:.1f} {ry:.1f} 0 {int(seen > 0)} 0 '
                        f'{x+a:.1f} {b:.1f}', FLOW, 1.7)
    return art + dot(x, round(y, 1), r, 'none', f'stroke="{color}" stroke-width="2.8"')


def cylinder(x, y, r, h, color, rings):
    """Cylinder standing at height y on the page, with evenly spaced rings."""
    ry, h = round(r * DEPTH, 1), h * UP
    y -= ry
    levels = [y - h*i/rings for i in range(rings)]
    base, *others = [f'{x-r} {at:.1f}A{r} {ry} 0 0 0 {x+r} {at:.1f}' for at in levels]
    outline = f'M{x-r} {y-h:.1f}L{base}V{y-h:.1f}'
    return (path(outline + 'Z', PAPER) + ''.join(line('M' + ring, FLOW, 1.7) for ring in others)
            + line(outline, color, 2.8)
            + oval(x, round(y - h, 1), r, ry, PAPER, f'stroke="{color}" stroke-width="2.8"'))


def cube(x, y, size):
    """Cube standing at height y on the page, and the left end of each line around it."""
    corners = [(size/2 * (a*cos(TURN) - b*sin(TURN)), size/2 * (a*sin(TURN) + b*cos(TURN)))
               for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    nearest = min(b for _, b in corners)
    front, right, back, left = [(x + a, y - (b - nearest) * DEPTH) for a, b in corners]
    entry = left[0] - 2.6, left[1]    # outer side of the bold edge

    def lift(corner, part=1):
        return corner[0], corner[1] - part * size * UP

    parts = [i / (LINES + 1) for i in range(LINES, 0, -1)]
    outline = points(left, front, right, lift(right), lift(back), lift(left), close=True)
    art = (path(outline, BLUE)
           + path(points(*map(lift, (left, front, right, back)), close=True), FLOW)
           + line(outline + points(*map(lift, (left, front, right))), BLUE, 5.2)
           + ''.join(line(points(*(lift(c, p) for c in (entry, left, front, right))), FLOW, 1.7)
                     for p in parts))
    return art, [lift(entry, p) for p in parts]


def illustration():
    asked, ends = cube(ANSWER, 292, 116)
    lines = ''
    for i, (x, y) in enumerate(ends):
        start = START + (END - START) * i / (LINES - 1)
        lines += line(f'M{start:.1f} {BOTTOM}C{start:.1f} {BOTTOM-190} {x-200:.1f} {y:.1f} '
                      f'{x:.1f} {y:.1f}', FLOW, 1.7)
    art = (rect(RIGHT - THIRD, TOP, THIRD, BOTTOM - TOP, SHADE) + group(lines, name='question')
           + sphere(188, 236, 66, CORAL, 10) + cylinder(424, 270, 50, 124, INK, 9)
           + asked + frame()
           + formula(r'\mathrm{What\ color\ is\ the\ cube?}', LEFT, 414, 31, INK, 'start')
           + formula(r'\mathrm{blue}', ANSWER, 414, 31, BLUE))
    return svg('FiLM — Visual Question Answering',
               'A scene with a sphere, a cylinder and a blue cube. Below it, the question '
               '“What color is the cube?” and the answer “blue”. Thin lines rise from the '
               'question, pass behind the other objects and wrap around the cube.', art)
