# 69. Inductive bias

> Where the data are silent, the method speaks.

**The story behind it:** [The chicken that trusted the farmer](../history/69-inductive-bias.md)

## Intuition

Continue the sequence 2, 4, 6. You say 8. Why not 100? The data allow it. You prefer the simple rule. This preference, which does not come from the data, is your **inductive bias**.

Every method has one, and without one learning would be impossible: infinitely many curves pass through any set of points. Logistic regression believes in flat borders, networks in smooth transitions, trees in steps along the axes. Where there are data all three may agree. In the gaps they show their character.

![Inductive bias: Where there is no data, the models guess in their own way: the network with a smooth slope, boosting with stairs.](../images/69-inductive-bias.png)

*What to see: Where there is no data, the models guess in their own way: the network with a smooth slope, boosting with stairs.*

## The maths

Learning means choosing a function:

$$\hat f=\arg\min_{f\in\mathcal F}\ \frac1n\sum_i\ell\left(y_i,f(\mathbf x_i)\right)$$

The bias sits in three places: the **family** $\mathcal F$, the **penalty** that may be added, and the **search** (where it starts and when it stops).

**No free lunch.** Averaged over all conceivable problems no method beats any other. A method wins only if its bias suits the world it is used in.

**Smooth against steps.** A continuous network can imitate a jump of height 1 only over some width $w$, with a slope of about $1/w$. A tree makes the jump exactly, at one threshold. In return a tree needs a whole staircase for a slanted line.

## Worked example

Border $x_1+x_2=1$. Logistic regression needs one line. A tree with $J-1$ cuts builds a staircase, and its error shrinks only slowly with more steps. For the border "light above 13.1" it is the tree that needs just one cut.

## In our project

For oranges there are no readings between about 12.3 and 13.9 lux. There the MLP draws an S-curve and boosting a staircase, averaged over ten seeds. The data cannot say who is right. Our labels consist of cut-offs, so the bias of the trees fits better. This explains boosting's small lead.

## Common trap

Hearing "bias" as something bad. Here it does not mean unfair or wrong. It is the necessary assumption that makes learning possible.

## Check yourself

You predict house prices from the number of rooms. Which bias would you like the model to have?
<details><summary>Answer</summary>

For example "more rooms never lower the price", if all else is equal. Such a rule can be built in as a *monotonic constraint*.
</details>

---

← [Random search](68-random-search.md) · [All lessons](../README.md) · [Accuracy and error rate](70-accuracy-and-error-rate.md) →
