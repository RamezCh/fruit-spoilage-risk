# A bet about weak students

**The maths behind it:** [Gradient boosting](../lessons/54-gradient-boosting.md)

**The question.** In 1988 Michael Kearns, then a student at Harvard, asked in an unpublished class paper: suppose you have a learner that is only a little better than guessing. Can it always be turned into an excellent one? With Leslie Valiant he worked on the problem. Many expected the answer to be no.

**The answer.** In 1990 Robert Schapire proved: yes. Weak and strong learnability are the same. The construction was theoretical and clumsy. Yoav Freund found a simpler one, and together they created **AdaBoost** in 1995. It gives more weight to the examples that were wrong. They received the Gödel Prize for it in 2003.

**The riddle.** AdaBoost behaved strangely. It kept improving on new data even after its training error had reached zero. That contradicted what everybody knew about overfitting. Leo Breiman called it, with trees, the best off-the-shelf classifier in the world, and at the same time worried that nobody understood why.

**The explanation.** Breiman saw that boosting can be read as an optimization method. Jerome Friedman worked this out in a paper written in 1999 and published in 2001: boosting is gradient descent in the space of functions. Now one could choose any loss. Friedman was in his sixties at the time.

**The success.** XGBoost, LightGBM and CatBoost made it fast. On tables of ordinary data such methods are still hard to beat, also for neural networks.

**Sources**

- Schapire, R. E. (1990). The strength of weak learnability. *Machine Learning*, 5.
- Freund, Y., & Schapire, R. E. (1997). A decision-theoretic generalization of on-line learning and an application to boosting. *Journal of Computer and System Sciences*, 55.
- Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine. *Annals of Statistics*, 29, 1189–1232.

---

← [Taylor approximation and Newton's method](53-taylor-and-newton.md) · [All lessons](../README.md) · [Gradient descent in function space](55-functional-gradient-descent.md) →
