# A chain of small fixes, and a mistake in every library

**The maths behind it:** [Adam and AdamW](../lessons/48-adam-and-adamw.md)

**AdaGrad.** In 2011 John Duchi, Elad Hazan and Yoram Singer gave every weight its own step size, dividing by all squared slopes so far. It helped with rare features such as unusual words. But the sum only grows, so learning slowly dies.

**RMSProp.** The repair was to forget the distant past. Geoffrey Hinton presented it in 2012 on a slide of his online course and never published a paper. People cite the lecture slide.

**Adam.** In December 2014 Diederik Kingma and Jimmy Ba combined the idea with momentum and added the correction for the start. The name stands for *adaptive moment estimation*. It has become one of the most cited papers in all of science.

**The flaw in the proof.** In 2018 Sashank Reddi, Satyen Kale and Sanjiv Kumar showed that the published convergence proof has a gap, and built a simple example in which Adam goes to the wrong place. In practice Adam kept working well, and everybody kept using it.

**The flaw in the software.** Ilya Loshchilov and Frank Hutter in Freiburg noticed in 2017 that common libraries offered "weight decay" for Adam that was really an L2 penalty. For SGD the two are the same up to scaling, for Adam they are not. Their fix is one line long. It appeared at ICLR 2019, and AdamW became the standard for training large language models.

**Sources**

- Kingma, D. P., & Ba, J. (2015). Adam: A method for stochastic optimization. *ICLR*.
- Reddi, S. J., Kale, S., & Kumar, S. (2018). On the convergence of Adam and beyond. *ICLR*.
- Loshchilov, I., & Hutter, F. (2019). Decoupled weight decay regularization. *ICLR*.

---

← [Exponential moving averages](47-moving-averages.md) · [All lessons](../README.md) · [Weight initialization](49-weight-initialization.md) →
