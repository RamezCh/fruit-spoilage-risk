# 39. Choosing a metric

> First ask what a mistake costs. Then choose the number.

**The story behind it:** [When a measure becomes a target](../history/39-choosing-metrics.md)  
**The maths behind it:** [Accuracy and error rate](../../Math/lessons/70-accuracy-and-error-rate.md) · [Confusion matrix, precision, recall and F1](../../Math/lessons/72-confusion-matrix-and-f1.md) · [ROC curve and AUC](../../Math/lessons/74-roc-and-auc.md) · [Brier score](../../Math/lessons/75-brier-score.md) · [Log loss (binary cross-entropy)](../../Math/lessons/37-log-loss.md)

## Intuition

A school that only counts attendance gets full classrooms. Whether anybody learns anything is another matter. You get what you measure.

![Choosing a metric: Boosting wins five metrics and the network one. Whoever reports only one can tell either story.](../images/39-choosing-metrics.png)

*What to see: Boosting wins five metrics and the network one. Whoever reports only one can tell either story.*

## How it works

| Question | Metric |
|---|---|
| How often is it right? | accuracy |
| How many risky rows do we find? | recall |
| How often is an alarm justified? | precision |
| Both together, one number | F1 |
| Does it rank risky above safe? | ROC-AUC |
| Are the probabilities good? | log loss, Brier score |
| Do the percentages mean what they say? | calibration, ECE |

Choose **one** metric for decisions, *before* seeing the results. Report the others as well.

## In our project

We chose **log loss** for tuning. Reason: a warning system should give a probability, and accuracy was bound to be close to 100 % for all good settings. It would have been too coarse to choose between them.

The metrics did not always agree. On the 400 rows boosting had the better accuracy and the network the better log loss. On the 3,115 rows boosting was ahead in accuracy, F1, log loss, Brier and ECE, and the network by a hair in AUC (0.9994 against 0.9992). Whoever only reports the metric in which their method wins tells half the story.

## Common trap

Choosing the metric after the results.

## Check yourself

A model looks for a rare dangerous disease. Which metric matters most?
<details><summary>Answer</summary>

Recall, since a missed patient is the worst mistake. Together with precision, because otherwise "everybody is ill" would win.
</details>

---

← [How much data is enough?](38-how-much-data.md) · [All lessons](../README.md) · [Error analysis](40-error-analysis.md) →
