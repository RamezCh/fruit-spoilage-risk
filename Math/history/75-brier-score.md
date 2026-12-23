# The weatherman who wanted honest forecasts

**The maths behind it:** [Brier score](../lessons/75-brier-score.md)

**The problem.** After the Second World War the American weather service wanted to give probabilities instead of yes or no. But how do you judge "30 % rain"? If it rains, was the forecast wrong? And how do you prevent a forecaster from *hedging*, saying something other than he believes because it looks better in the statistics?

**The paper.** In 1950 Glenn Brier, a meteorologist and statistician at the US Weather Bureau, answered on fewer than three pages. *Verification of forecasts expressed in terms of probability* proposes the mean squared difference. He pointed out that the best strategy under this score is to say what you really believe. His original version adds over all categories, so for yes/no events it is twice the value we use today.

**Umbrellas.** In 1965 the American weather service began to give the public the probability of rain nationwide. Weather forecasters became the best calibrated professionals we know: a prediction is checked the very next day.

**Splitting the score.** In 1973 Allan Murphy showed that it can be divided into three parts: how honest the probabilities are, how well the forecasts separate the cases, and how uncertain the weather itself is.

**Politics.** Philip Tetlock used the Brier score in tournaments with thousands of forecasts about world events. Most experts were hardly better than simple rules. A few amateurs, the *superforecasters*, were remarkably good.

**Sources**

- Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review*, 78, 1–3.
- Murphy, A. H. (1973). A new vector partition of the probability score. *Journal of Applied Meteorology*, 12.
- Tetlock, P. E., & Gardner, D. (2015). *Superforecasting*. Crown.

---

← [ROC curve and AUC](74-roc-and-auc.md) · [All lessons](../README.md) · [Calibration and ECE](76-calibration.md) →
