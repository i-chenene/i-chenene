"""Run with python source/build.py. Paths are relative to this file."""
from io import BytesIO
from xml.etree import ElementTree
from PIL import Image

from draw import OUT, render
import emotion
import film
import math_problem


def build():
    sources = [('facial-emotion-recognition', emotion), ('film-vqa', film),
               ('constrained-math', math_problem)]
    for directory in ('svg', 'png', 'review'):
        (OUT / directory).mkdir(exist_ok=True)
    images = []
    for stem, module in sources:
        svg = module.illustration()
        root = ElementTree.fromstring(svg)
        ids = [node.get('id') for node in root.iter() if 'id' in node.attrib]
        assert len(set(ids)) == len(ids)
        assert not any(node.tag.endswith(('image', 'script', 'text')) for node in root.iter())
        (OUT / 'svg' / f'{stem}.svg').write_text(svg, encoding='utf-8', newline='\n')
        png = render(svg)
        image = Image.open(BytesIO(png))
        assert image.size == (1600, 900) and image.getchannel('A').getextrema() == (255, 255)
        (OUT / 'png' / f'{stem}.png').write_bytes(png)
        images.append(image.convert('RGB'))
    for width, gap, name in [(800, 28, 'contact-sheet'), (300, 12, 'at-300px')]:
        h = round(width * 9 / 16)
        sheet = Image.new('RGB', (3 * width + 4 * gap, h + 2 * gap), 'white')
        for i, im in enumerate(images):
            sheet.paste(im.resize((width, h), Image.Resampling.LANCZOS),
                        (gap + i * (width + gap), gap))
        sheet.save(OUT / 'review' / f'{name}.png')


if __name__ == '__main__':
    build()
