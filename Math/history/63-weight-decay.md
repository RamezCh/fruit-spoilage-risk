# Three inventions of the same rubber band

**The maths behind it:** [Weight decay and the L2 penalty](../lessons/63-weight-decay.md)

**Underground.** During the Second World War the Russian mathematician Andrey Tikhonov worked on finding ore from measurements at the surface. Such *inverse problems* are treacherous: tiny errors in the measurement lead to wildly different answers. In 1943, and fully in 1963, he showed that a small penalty on the solution makes the problem stable.

**The chemical factory.** Arthur Hoerl was a statistician at DuPont. His regression equations gave absurd coefficients when inputs were related to each other. In 1962 he proposed adding a constant along the diagonal of the matrix. With Robert Kennard he published **ridge regression** in 1970. The name goes back to Hoerl's earlier drawings of ridge-shaped surfaces. Their point was provocative at the time: a slightly biased estimate can be better than an unbiased one.

**Neural networks.** In the late 1980s networks had more weights than anyone could justify. Letting them decay was a simple trick. In 1991 Anders Krogh and John Hertz explained in a short, much cited paper why it helps: it removes the parts of the weights that the data say nothing about, and it dampens the effect of noise.

**One idea.** The same formula was found for ore, for chemistry and for artificial neurons. The Bayesian reading adds a fourth view. When something is discovered so often, it is usually fundamental.

**Sources**

- Tikhonov, A. N. (1963). Solution of incorrectly formulated problems and the regularization method. *Soviet Mathematics Doklady*, 4.
- Hoerl, A. E., & Kennard, R. W. (1970). Ridge regression: Biased estimation for nonorthogonal problems. *Technometrics*, 12.
- Krogh, A., & Hertz, J. A. (1992). A simple weight decay can improve generalization. *NeurIPS*, 4.

---

← [Bayes' rule and priors](62-bayes-rule-and-priors.md) · [All lessons](../README.md) · [Dropout](64-dropout.md) →
