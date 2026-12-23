# How to make forecasters honest

**The maths behind it:** [Proper scoring rules](../lessons/38-proper-scoring-rules.md)

**The meteorologist.** Glenn Brier worked at the US Weather Bureau. In 1950 he proposed a score for forecasts in percent and noted that a forecaster could not improve it by stating anything but his real belief.

**The codebreaker.** In 1952 I. J. Good, who had worked with Alan Turing at Bletchley Park, asked how to pay a consultant so that he gives honest probabilities. His answer was the logarithm. At Bletchley Park Turing and his colleagues had already added up evidence in logarithmic units, which they called *bans*.

**The theory.** John McCarthy, better known for coining the term *artificial intelligence*, published a two-page characterization of all such rules in 1956. Leonard Savage gave the full treatment in 1971. The Italian mathematician Bruno de Finetti used scoring rules to define what a subjective probability is in the first place.

**Exams.** Some teachers let students answer with percentages and mark them with the logarithm. It teaches a lesson: whoever says 100 % and is wrong gets minus infinity.

**Today.** Tilmann Gneiting and Adrian Raftery wrote the standard survey in 2007. Election forecasts, epidemic models and prediction tournaments are judged with proper rules.

**Sources**

- Gneiting, T., & Raftery, A. E. (2007). Strictly proper scoring rules, prediction, and estimation. *JASA*, 102.
- Good, I. J. (1952). Rational decisions. *Journal of the Royal Statistical Society B*, 14.
- McCarthy, J. (1956). Measures of the value of information. *PNAS*, 42.

---

← [Log loss (binary cross-entropy)](37-log-loss.md) · [All lessons](../README.md) · [Logistic regression](39-logistic-regression.md) →
