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
- **Constrained-Math** draws the constrained training behind the [father and son example](https://github.com/i-chenene/constrained-math#constrainedmath) as a phase portrait. The model can give two answers, x = 18 or 42 + x = 2(12 + x). Both are correct, but only the equation passes the [third check](https://github.com/i-chenene/constrained-math/blob/main/cm/equations/rewards.py), so it scores λ more. The horizontal axis is the log-odds of writing the equation and the vertical axis is λ. On the shaded side, at least 95% of the answers contain the equation. λ grows while this target is missed and relaxes once it is met, so the blue curve overshoots, then spirals into the target. The thin curves are other starting points. `math_problem.py` integrates the continuous version of this two-answer model with the project's target (0.95), dual step (0.05), KL coefficient (0.04) and first multiplier (0.25). The policy step and the reference policy, which writes the equation 12% of the time, are choices made for the drawing. No training run or measured result is shown.
