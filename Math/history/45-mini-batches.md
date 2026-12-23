# Learning from one example at a time

**The maths behind it:** [Mini-batches and epochs](../lessons/45-mini-batches.md)

**Statisticians first.** In 1951 Herbert Robbins and Sutton Monro asked how to find the root of a function if every measurement is noisy. Their answer: take small steps in the direction that the noisy measurement suggests, and let the steps become smaller. They proved that this works. It is the birth certificate of *stochastic* gradient descent.

**A machine that adapts.** In 1960 Bernard Widrow and his student Ted Hoff at Stanford built ADALINE, which corrected its weights after every single example. The rule is still found in echo cancellers in telephones.

**Forced by size.** When data sets grew, a full pass before every step became absurd. Léon Bottou argued in the 1990s and 2000s that for large data the noisy method is not a makeshift but the better one: it reaches a good solution before the exact method has finished its first pass.

**The size of the batch** is partly a question of hardware. Graphics cards calculate 64 rows almost as fast as one. Hence the popularity of powers of two, for which there is little deeper reason.

**Helpful noise?** In 2016 Nitish Keskar and colleagues reported that very large batches often generalize worse. Whether the noise itself helps, and why, is still debated.

**Sources**

- Bottou, L., & Bousquet, O. (2007). The tradeoffs of large scale learning. *NeurIPS*.
- Keskar, N. S., et al. (2017). On large-batch training for deep learning. *ICLR*.
- Robbins, H., & Monro, S. (1951). A stochastic approximation method. *Annals of Mathematical Statistics*, 22.

---

← [Gradient descent, batches and the learning rate](44-gradient-descent.md) · [All lessons](../README.md) · [Momentum](46-momentum.md) →
