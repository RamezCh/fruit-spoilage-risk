# The network that memorized noise

**The lesson:** [The regularization toolbox](../lessons/33-regularization-toolbox.md)

**An uncomfortable experiment.** At the end of 2016 Chiyuan Zhang, Samy Bengio, Moritz Hardt, Benjamin Recht and Oriol Vinyals took well-known image networks and replaced all labels by **dice rolls**. A dog was now "ship", the next dog "frog". There was nothing to learn. The networks nevertheless reached almost zero training error. They simply learned 50,000 pictures by heart. They could even do it with pictures made of pure noise.

**What follows.** The same network that can memorize everything generalizes well with real labels. So its *size* cannot be the explanation for good behaviour. And if one switched off weight decay and dropout, it became only a little worse. The explicit brakes were useful but not the secret.

**Hidden brakes.** Already in 2014 Behnam Neyshabur, Ryota Tomioka and Nathan Srebro had suspected that the training procedure itself prefers simple solutions. For linear models one can prove it: gradient descent from zero finds, among all perfect solutions, the one with the smallest weights. For deep networks a complete theory is still missing.

**The practical lesson.** Regularization is not only what you switch on in a list of options. The whole procedure has a taste of its own.

**Sources**

- Neyshabur, B., Tomioka, R., & Srebro, N. (2015). In search of the real inductive bias: on the role of implicit regularization in deep learning. *ICLR Workshop*.
- Zhang, C., et al. (2017). Understanding deep learning requires rethinking generalization. *ICLR*.

---

← [Underfitting](32-underfitting.md) · [All lessons](../README.md) · [Overconfidence](34-overconfidence.md) →
