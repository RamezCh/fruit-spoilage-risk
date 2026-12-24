# A crowded valley

**The lesson:** [Choosing an optimizer](../lessons/24-choosing-an-optimizer.md)

**Adam conquers the world.** Published at the end of 2014, Adam soon became the default setting almost everywhere, because it works without much tuning.

**Doubts.** In 2017 Ashia Wilson and colleagues published *The marginal value of adaptive gradient methods in machine learning*. In their experiments Adam and its relatives fitted the training data faster but generalized worse than SGD. Many laboratories returned to SGD for image recognition.

**The objection.** In 2019 Dami Choi and colleagues at Google showed that such rankings depend strongly on how carefully the settings are tuned. If you tune everything thoroughly, the more general method is never worse than its special cases. Earlier contradictions were partly contradictions in the search effort.

**Counting.** In 2021 Robin Schmidt, Frank Schneider and Philipp Hennig from Tübingen counted more than a hundred published optimizers and tested fifteen of them in over 50,000 training runs. The title says it all: *Descending through a crowded valley*. No method was best everywhere. Adam remained a solid choice. The search for the right *method* often brought less than the search for the right *settings*.

**Sources**

- Choi, D., et al. (2019). On empirical comparisons of optimizers for deep learning. arXiv:1910.05446.
- Schmidt, R. M., Schneider, F., & Hennig, P. (2021). Descending through a crowded valley: benchmarking deep learning optimizers. *ICML*.
- Wilson, A. C., et al. (2017). The marginal value of adaptive gradient methods in machine learning. *NeurIPS*.

---

← [Tuning the learning rate](23-learning-rate-tuning.md) · [All lessons](../README.md) · [Network size and capacity](25-network-size.md) →
