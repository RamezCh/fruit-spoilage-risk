# What can be learned at all?

**The maths behind it:** [Risk and generalization](../lessons/60-risk-and-generalization.md)

**Philosophy first.** In 1739 David Hume asked what entitles us to conclude the future from the past. That the sun has always risen does not *prove* that it will rise tomorrow. Every learning machine has inherited this problem.

**Moscow.** At the end of the 1960s Vladimir Vapnik and Alexey Chervonenkis found conditions under which a small error on the examples *guarantees* a small error on new cases. What counts is not the number of parameters but the richness of the model class: how many label patterns can it reproduce? This *VC dimension* remained almost unknown in the West for years.

**Computer science joins in.** In 1984 Leslie Valiant published *A theory of the learnable*. A concept is learnable if one can get it *probably approximately correct* with a reasonable number of examples. He received the Turing Award in 2010.

**From theory to tool.** Vapnik emigrated to the United States and joined Bell Labs. In the 1990s his ideas led to the support vector machine.

**No free lunch.** In 1996 David Wolpert showed: averaged over all conceivable worlds, no learning method is better than another. Success always means that the assumptions fit *our* world.

**The open riddle.** Large networks could memorize everything and still generalize well. The classical bounds do not explain it.

**Sources**

- Valiant, L. G. (1984). A theory of the learnable. *Communications of the ACM*, 27.
- Vapnik, V. N., & Chervonenkis, A. Y. (1971). On the uniform convergence of relative frequencies of events to their probabilities. *Theory of Probability and Its Applications*, 16.
- Wolpert, D. H. (1996). The lack of a priori distinctions between learning algorithms. *Neural Computation*, 8.

---

← [Averaging models and random features](59-averaging-and-feature-subsampling.md) · [All lessons](../README.md) · [Overfitting, bias and variance](61-bias-and-variance.md) →
