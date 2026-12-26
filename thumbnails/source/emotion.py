"""One mouth drawn in small steps, from sad to neutral to happy.

The notebook sorts faces into five emotions. Three of them are enough to show the idea.
"""
from draw import (BLUE, BOTTOM, CORAL, FLOW, INK, LEFT, RIGHT, SHADE, TOP, dotted, formula,
                  frame, line, oval, rect, svg)

THIRD = (RIGHT - LEFT) // 3
SAD, NEUTRAL, HAPPY = (LEFT + THIRD//2 + i*THIRD for i in range(3))
# Odd, so that no thin line falls under the neutral mouth.
STEPS = 31
# Half-width and depth of the mouth, then the height of the mouth and of the eyes.
HALF, DEPTH, MOUTH, EYES = 76, 56, 240, 108


def mouth(x):
    """Parabola centered on x, from a frown to a smile. Its corners stay at the same height."""
    depth = DEPTH * (x - NEUTRAL) / (HAPPY - NEUTRAL)
    return f'M{x-HALF:.1f} {MOUTH}Q{x:.1f} {MOUTH + 2*depth:.1f} {x+HALF:.1f} {MOUTH}'


def eyes(x, color):
    return ''.join(oval(x + side*46, EYES, 8.5, 14, color) for side in (-1, 1))


def illustration():
    steps = ''.join(line(mouth(SAD + (HAPPY - SAD) * i/STEPS), FLOW, 1.7)
                    for i in range(1, STEPS))
    art = (rect(RIGHT - THIRD, TOP, THIRD, BOTTOM - TOP, SHADE) + steps
           + line(mouth(SAD), INK, 3.6) + dotted(mouth(NEUTRAL)) + line(mouth(HAPPY), BLUE, 5.2)
           + eyes(SAD, INK) + eyes(NEUTRAL, INK) + eyes(HAPPY, BLUE) + frame()
           + formula(r'\mathrm{sad}', SAD, 414, 31, INK)
           + formula(r'\mathrm{neutral}', NEUTRAL, 414, 31, CORAL)
           + formula(r'\mathrm{happy}', HAPPY, 414, 31, BLUE))
    return svg('Facial Emotion Recognition',
               'Three simple faces, sad, neutral and happy. Thin lines show the mouth '
               'changing step by step from one to the next. The happy face is highlighted.', art)
