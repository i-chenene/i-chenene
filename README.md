# Iliès Chenene

AI research intern at [Safran](https://www.safran-group.com/), working on data selection for self-supervised pretraining of vision models.

Open to a research internship from April 2027.

**Projects:**
- [Constrained-Math](https://github.com/i-chenene/constrained-math): I'm training
  Qwen2.5-Math-7B-Instruct to read a maths problem in French and write the equation
  I'd use to solve it. The right answer alone isn't enough, so I use LoRA and
  constrained GRPO, and test whether learned constraint weights beat fixed ones.
  I built the dataset from 2,792 past exam papers.
- [FiLM-VQA](https://github.com/i-chenene/FiLM-VQA): ask a question about an image and
  the model answers it. With [FiLM](https://arxiv.org/abs/1709.07871), the question
  modulates the feature maps of the CNN. I implemented it in PyTorch with Valentin
  Porlier (94% on Sort-of-CLEVR), then we applied the same conditioning to style
  transfer.
- [Facial emotion recognition](https://github.com/i-chenene/emotion-recognition): a CNN
  that recognizes five expressions live from a webcam. I trained it from scratch on
  FER2013 with Maxime Clere-Hamelin. It reaches 73% accuracy on the test set, with 88%
  recall on happy faces but only 56% on angry ones.

<a href="https://github.com/i-chenene/constrained-math"><img src="thumbnails/png/constrained-math.png" width="32%" alt="A sheet of paper asks the age problem in French. The words 42, 12, combien and double are highlighted, and each highlight runs to its place in the equation 42 + x = 2(12 + x)."></a>
<a href="https://github.com/i-chenene/FiLM-VQA"><img src="thumbnails/png/film-vqa.png" width="32%" alt="Lines run from the question 'What color is the cube?' past a sphere and a cylinder to a blue cube. The answer is 'blue'."></a>
<a href="https://github.com/i-chenene/emotion-recognition"><img src="thumbnails/png/facial-emotion-recognition.png" width="32%" alt="A smiling face goes through a CNN. Four blocks shrink it to a 3 by 3 grid, and the happy face lights up among the five outputs."></a>

[ichenene.cv](https://ichenene.cv/) · [CV](https://ichenene.cv/resume.pdf) · [LinkedIn](https://www.linkedin.com/in/ilieschenene/) · [email](mailto:ilies.chenene@universite-paris-saclay.fr)
