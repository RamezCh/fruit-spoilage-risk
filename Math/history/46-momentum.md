# The heavy ball from Moscow

**The maths behind it:** [Momentum](../lessons/46-momentum.md)

**The idea.** In 1964 Boris Polyak, a young mathematician in Moscow, looked at the slow zigzag of gradient descent. He borrowed from physics: a heavy ball rolling with friction. On simple bowls he could prove how much faster it is. The gain is a square root: where the walker needs 100 steps, the ball needs about 10.

**The best possible.** In 1983 Yurii Nesterov, another Moscow mathematician, found a small change: first move with the old speed, *then* look at the slope. For a large class of convex problems he proved that no method that only uses slopes can be faster in general. Many people find the proof correct but mysterious, and papers that try to *explain* it still appear.

**Networks.** Rumelhart, Hinton and Williams used momentum in their 1986 paper on backpropagation. It became a standard ingredient, often without a reference to Polyak.

**The comeback.** In 2013 Ilya Sutskever, James Martens, George Dahl and Geoffrey Hinton showed that deep networks, which many thought could not be trained directly, can be trained with simple SGD if the starting weights and the momentum are chosen well. The title says it all: *On the importance of initialization and momentum in deep learning*.

**Sources**

- Polyak, B. T. (1964). Some methods of speeding up the convergence of iteration methods. *USSR Computational Mathematics and Mathematical Physics*, 4.
- Nesterov, Y. (1983). A method for solving a convex programming problem with convergence rate O(1/k²). *Soviet Mathematics Doklady*, 27.
- Sutskever, I., et al. (2013). On the importance of initialization and momentum in deep learning. *ICML*.

---

← [Mini-batches and epochs](45-mini-batches.md) · [All lessons](../README.md) · [Exponential moving averages](47-moving-averages.md) →
