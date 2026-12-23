# The algorithm that was invented again and again

**The maths behind it:** [Backpropagation](../lessons/43-backpropagation.md)

**Rockets.** Around 1960 engineers wanted to steer rockets along the best path. Henry Kelley and Arthur Bryson worked out how a change at an early time affects the end result, by calculating backwards. It is a direct ancestor of today's method.

**Rounding errors.** In 1970 the Finnish student Seppo Linnainmaa described, in his master's thesis, how to compute the effect of all rounding errors in a long calculation in one backward sweep. This is the modern algorithm, known as *reverse mode automatic differentiation*. There was no neural network in it.

**Networks.** Paul Werbos described ideas in this direction in his Harvard thesis of 1974 and applied them to networks in print in 1982. Hardly anyone noticed.

**The breakthrough.** In 1986 David Rumelhart, Geoffrey Hinton and Ronald Williams published a four-page paper in *Nature*. They showed that hidden layers learn *meaningful* internal features on their own. That made the method famous. Hinton has said that the basic idea was Rumelhart's.

**The argument.** Who invented it? Jürgen Schmidhuber has insisted for years that Linnainmaa and others deserve the credit. A fair summary: the mathematics is older, and the 1986 paper showed what it is good for.

**And the brain?** Real nerve cells have no known way to send exact errors backwards through the same connections. How the brain solves the problem is still open.

**Sources**

- Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning representations by back-propagating errors. *Nature*, 323, 533–536.
- Linnainmaa, S. (1970). Master's thesis, University of Helsinki (in Finnish).
- Schmidhuber, J. (2022). Annotated history of modern AI and deep learning. arXiv:2212.11279.

---

← [The ReLU activation](42-relu.md) · [All lessons](../README.md) · [Gradient descent, batches and the learning rate](44-gradient-descent.md) →
