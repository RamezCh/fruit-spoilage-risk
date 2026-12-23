# A note by Cauchy and the birth of learning from noise

**The maths behind it:** [Gradient descent, batches and the learning rate](../lessons/44-gradient-descent.md)

**Astronomy again.** In 1847 Augustin-Louis Cauchy needed to solve the equations for the orbits of heavenly bodies. In a note of three pages he suggested to start anywhere and move repeatedly in the direction in which the function falls. He promised a longer paper and never wrote it. Jacques Hadamard described a similar method in 1908.

**Learning from noise.** In 1951 Herbert Robbins and his student Sutton Monro asked: what if every measurement of the slope is noisy? They proved that you still arrive if the steps shrink in the right way: slowly enough to reach the goal, fast enough for the noise to die out. This is **stochastic** gradient descent.

**A first use in machines.** In 1960 Bernard Widrow and Ted Hoff built ADALINE at Stanford, which adjusted its weights after every example. The rule was used in telephone lines for decades to remove echoes.

**The surprise.** For a long time SGD was seen as the poor man's choice, used when better methods are too expensive. In the 2000s Léon Bottou argued the reverse: with huge data a rough but quick step is worth more than an exact but slow one. Later work added that the noise may even help to find solutions that generalize better. Why this works so well is still being studied.

**Sources**

- Cauchy, A. (1847). Méthode générale pour la résolution des systèmes d'équations simultanées. *Comptes Rendus*, 25.
- Robbins, H., & Monro, S. (1951). A stochastic approximation method. *Annals of Mathematical Statistics*, 22.
- Bottou, L., & Bousquet, O. (2007). The tradeoffs of large scale learning. *NeurIPS*.

---

← [Backpropagation](43-backpropagation.md) · [All lessons](../README.md) · [Mini-batches and epochs](45-mini-batches.md) →
