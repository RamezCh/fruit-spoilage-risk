# The laziest good idea in machine learning

**The maths behind it:** [Early stopping](../lessons/65-early-stopping.md)

**A lazy trick.** When networks came back in the late 1980s, training took days. People noticed that results on new data often got worse if one waited too long. So they stopped. In 1990 Nelson Morgan and Hervé Bourlard described this for speech recognition: check on separate data during training and stop when it gets worse. It cost nothing and worked. It also felt like cheating: one was *supposed* to minimize the error.

**But when?** Textbook curves have one clean valley. Real ones have dozens of small ones. In 1998 Lutz Prechelt from Karlsruhe compared stopping rules in 1,296 training runs. Waiting longer improved results by about 4 % on average, but took about four times as long. The title of his chapter was the obvious question: *Early Stopping, But When?*

**Older roots.** In 1951 Louis Landweber used a simple iteration for unstable equations. Later mathematicians understood that stopping such an iteration in time has the same effect as Tikhonov's penalty, see [Weight decay and the L2 penalty](../lessons/63-weight-decay.md). In 1995 Christopher Bishop showed the connection for neural networks.

**A second life.** In boosting the question is the same: how many trees? In 2005 Tong Zhang and Bin Yu proved that boosting with early stopping reaches the right answer as data grow.

**The view today.** Early stopping is the best-known example of *implicit* regularization: the model is simple not because we punish complexity, but because we did not walk all the way.

**Sources**

- Prechelt, L. (1998). Early stopping – but when? In *Neural Networks: Tricks of the Trade*. Springer, 55–69.
- Morgan, N., & Bourlard, H. (1990). Generalization and parameter estimation in feedforward nets. *NeurIPS*, 2.
- Zhang, T., & Yu, B. (2005). Boosting with early stopping: Convergence and consistency. *Annals of Statistics*, 33.

---

← [Dropout](64-dropout.md) · [All lessons](../README.md) · [Label noise](66-label-noise.md) →
