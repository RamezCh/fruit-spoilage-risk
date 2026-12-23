# Weather, horses and honest experts

**The maths behind it:** [Log loss (binary cross-entropy)](../lessons/37-log-loss.md)

**How do you pay a forecaster?** If you pay for correct yes/no answers, he will exaggerate. In 1950 Glenn Brier, working for the US weather service, proposed a score that rewards honest probabilities, see [Brier score](../lessons/75-brier-score.md). Two years later the mathematician I. J. Good, who had broken codes with Alan Turing at Bletchley Park, suggested the logarithm. During the war Turing and Good had added up evidence in logarithms. Their unit was the *ban*, named after the town of Banbury, where the paper sheets for the work were printed.

**Gambling.** In 1956 John Kelly at Bell Labs asked how much of your money to bet if you have inside information about a horse race. The answer that makes wealth grow fastest uses the same logarithm. A gambler who is certain and wrong loses everything, just as the log loss becomes infinite.

**Uniqueness.** In the following years it was shown that, with more than two outcomes, the logarithmic score is essentially the only proper one that depends solely on the probability given to what really happened.

**Neural networks** used squared error at first. With a sigmoid output this learns slowly when the network is badly wrong, because the curve is flat there. Around 1990 cross-entropy took over. John Bridle and others showed that it makes the outputs behave like probabilities. The flat part cancels, and $p-y$ remains.

**Sources**

- Good, I. J. (1952). Rational decisions. *Journal of the Royal Statistical Society B*, 14.
- Kelly, J. L. (1956). A new interpretation of information rate. *Bell System Technical Journal*, 35.
- Bridle, J. S. (1990). Probabilistic interpretation of feedforward classification network outputs. In *Neurocomputing*. Springer.

---

← [Entropy and KL divergence](36-entropy-and-kl-divergence.md) · [All lessons](../README.md) · [Proper scoring rules](38-proper-scoring-rules.md) →
