# Two teams, one idea, no contact

**The maths behind it:** [Decision trees](../lessons/51-decision-trees.md)

**Surveys.** In 1963 James Morgan and John Sonquist at the University of Michigan had too many questions in their household surveys. Which combinations matter for income? Their program AID split the sample again and again. Statisticians were sceptical: it found patterns even in random numbers.

**California.** Leo Breiman had left his university position to work as a consultant. He analysed air pollution, ship recognition and much more, and wanted methods that people could understand. With Jerome Friedman, Richard Olshen and Charles Stone he published *Classification and Regression Trees* in 1984. The answer to the sceptics was pruning: grow the tree large, then cut it back with the help of cross-validation.

**Australia.** At the same time Ross Quinlan came from artificial intelligence. In the late 1970s he wanted a computer to learn winning positions in chess endgames from examples. His programs ID3 and later C4.5 chose questions by [entropy](../lessons/36-entropy-and-kl-divergence.md). The two groups solved the same problem in two fields and at first hardly knew of each other.

**Two cultures.** In 2001 Breiman wrote a famous essay. Most statisticians, he said, assume that nature works like their model. A smaller group treats nature as a black box and cares about prediction. He argued for the second. The debate is still going on.

**Sources**

- Breiman, L., Friedman, J. H., Olshen, R. A., & Stone, C. J. (1984). *Classification and Regression Trees*. Wadsworth.
- Quinlan, J. R. (1986). Induction of decision trees. *Machine Learning*, 1.
- Breiman, L. (2001). Statistical modeling: The two cultures. *Statistical Science*, 16.

---

← [Learning-rate schedules and the cosine](50-cosine-schedule.md) · [All lessons](../README.md) · [Gini impurity](52-gini-impurity.md) →
