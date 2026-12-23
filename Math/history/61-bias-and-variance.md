# From Occam's razor to the double descent

**The maths behind it:** [Overfitting, bias and variance](../lessons/61-bias-and-variance.md)

**The razor.** William of Ockham, a 14th-century friar, is remembered for the rule that one should not assume more than necessary. It is an old warning against explanations that explain too much.

**Six parameters.** In 1953 the physicist Freeman Dyson proudly showed Enrico Fermi calculations that agreed with Fermi's measurements. Fermi asked how many free parameters he had used. Four, said Dyson. Fermi quoted his friend John von Neumann: with four parameters I can fit an elephant, and with five I can make him wiggle his trunk. Dyson gave up that line of work. He told the story himself in 2004. In 2010 three physicists really drew an elephant with four (complex) parameters.

**The formula.** In 1992 Stuart Geman, Elie Bienenstock and René Doursat brought the split into bias and variance to neural networks and spoke of a *dilemma*. The U-shaped curve entered every textbook.

**The surprise.** Modern networks have far more weights than data and still generalize. In 2017 Chiyuan Zhang and colleagues showed that they can memorize completely random labels. In 2019 Mikhail Belkin and colleagues described **double descent**: as models grow, the test error first follows the U, peaks where the model can just fit every point, and then falls *again*.

So the classical picture is not wrong, but it is not the whole story. Counting parameters is a poor measure of complexity.

**Sources**

- Dyson, F. (2004). A meeting with Enrico Fermi. *Nature*, 427.
- Geman, S., Bienenstock, E., & Doursat, R. (1992). Neural networks and the bias/variance dilemma. *Neural Computation*, 4.
- Belkin, M., et al. (2019). Reconciling modern machine-learning practice and the classical bias–variance trade-off. *PNAS*, 116.

---

← [Risk and generalization](60-risk-and-generalization.md) · [All lessons](../README.md) · [Bayes' rule and priors](62-bayes-rule-and-priors.md) →
