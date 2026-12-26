"""Shared drawing primitives. Coordinates are in half-size design units."""
from pathlib import Path
from xml.sax.saxutils import escape

from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
import resvg_py

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
PAPER = '#FAF8F2'
INK = '#192937'
BLUE = '#345FAD'
CORAL = '#AE442B'
FLOW = '#AFC1DC'
SHADE = '#E9EFF8'

# Frame shared by the three figures.
LEFT, RIGHT, TOP, BOTTOM = 62, 764, 30, 368


def path(d, fill=INK, stroke='none', w=1, attrs=''):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {attrs}/>'


def line(d, color=INK, w=2, attrs=''):
    return path(d, 'none', color, w, attrs)


def rect(x, y, w, h, fill, r=0, attrs=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {attrs}/>'


def oval(x, y, rx, ry, fill, attrs=''):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" {attrs}/>'


def dot(x, y, r, color, attrs=''):
    return oval(x, y, r, r, color, attrs)


def dotted(d):
    return line(d, CORAL, 2.8, 'stroke-dasharray="1 7"')


def frame():
    return rect(LEFT, TOP, RIGHT-LEFT, BOTTOM-TOP, 'none', 0,
                f'stroke="{INK}" stroke-width="2.4" stroke-linejoin="miter"')


def group(content, transform='', name='', attrs=''):
    key = f' id="{name}"' if name else ''
    move = f' transform="{transform}"' if transform else ''
    return f'<g{key}{move} {attrs}>\n{content}\n</g>\n'


def formula(tex, x, y, size, color=INK, anchor='middle'):
    """Outlined STIX formula, positioned by baseline and anchor."""
    glyphs = TextPath((0, 0), f'${tex}$', size=size, prop=FontProperties(math_fontfamily='stix'))
    box = glyphs.get_extents()
    left = x - box.x0 - {'start': 0, 'middle': .5, 'end': 1}[anchor] * box.width
    d = ''
    for points, code in glyphs.iter_segments(simplify=False, curves=True):
        d += {1: 'M', 2: 'L', 3: 'Q', 4: 'C', 79: 'Z'}[code]
        if code != 79:
            d += ' '.join(f'{round(left + a, 2)} {round(y - b, 2)}'
                          for a, b in zip(points[::2], points[1::2]))
    return group(path(d, color), attrs=f'aria-label="{escape(tex)}"')


def svg(title, desc, art, view='0 0 800 450', width=1600, height=900):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="{view}" stroke-linecap="round" stroke-linejoin="round" '
            'role="img" aria-labelledby="title description">\n'
            f'<title id="title">{escape(title)}</title>\n'
            f'<desc id="description">{escape(desc)}</desc>\n'
            + rect(0, 0, 800, 450, PAPER) + '\n' + art + '\n</svg>\n')


def render(markup):
    return resvg_py.svg_to_bytes(svg_string=markup, skip_system_fonts=True)
