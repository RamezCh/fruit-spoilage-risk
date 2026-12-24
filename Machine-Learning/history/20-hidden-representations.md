# Family trees, cats and queens

**The lesson:** [Hidden representations](../lessons/20-hidden-representations.md)

**In the cat's brain.** In 1959 David Hubel and Torsten Wiesel recorded nerve cells of a cat. By accident they noticed that a cell did not react to the dots they were showing but to the *edge* of the glass slide as they pushed it in. Some cells react to edges of a certain direction, later stages to more complex shapes. In 1981 they received the Nobel Prize.

**Two families.** In 1986 Geoffrey Hinton trained a small network on relationships in two family trees, one English and one Italian: "Who is Colin's aunt?" Afterwards he looked at the hidden units. One had come to stand for nationality, another for the generation, another for the branch of the family. Nobody had told the network that such things exist. It had invented **concepts** because they were useful.

**King minus man plus woman.** In 2013 a team around Tomas Mikolov at Google showed word representations from huge amounts of text. If one calculated *king − man + woman*, the result was close to *queen*. The example became famous. Later work showed that the arithmetic is less reliable than it sounds, and that such representations also adopt prejudices from the text.

**Today** the question of what single directions in large networks mean has become a field of its own, called *interpretability*.

**Sources**

- Hinton, G. E. (1986). Learning distributed representations of concepts. *Cognitive Science Society*.
- Hubel, D. H., & Wiesel, T. N. (1959). Receptive fields of single neurones in the cat's striate cortex. *Journal of Physiology*, 148.
- Mikolov, T., et al. (2013). Efficient estimation of word representations in vector space. arXiv:1301.3781.

---

← [The multilayer perceptron (MLP)](19-multilayer-perceptron.md) · [All lessons](../README.md) · [The training loop](21-training-loop.md) →
