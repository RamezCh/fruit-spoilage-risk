# ImageNet before the coffee break

**The lesson:** [Tuning the learning rate](../lessons/23-learning-rate-tuning.md)

**The most important number.** In 2012 Yoshua Bengio wrote in his practical recommendations that the learning rate is often the single most important hyperparameter, and that one should tune it if there is time for only one.

**A test run.** In 2015 Leslie Smith at the US Naval Research Laboratory proposed a simple procedure: let the rate grow steadily during a short run and watch the loss. Where it falls fastest, the good values lie. The *learning rate range test* became popular through the fast.ai course by Jeremy Howard.

**One hour.** In 2017 Priya Goyal and colleagues at Facebook trained a network on ImageNet in one hour instead of days, on 256 graphics cards with batches of 8,192 pictures. Two tricks made it possible: if the batch grows by a factor, the rate grows by the same factor. And at the beginning it must be **warmed up** slowly, because otherwise the untrained network flies apart. A race began. A little later others reported 15 minutes and then less.

**Still craft.** Today's language models almost always start with a warm-up and end with a slow decay. Whoever trains something large for a few million euros first tests the rate on small models and extrapolates.

**Sources**

- Bengio, Y. (2012). Practical recommendations for gradient-based training of deep architectures. In *Neural Networks: Tricks of the Trade*. Springer.
- Goyal, P., et al. (2017). Accurate, large minibatch SGD: training ImageNet in 1 hour. arXiv:1706.02677.
- Smith, L. N. (2017). Cyclical learning rates for training neural networks. *WACV*.

---

← [Automatic differentiation](22-automatic-differentiation.md) · [All lessons](../README.md) · [Choosing an optimizer](24-choosing-an-optimizer.md) →
