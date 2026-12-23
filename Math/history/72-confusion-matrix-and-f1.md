# Search engines before the search engine

**The maths behind it:** [Confusion matrix, precision, recall and F1](../lessons/72-confusion-matrix-and-f1.md)

**Tornadoes.** In 1884 John Finley of the US Army reported that his tornado forecasts were 96.6 % correct. Critics pointed out that "never a tornado" would have been right 98.2 % of the time. The *Finley affair* produced a whole series of better measures within a few years. It is still the best example for the trap of accuracy.

**Libraries.** In the 1950s libraries drowned in scientific reports. In 1955 Allen Kent and colleagues defined two numbers for searching literature that we now call recall and precision. In Cranfield, England, Cyril Cleverdon tested indexing systems by hand with fixed questions and known answers. It was the ancestor of all later search competitions. He found that the two numbers usually pull against each other.

**One number.** In his 1979 book Keith van Rijsbergen combined them in an *effectiveness* measure called $E$.

**Why F?** At a conference on understanding messages in 1992 a version of it was used, namely one minus $E$. The letter F seems to have been taken from another function in van Rijsbergen's book, more or less by accident. It stands for nothing.

**Criticism.** David Hand and Peter Christen have argued that the harmonic mean has little theoretical justification and hides a strange assumption: the weight given to precision and recall depends on the classifier itself. Use F1, but do not worship it.

**Sources**

- Van Rijsbergen, C. J. (1979). *Information Retrieval*, 2nd ed. Butterworths.
- Christen, P., Hand, D. J., & Kirielle, N. (2023). A review of the F-measure. *ACM Computing Surveys*, 56.
- Murphy, A. H. (1996). The Finley affair. *Weather and Forecasting*, 11.

---

← [Decision threshold and costs](71-decision-threshold.md) · [All lessons](../README.md) · [The harmonic mean](73-harmonic-mean.md) →
