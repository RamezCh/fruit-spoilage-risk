# Why throwing darts beats a tidy grid

**The maths behind it:** [Random search](../lessons/68-random-search.md)

**The tidy way.** For decades people tuned by hand or with a grid. A grid looks scientific and complete. It has one problem: with 10 values for each of 6 knobs there are a million combinations.

**Curse of dimensionality.** Richard Bellman coined this expression in the 1950s while working on planning problems. Every additional dimension multiplies the work.

**Chance as a tool.** Random trials were used in engineering early on. In 1958 Samuel Brooks compared strategies for finding a maximum and gave the argument with "at least one hit in the best region" that is still quoted.

**The paper.** In 2012 James Bergstra and Yoshua Bengio looked at neural networks and found that for a given data set only a few of the many knobs matter, but *different* ones for different data. So one cannot know in advance which. Their drawing of a grid next to random points, with the shadows on the axes, is one of the most copied figures in machine learning. Our picture is based on the same idea.

**Smarter ways.** Later methods learn from earlier trials: Bayesian optimization builds a model of the landscape, and *Hyperband* stops hopeless candidates early. In 2016 Benjamin Recht pointed out that random search with twice the budget often keeps up with clever methods. It is the baseline everybody has to beat.

**Sources**

- Bergstra, J., & Bengio, Y. (2012). Random search for hyper-parameter optimization. *JMLR*, 13, 281–305.
- Brooks, S. H. (1958). A discussion of random methods for seeking maxima. *Operations Research*, 6.
- Li, L., et al. (2018). Hyperband: A novel bandit-based approach to hyperparameter optimization. *JMLR*, 18.

---

← [Learning curves](67-learning-curves.md) · [All lessons](../README.md) · [Inductive bias](69-inductive-bias.md) →
