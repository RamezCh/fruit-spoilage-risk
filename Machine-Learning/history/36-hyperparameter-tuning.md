# The settings of a world-class player

**The lesson:** [Hyperparameter tuning](../lessons/36-hyperparameter-tuning.md)

**Oil and gold.** In the 1950s and 60s the mining engineer Danie Krige in South Africa looked for gold with few expensive drillings, and Georges Matheron turned this into a theory of estimating between measured points. In the 1970s Jonas Mockus in Lithuania asked: where should I measure *next* if each measurement is expensive? This became *Bayesian optimization*.

**Into machine learning.** In 2012 Jasper Snoek, Hugo Larochelle and Ryan Adams applied it to networks. Their program found better settings for an image network than an expert who had developed it.

**AlphaGo.** In March 2016 the Go program of DeepMind beat Lee Sedol 4 to 1. Two years later the team revealed a detail. Shortly before the match the settings had been tuned automatically once more. Against its own earlier version the program then won 66.5 % of the games instead of 50. This version played in Seoul.

**The excess.** In 2016 Barret Zoph and Quoc Le at Google let a program design networks and used 800 graphics cards at once. The results were good and the electricity bill enormous. In 2020 it was shown several times that a well-made random search comes surprisingly close to such procedures.

**Sources**

- Chen, Y., et al. (2018). Bayesian optimization in AlphaGo. arXiv:1812.06855.
- Li, L., & Talwalkar, A. (2020). Random search and reproducibility for neural architecture search. *UAI*.
- Snoek, J., Larochelle, H., & Adams, R. P. (2012). Practical Bayesian optimization of machine learning algorithms. *NeurIPS*.

---

← [A stress test with wrong labels](35-stress-test-with-noise.md) · [All lessons](../README.md) · [Model selection](37-model-selection.md) →
