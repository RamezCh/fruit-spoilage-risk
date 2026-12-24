# 99.6 percent sure that this static is a cheetah

**The lesson:** [Overconfidence](../lessons/34-overconfidence.md)

**Pictures from evolution.** In 2015 Anh Nguyen, Jason Yosinski and Jeff Clune let a program breed images that an image network finds particularly convincing. Some of the winners looked to humans like television static or abstract patterns. The network said: cheetah, armadillo, guitar, with a certainty of 99.6 % and more.

**Why?** A network divides the *entire* space of possible pictures among its classes, including places where there has never been a photograph. Far away from the border it is sure, no matter whether there is anything there.

**People do it too.** In 1977 Baruch Fischhoff, Paul Slovic and Sarah Lichtenstein asked people general knowledge questions and for the odds that they were right. Where they were practically certain, they were wrong far more often than they believed.

**Proof of a habit.** In 2019 Matthias Hein, Maksym Andriushchenko and Julian Bitterwolf from Tübingen and Saarbrücken proved for ReLU networks: if you go far enough away from the data, the certainty almost always approaches 100 %. The networks we use have it built in. "Very sure" is no proof of knowledge.

**Sources**

- Fischhoff, B., Slovic, P., & Lichtenstein, S. (1977). Knowing with certainty: the appropriateness of extreme confidence. *Journal of Experimental Psychology: Human Perception and Performance*, 3.
- Hein, M., Andriushchenko, M., & Bitterwolf, J. (2019). Why ReLU networks yield high-confidence predictions far away from the training data. *CVPR*.
- Nguyen, A., Yosinski, J., & Clune, J. (2015). Deep neural networks are easily fooled. *CVPR*.

---

← [The regularization toolbox](33-regularization-toolbox.md) · [All lessons](../README.md) · [A stress test with wrong labels](35-stress-test-with-noise.md) →
