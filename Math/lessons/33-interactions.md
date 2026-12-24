# 33. Interactions

> Sometimes the effect of one thing depends on another thing.

**The story behind it:** [Potatoes, tea and a book that stopped a field](../history/33-interactions.md)

## Intuition

Is salt good? In soup, yes. In coffee, no. The question has no answer without the dish. When the effect of one input depends on the value of another, the two **interact**.

A simple sign is lines that are not parallel. Draw the share of Bad against CO₂, one line per fruit. For bananas it falls, for pineapples it rises. Averaged over fruits, the line is nearly flat, and you would wrongly conclude that CO₂ does not matter.

![Interactions: The effect of CO₂ depends on the fruit, so the two lines are not parallel. In the XOR pattern one straight line can never separate the colours.](../images/33-interactions.png)

*What to see: The effect of CO₂ depends on the fruit, so the two lines are not parallel. In the XOR pattern one straight line can never separate the colours.*

## The maths

Without interaction, on the scale of the score $z$:

$$z=b+w_1x_1+w_2x_2$$

The effect of $x_1$ is always $w_1$. With interaction:

$$z=b+w_1x_1+w_2x_2+w_{12}x_1x_2$$

Now the effect of $x_1$ is $w_1+w_{12}x_2$: it depends on $x_2$ and can even change its sign.

The extreme case is **XOR**: Bad if exactly one of two conditions holds. Each input alone is useless, both together decide everything. No straight line can separate it.

## Worked example

Effect of CO₂ for bananas: $w_1=-2$. For pineapples (switch $x_2=1$) with $w_{12}=5$: $-2+5=+3$. Same input, opposite direction.

## In our project

Plain logistic regression has no product terms. It stops at 92 % and makes most of its mistakes on bananas (32.5 % wrong) and pineapples (11.1 %). With the 16 products of fruit and sensor as extra inputs it reaches 99.0 % (Sections 3.2 and 4.2 of the notebook). The MLP builds interactions with its hidden layers. A tree with $J$ leaves has $J-1$ splits and can combine up to $J-1$ inputs. That fits our finding that 3-leaf trees were usually too weak.

## Common trap

Judging features one at a time and deleting the "useless" ones. In XOR you would delete both and lose everything.

## Check yourself

Could logistic regression solve XOR with one extra input?
<details><summary>Answer</summary>

Yes. Add the product $x_1x_2$ as an input. In the enlarged space a flat border is enough.
</details>

---

← [Duplicates and data leakage](32-data-leakage.md) · [All lessons](../README.md) · [Odds, logit and sigmoid](34-sigmoid-and-logit.md) →
