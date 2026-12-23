# The baseball players and the shocking theorem

**The maths behind it:** [Shrinkage](../lessons/57-shrinkage.md)

**A shocking theorem.** Suppose you want to estimate several unrelated averages: the batting average of a player, the price of tea, the weight of an apple. Surely the best guess for each is its own average? In 1956 Charles Stein proved that for three or more this is *not* the best choice. You do better on the whole by pulling all estimates a bit towards a common point. Willard James and Stein gave a formula in 1961. Many statisticians found it hard to believe.

**Baseball.** In 1975 Bradley Efron and Carl Morris showed it with 18 baseball players. They took the first 45 times each player batted in 1970 and predicted the rest of the season. Pulling everybody towards the mean predicted much better. The best early player was partly good and partly lucky, and shrinking removes some of the luck.

**Ridge and lasso.** In regression the same idea appeared as ridge regression, see [Weight decay and the L2 penalty](../lessons/63-weight-decay.md), and in 1996 as Robert Tibshirani's lasso.

**Boosting.** When Friedman developed gradient boosting he tried multiplying each tree by a small number. The improvement was large, and he admitted in the paper that the reason was not clear to him. A few years later he, Hastie, Tibshirani and colleagues showed that tiny steps trace nearly the same path as the lasso. The trick and the theory had met.

**Sources**

- Stein, C. (1956). Inadmissibility of the usual estimator for the mean of a multivariate normal distribution. *Proc. Third Berkeley Symposium*.
- Efron, B., & Morris, C. (1977). Stein's paradox in statistics. *Scientific American*, 236.
- Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine. *Annals of Statistics*, 29.

---

← [Leaf values and split gain](56-leaf-values-and-split-gain.md) · [All lessons](../README.md) · [Histogram binning](58-histogram-binning.md) →
