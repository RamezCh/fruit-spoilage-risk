# 50. Shortcut learning

> The model finds the easiest clue that works, not the one you had in mind.

**The story behind it:** [The horse that could read faces](../history/50-shortcut-learning.md)  
**The maths behind it:** [Correlation: Pearson and Spearman](../../Math/lessons/06-correlation.md)

## Intuition

A child is supposed to learn to tell dogs from cats. In the picture book all dogs are outside and all cats on the sofa. The child learns: *grass means dog*. In the book it makes no mistake.

A model has no idea what you **meant**. It takes every clue that lowers the loss.

![Shortcut learning: Grass is a perfect clue until a cat walks onto it. Our tomatoes lie on paths, as if they came from a few recording sessions.](../images/50-shortcut-learning.png)

*What to see: Grass is a perfect clue until a cat walks onto it. Our tomatoes lie on paths, as if they came from a few recording sessions.*

## How it works

Shortcuts arise when something accidental in the data is connected with the label: background, time of day, device, person. The score on a random test set is high because the shortcut works there too.

How to find them:
1. Ask what the model uses, see [Explaining a model](46-explaining-models.md).
2. Test on data in which the shortcut is missing.
3. Try whether a model gets along with *only* the suspicious clue.

## In our project

Light is suspicious. That light decides about spoilage alone is biologically unlikely. Possible explanation: the recordings come from a few sessions, each with its own lamp and its own label. Then light would not be a cause but a **signature of the session**.

Two observations fit. The tomato points lie on a curved path, like consecutive readings and not like a random cloud. And without light boosting still reaches 95.8 %, so the other sensors carry a part of the signature.

We **cannot prove** it. The file has neither time nor session. The report names it as a limitation.

## Common trap

"It works, so it is right." A shortcut works until the surroundings change.

## Check yourself

A model recognises skin cancer in photos. In the pictures with cancer there is often a ruler. What do you do?
<details><summary>Answer</summary>

Test on pictures without a ruler or with a covered one, and collect training pictures in which rulers occur equally often in both groups.
</details>

---

← [Distribution shift](49-distribution-shift.md) · [All lessons](../README.md) · [Reproducibility](51-reproducibility.md) →
