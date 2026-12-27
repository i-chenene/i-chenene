# Project illustrations

Compare the [contact sheet](review/contact-sheet.png) and the [300-pixel preview](review/at-300px.png). Each file in `svg/` or `png/` is 1600 × 900. Each SVG is self-contained, with outlined lettering and an accessible title and description.

## Rebuild

From this directory, install the dependencies once and run the generator. The second command works offline. The exports were built with Python 3.13.

```sh
python -m pip install -r source/requirements.txt
python -B source/build.py
```

Edit the drawings on the 800 × 450 design grid in `source/`. The SVG viewport scales this grid by two. Shared colors, text outlines and shapes live in `draw.py`. The labels use the STIX fonts bundled with Matplotlib.

## Drawing notes

- **Facial Emotion Recognition** sends a smiling face through the CNN of the [webcam notebook](https://github.com/i-chenene/emotion-recognition/blob/main/emotion_rec.ipynb). The red frame is the 48 × 48 face crop. The four blocks are the outputs of the four convolutional blocks, from 64 × 24 × 24 to 512 × 3 × 3. Each one shows the right number of cells, and its thickness follows the number of channels. Its height should halve every time, but it shrinks less so that the last block stays readable. The cells come from applying the four max poolings to the drawn face. No learned filter is involved, so these are not activation maps. The hidden layers of the classifier are left out, and the five output faces keep the order of the notebook. Lighting up the happy one is a design choice, not a model prediction. Edit the proportions at the top of `emotion.py`.
- **FiLM** asks one question about a scene made of the three CLEVR shapes: a sphere, a cylinder and a cube. Lines rise from the question, pass behind the other objects and wrap around the cube, whose color is the answer. They stand for the conditioning. The [question encoder](https://github.com/i-chenene/FiLM-VQA/blob/main/clevr/models/film_gen.py) supplies a scale and shift for each channel, and the [FiLM layer](https://github.com/i-chenene/FiLM-VQA/blob/main/clevr/models/filmed_net.py) applies them to the image features. Different questions can therefore make different features stand out. The answer follows from the scene itself. No model predictions or measured activation maps are shown. Edit the objects at the end of `film.py`.
- **Constrained-Math** shows the task on the [father and son example](https://github.com/i-chenene/constrained-math#constrainedmath). In the French problem, the words 42, 12, combien (how many) and double are highlighted, and each highlight runs to its place in the equation 42 + x = 2(12 + x). The links are a design choice, not an attention map or a model prediction. This SVG does not come from `source/` yet. `math_problem.py` still draws the previous figure, a phase portrait of the training, so running `build.py` would overwrite the new one.
