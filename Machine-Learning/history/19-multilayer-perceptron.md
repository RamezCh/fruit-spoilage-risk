# A machine learns to read aloud

**The lesson:** [The multilayer perceptron (MLP)](../lessons/19-multilayer-perceptron.md)

**Babbling.** In 1986 and 1987 Terrence Sejnowski and Charles Rosenberg trained a network with one hidden layer to pronounce English text. **NETtalk** saw seven letters at a time and had to find the sound of the middle one. English spelling is full of exceptions, and linguists had collected rules for years.

They connected the output to a speech synthesizer and recorded the training. At first it sounded like a baby babbling, then like words with wrong sounds, after one night like a child reading. The tape was played on television and did more for the reputation of neural networks than many theorems.

**A van without a driver.** In 1989 Dean Pomerleau in Pittsburgh presented **ALVINN**. A small network with one hidden layer looked at a coarse camera picture of 30 by 32 points and turned the steering wheel. It had learned by watching a human driver for a few minutes. In 1995 a successor steered a van across the United States for more than 98 % of the way. The pedals remained with the humans.

**Small by today's standards.** NETtalk had about 18,000 weights, hardly four times as many as our fruit network. Language models have hundreds of billions. The building block is the same.

**Sources**

- Pomerleau, D. A. (1989). ALVINN: an autonomous land vehicle in a neural network. *NeurIPS*.
- Sejnowski, T. J., & Rosenberg, C. R. (1987). Parallel networks that learn to pronounce English text. *Complex Systems*, 1.

---

← [Linear models](18-linear-models.md) · [All lessons](../README.md) · [Hidden representations](20-hidden-representations.md) →
