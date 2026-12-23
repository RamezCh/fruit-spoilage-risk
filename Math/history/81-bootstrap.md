# The method with the wrong name and the right idea

**The maths behind it:** [Bootstrap and confidence intervals](../lessons/81-bootstrap.md)

**The knife.** In 1949 Maurice Quenouille had the idea of leaving out one observation at a time to see how the result changes. John Tukey developed it further and called it the *jackknife*: a rough tool that is always at hand.

**The question.** In the 1970s Bradley Efron at Stanford wanted to understand *why* the jackknife works, and when it fails. He found that it is an approximation to something simpler, which needs more computing: draw again from the data. In 1979 he published *Bootstrap Methods: Another Look at the Jackknife*.

**The name.** In the acknowledgements Efron thanked friends for more colourful suggestions: Swiss Army Knife, Meat Axe, Swan-Dive, Jack-Rabbit. His favourite was the *Shotgun*, which, freely after Tukey, can blow the head off any problem if the statistician can stand the resulting mess.

**The bootstraps.** The word refers to pulling oneself up by one's own bootstraps. Efron and Tibshirani later connected it with the stories of Baron Munchausen. In the German original the baron pulls himself out of a swamp by his own *hair*.

**The timing.** The method needs thousands of repetitions. Twenty years earlier it would have been a curiosity. With cheap computers it replaced whole books of formulas.

**Confidence intervals** themselves are older. Jerzy Neyman introduced them in 1937. Their meaning is often misunderstood: the *procedure* catches the truth in 95 % of cases. It does not say that this one interval contains it with 95 % probability.

**Sources**

- Efron, B. (1979). Bootstrap methods: Another look at the jackknife. *Annals of Statistics*, 7, 1–26.
- Efron, B., & Tibshirani, R. J. (1993). *An Introduction to the Bootstrap*. Chapman & Hall.
- Neyman, J. (1937). Outline of a theory of statistical estimation. *Philosophical Transactions of the Royal Society A*, 236.

---

← [Confidence intervals](80-confidence-intervals.md) · [All lessons](../README.md) · [Paired comparison](82-paired-comparison.md) →
