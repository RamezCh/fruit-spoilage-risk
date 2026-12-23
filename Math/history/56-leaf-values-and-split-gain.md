# A competition and a clever formula

**The maths behind it:** [Leaf values and split gain](../lessons/56-leaf-values-and-split-gain.md)

**The Newton step.** Friedman's gradient boosting of 2001 used the slopes to build the tree and improved the leaf values afterwards with a single Newton step. Slope and curvature did not yet have equal rights.

**Second order from the start.** In the *LogitBoost* algorithm of 2000, Friedman, Hastie and Tibshirani had already worked with both. In 2010 Ping Li derived a cut criterion from slope and curvature and showed how to calculate it stably.

**A doctoral student.** Tianqi Chen at the University of Washington wrote a program for his research and called it **XGBoost**. He put the penalty for the leaves directly into the derivation. So leaf value, gain and brake all came from a single parabola. In 2014 it became known through the Higgs Boson competition on Kaggle, where participants had to find traces of the particle in simulated collisions.

**A wave.** In 2015, 17 of 29 winning solutions published on Kaggle's blog used XGBoost, as Chen and Carlos Guestrin reported in their paper of 2016. LightGBM followed from Microsoft in 2017 and CatBoost from Yandex. The histogram method in scikit-learn, which we use, was inspired by LightGBM.

**The core** is school mathematics: the lowest point of $ax^2+bx$ is at $-\frac{b}{2a}$.

**Sources**

- Chen, T., & Guestrin, C. (2016). XGBoost: a scalable tree boosting system. *KDD*.
- Ke, G., et al. (2017). LightGBM: a highly efficient gradient boosting decision tree. *NeurIPS*.
- Li, P. (2010). Robust LogitBoost and adaptive base class LogitBoost. *UAI*.

---

← [Gradient descent in function space](55-functional-gradient-descent.md) · [All lessons](../README.md) · [Shrinkage](57-shrinkage.md) →
