# A method Newton would hardly recognise

**The maths behind it:** [Taylor approximation and Newton's method](../lessons/53-taylor-and-newton.md)

**What Newton did.** Around 1669 Isaac Newton solved the equation $x^3-2x-5=0$ by improving a guess step by step. He used no derivatives and wrote out new polynomials each time. The method first appeared in print in a book by John Wallis in 1685.

**What Raphson did.** In 1690 Joseph Raphson gave a much simpler version that repeats one formula. That is closer to what we teach, so the name *Newton–Raphson* is fair. Hardly anything is known about his life, not even the exact dates.

**What Simpson did.** In 1740 Thomas Simpson, a self-taught weaver who became a mathematician, wrote it with derivatives, applied it to several equations at once, and pointed out that it also finds maxima and minima. The modern form is largely his.

**Taylor.** Brook Taylor published his series in 1715. James Gregory in Scotland had known such expansions since 1671, and Madhava of Sangamagrama in Kerala, India, had found the series for sine and cosine around 1400, more than two centuries earlier. Lagrange later called Taylor's theorem the foundation of calculus.

**In machine learning.** In 2000 Jerome Friedman, Trevor Hastie and Robert Tibshirani used Newton steps for boosting. XGBoost (2016) turned them into the standard tool of data competitions.

**Sources**

- Ypma, T. J. (1995). Historical development of the Newton–Raphson method. *SIAM Review*, 37.
- Friedman, J., Hastie, T., & Tibshirani, R. (2000). Additive logistic regression: a statistical view of boosting. *Annals of Statistics*, 28.
- Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. *KDD*.

---

← [Gini impurity](52-gini-impurity.md) · [All lessons](../README.md) · [Gradient boosting](54-gradient-boosting.md) →
