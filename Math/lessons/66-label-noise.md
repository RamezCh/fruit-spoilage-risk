# 66. Label noise

> Teach with some wrong answers and see who learns the rule and who learns the mistakes.

**The story behind it:** [Wrong labels, from noisy channels to ImageNet](../history/66-label-noise.md)

## Intuition

A teacher marks every tenth answer wrongly by accident. A student who looks for the *rule* is hardly disturbed: nine of ten answers still point to it. A student who learns by heart learns the mistakes too.

Our labels follow clean rules, so memorizing does little harm and overfitting stays hidden. By flipping some training labels on purpose we make it visible. The check data stay clean, so we see who found the rule.

![Label noise: Even a perfect learner cannot get below 0.325 on labels with 10 % errors. That is why our training loss lies above the validation loss.](../images/66-label-noise.png)

*What to see: Even a perfect learner cannot get below 0.325 on labels with 10 % errors. That is why our training loss lies above the validation loss.*

## The maths

Flip each label with probability $\varepsilon$. If the true class is 1, the model sees a 1 with probability $1-\varepsilon$. The best it can say is therefore

$$p^{\ast}=1-\varepsilon\quad\text{(true class 1)},\qquad p^{\ast}=\varepsilon\quad\text{(true class 0)}$$

**On clean labels** this costs $-\log(1-\varepsilon)$ per row.

**On noisy labels** it costs the entropy $H(\varepsilon)=-\varepsilon\log\varepsilon-(1-\varepsilon)\log(1-\varepsilon)$, see [Entropy and KL divergence](36-entropy-and-kl-divergence.md).

As long as $\varepsilon\lt0.5$ the larger probability still belongs to the right class. The **decisions** stay correct, only the **confidence** drops.

## Worked example

$\varepsilon=0.1$: clean loss $-\log0.9\approx0.105$, noisy loss $\approx0.325$. So the ideal model has a *higher* loss on its training data than on the validation data.

## In our project

This is precisely what the plot shows: the training curve lies above the validation curve. Early stopping reached 0.119, close to the ideal 0.105. Without regularization accuracy fell to 97.6 %. With dropout, early stopping or weight decay it stayed at 99.2 %. All four together gave the best accuracy (99.3 %) but the worst log loss (0.148): too cautious is not ideal either.

## Common trap

Flipping labels in the validation data as well. Then a perfect model seems to make 10 % mistakes, and you cannot see who learned the rule.

## Check yourself

What is the best prediction if 50 % of the labels are flipped?
<details><summary>Answer</summary>

$p=0.5$ for every row. The labels contain no information any more.
</details>

---

← [Early stopping](65-early-stopping.md) · [All lessons](../README.md) · [Learning curves](67-learning-curves.md) →
