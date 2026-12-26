"""Phase portrait of the constrained training, reduced to two correct answers.

x = 18 and 42 + x = 2(12 + x) earn the same reward for the answer. Only the equation
passes the third check, so it scores lambda more. The policy climbs the expected score
minus the KL penalty by natural gradient. Lambda follows the update in the README.
"""
from math import exp, hypot, log

from draw import (BLUE, BOTTOM, CORAL, FLOW, INK, LEFT, PAPER, RIGHT, SHADE, TOP, dot, dotted,
                  formula, frame, group, line, path, rect, svg)

# Target, dual step, KL coefficient and first multiplier used by the project.
TARGET, ETA, BETA, FIRST = .95, .05, .04, .25
# Free choices of the drawing. The reference writes the equation 12% of the time.
REFERENCE, SPEED = -2, .45

# Horizontal axis: log-odds of writing the equation. Vertical axis: multiplier.
LOW, HIGH, CEILING = -4, 11.2, .8
WIDTH, HEIGHT = (RIGHT - LEFT) / (HIGH - LOW), (BOTTOM - TOP) / CEILING


def place(odds, weight):
    return LEFT + (odds - LOW) * WIDTH, BOTTOM - weight * HEIGHT


ODDS = log(TARGET / (1 - TARGET))
START = place(REFERENCE, FIRST)
END = place(ODDS, BETA * (ODDS - REFERENCE))


def direction(x, y):
    """Unit tangent of the training flow at a point of the drawing."""
    odds, weight = LOW + (x - LEFT) / WIDTH, (BOTTOM - y) / HEIGHT
    u = SPEED * (weight - BETA * (odds - REFERENCE)) * WIDTH
    v = -ETA * (TARGET - 1 / (1 + exp(-odds))) * HEIGHT
    size = hypot(u, v)
    return u / size, v / size


def trajectory(x, y, stop, step=1.5):
    """Points and tangents along the flow, by arc length with the midpoint rule."""
    points = [(x, y, *direction(x, y))]
    while not stop(x, y) and len(points) < 4000:
        u, v = points[-1][2:]
        u, v = direction(x + step/2 * u, y + step/2 * v)
        x, y = x + step * u, y + step * v
        points.append((x, y, *direction(x, y)))
    return points


def curve(points, every=9):
    """Cubic Bezier curves through regular samples, tangent to the flow."""
    knots = points[:-1:every] + points[-1:]
    d = 'M{:.1f} {:.1f}'.format(*knots[0])
    for (x, y, u, v), (x2, y2, u2, v2) in zip(knots, knots[1:]):
        h = hypot(x2 - x, y2 - y) / 3
        d += (f'C{x + h*u:.1f} {y + h*v:.1f} {x2 - h*u2:.1f} {y2 - h*v2:.1f} '
              f'{x2:.1f} {y2:.1f}')
    return d


def cells(points, radius):
    """Half-unit cells within a radius of the points."""
    n = round(2 * radius)
    disk = [(i, j) for i in range(-n, n+1) for j in range(-n, n+1) if i*i + j*j <= n*n]
    return {(round(2*p[0]) + i, round(2*p[1]) + j) for p in points for i, j in disk}


def streamlines(main, gap=40):
    """Other starts, spaced along the border. Each one stops where it joins a curve."""
    starts = ([(x, BOTTOM) for x in range(LEFT + 22, round(END[0]) - 20, gap)]
              + [(LEFT, y) for y in range(BOTTOM - gap, TOP, -gap)]
              + [(RIGHT, y) for y in range(TOP + gap//2, BOTTOM, gap)])
    drawn, joined = list(main), cells(main, 1.5)

    def stop(x, y):
        inside = LEFT - 2 < x < RIGHT + 2 and TOP - 2 < y < BOTTOM + 2
        return (not inside or hypot(x - END[0], y - END[1]) < 6
                or (round(2*x), round(2*y)) in joined)

    for x, y in starts:
        if any(hypot(x - p[0], y - p[1]) < .4 * gap for p in drawn):
            continue
        points = trajectory(x, y, stop)
        drawn += points
        joined |= cells(points, .5)
        yield points


def arrow(x, y, u, v):
    tip = [(13, 0), (-9, 9), (-4, 0), (-9, -9)]
    d = 'L'.join(f'{x + a*u - b*v:.1f} {y + a*v + b*u:.1f}' for a, b in tip)
    return path(f'M{d}Z', BLUE, BLUE, 1.6)


def illustration():
    main = trajectory(*START, lambda x, y: hypot(x - END[0], y - END[1]) < 5)
    x, y = (round(c, 1) for c in END)
    flow = ''.join(line(curve(points), FLOW, 1.7) for points in streamlines(main))
    window = (f'<defs><clipPath id="window"><rect x="{LEFT}" y="{TOP}" '
              f'width="{RIGHT-LEFT}" height="{BOTTOM-TOP}"/></clipPath></defs>')
    art = (window + rect(x, TOP, round(RIGHT - x, 1), BOTTOM - TOP, SHADE)
           + group(flow, name='flow', attrs='clip-path="url(#window)"')
           + dotted(f'M{x} {TOP+3}V{BOTTOM}')
           + line(curve(main), BLUE, 5.2)
           + ''.join(arrow(*main[round(t * len(main))]) for t in (.31, .71))
           + dot(*(round(c, 1) for c in START), 9, PAPER, f'stroke="{BLUE}" stroke-width="4"')
           + dot(x, y, 9, CORAL)
           + frame()
           + formula(r'\lambda', LEFT - 24, TOP + 24, 38)
           + formula(r'\leftarrow\,x=18', LEFT, 414, 31, INK, 'start')
           + formula(r'95\%', x, 414, 30, CORAL)
           + formula(r'42+x=2(12+x)\,\rightarrow', RIGHT, 414, 31, BLUE, 'end'))
    return svg('Constrained-Math',
               'Phase portrait of constrained training on one age problem. The horizontal '
               'axis runs from the bare answer x = 18 to the equation 42 + x = 2(12 + x). '
               'The vertical axis is the multiplier λ. It grows until 95% of the answers '
               'contain the equation, then relaxes, and the curve spirals into the target. '
               'A two-answer model solved numerically, no training results.', art)
