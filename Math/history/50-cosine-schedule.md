# Cooling metal, falling stairs and warm restarts

**The maths behind it:** [Learning-rate schedules and the cosine](../lessons/50-cosine-schedule.md)

**The blacksmith.** Heat metal and cool it slowly, and it becomes tough. Cool it at once, and it is brittle. The slow way lets the atoms find a good arrangement. In 1983 Scott Kirkpatrick, Daniel Gelatt and Mario Vecchi turned this into an algorithm, *simulated annealing*: allow large random moves at first, fewer later. The word *annealing* is still used for learning rates.

**The theory.** Robbins and Monro had already required shrinking steps in 1951, see the story of [Gradient descent, batches and the learning rate](../lessons/44-gradient-descent.md). Their conditions describe what works in the long run, not what is best for the next 300 epochs.

**Stairs.** In practice people trained until nothing improved, divided the rate by ten, and continued. The loss curves of the 2010s look like staircases: a cliff at every reduction. When to drop was an art.

**The cosine.** In 2016 Ilya Loshchilov and Frank Hutter in Freiburg wanted something else: *warm restarts*. The rate falls along a cosine and then jumps back up, several times. The idea was to get a good model at the end of every cycle. Others found that a single fall without restarts is often enough. So one of the most used schedules today is the simplest piece of a paper that was really about something else.

**Why a cosine?** There is no deep reason. It is smooth, begins and ends gently, and has no extra setting. Several other curves work about as well.

**Sources**

- Loshchilov, I., & Hutter, F. (2017). SGDR: Stochastic gradient descent with warm restarts. *ICLR*.
- Kirkpatrick, S., Gelatt, C. D., & Vecchi, M. P. (1983). Optimization by simulated annealing. *Science*, 220.

---

← [Weight initialization](49-weight-initialization.md) · [All lessons](../README.md) · [Decision trees](51-decision-trees.md) →
