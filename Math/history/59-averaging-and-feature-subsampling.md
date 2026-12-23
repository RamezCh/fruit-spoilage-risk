# The weight of an ox

**The maths behind it:** [Averaging models and random features](../lessons/59-averaging-and-feature-subsampling.md)

**Plymouth, 1906.** At a country fair visitors could guess the dressed weight of an ox. Francis Galton, then 84 years old and no friend of democracy, collected 787 tickets. The middle estimate was 1,207 pounds, the true weight 1,198: less than one percent off. The mean was even closer. Galton published it in *Nature* in 1907 under the title *Vox populi* and admitted that the judgement of the many was better than he had expected.

**Committees of machines.** In 1990 Lars Kai Hansen and Peter Salamon showed that several neural networks together make fewer mistakes than one, if their errors differ.

**Artificial diversity.** Leo Breiman let trees grow on bootstrap samples in 1996 and called it *bagging*. Tin Kam Ho at Bell Labs gave each tree a random subset of the features in 1995 and 1998. Breiman combined the two in 2001: the **random forest**. In the paper he also proved that its error depends on just two things, how strong the single trees are and how little they are correlated.

**A million dollars.** From 2006 to 2009 Netflix offered a prize for a 10 % better film recommendation. The winners blended hundreds of models. Two teams reached the same result in the end, and the one that had submitted 20 minutes earlier won.

**Sources**

- Breiman, L. (2001). Random forests. *Machine Learning*, 45.
- Galton, F. (1907). Vox populi. *Nature*, 75.
- Ho, T. K. (1998). The random subspace method for constructing decision forests. *IEEE TPAMI*, 20.

---

← [Histogram binning](58-histogram-binning.md) · [All lessons](../README.md) · [Risk and generalization](60-risk-and-generalization.md) →
