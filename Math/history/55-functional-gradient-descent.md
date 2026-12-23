# Two views of the same machine

**The maths behind it:** [Gradient descent in function space](../lessons/55-functional-gradient-descent.md)

**A success without an explanation.** AdaBoost, published by Yoav Freund and Robert Schapire in 1997, gave more weight to difficult examples and won almost every comparison. Leo Breiman called it the best off-the-shelf classifier in the world. But why did it work so well?

**Breiman's hint.** In 1997 and 1998 Breiman noticed that boosting can be seen as an *optimization* that walks downhill in a loss. No weights of a formula are optimized, but the function as a whole.

**Statisticians look closer.** In 2000 Jerome Friedman, Trevor Hastie and Robert Tibshirani showed that AdaBoost fits an additive model for an exponential loss, step by step. Llew Mason and colleagues described the same idea as gradient descent in function space at about the same time.

**The general recipe.** In 2001 Friedman published *Greedy function approximation: a gradient boosting machine*. Choose any loss, calculate the slopes, fit a tree, take a small step. Suddenly boosting worked for regression, ranking and counting as well.

**An old idea in new clothes.** Mathematicians had studied optimization over functions since the 18th century. The *calculus of variations* asks which curve is best, for example along which a ball rolls down fastest. Johann Bernoulli posed that question in 1696 as a public challenge. Boosting asks it again, with trees.

**Sources**

- Friedman, J. H. (2001). Greedy function approximation: a gradient boosting machine. *Annals of Statistics*, 29.
- Friedman, J., Hastie, T., & Tibshirani, R. (2000). Additive logistic regression: a statistical view of boosting. *Annals of Statistics*, 28.
- Mason, L., et al. (1999). Boosting algorithms as gradient descent. *NeurIPS*.

---

← [Gradient boosting](54-gradient-boosting.md) · [All lessons](../README.md) · [Leaf values and split gain](56-leaf-values-and-split-gain.md) →
