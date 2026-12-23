# Honest weathermen, overconfident doctors, overconfident networks

**The maths behind it:** [Calibration and ECE](../lessons/76-calibration.md)

**The best and the worst.** In 1977 Allan Murphy and Robert Winkler showed that American weather forecasters were almost perfectly calibrated. When they said 70 %, it rained on about 70 % of the days. In a study of 1981 doctors who gave high probabilities for pneumonia were right far less often than they thought. The difference is feedback: the weather answers the next day.

**Everyone is overconfident.** From the 1970s on psychologists such as Baruch Fischhoff, Sarah Lichtenstein and Paul Slovic asked people quiz questions together with their certainty. Of the answers that people were "100 % sure" about, a considerable part was wrong.

**Machines.** In 1999 John Platt wanted probabilities from support vector machines, which only give scores. He put a sigmoid behind them. In 2005 Alexandru Niculescu-Mizil and Rich Caruana compared many methods. Neural networks came out as well calibrated, boosted trees of that time did not.

**The turn.** In 2017 Chuan Guo, Geoff Pleiss, Yu Sun and Kilian Weinberger found the opposite for modern deep networks: more accurate than ever, and far too sure of themselves. Dividing the score by one number was enough to repair most of it. The ECE they used had been proposed by Mahdi Pakdaman Naeini and colleagues in 2015.

**Why it matters.** A car that is 60 % sure should brake. A car that wrongly thinks it is 99 % sure will not.

**Sources**

- Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). On calibration of modern neural networks. *ICML*, 1321–1330.
- Murphy, A. H., & Winkler, R. L. (1977). Reliability of subjective probability forecasts of precipitation and temperature. *JRSS C*, 26.
- Platt, J. (1999). Probabilistic outputs for support vector machines. In *Advances in Large Margin Classifiers*. MIT Press.

---

← [Brier score](75-brier-score.md) · [All lessons](../README.md) · [Temperature scaling](77-temperature-scaling.md) →
