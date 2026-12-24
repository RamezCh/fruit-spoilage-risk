# 1. Learning from examples

> Do not write the rules. Show the machine enough cases and let it find the rules.

**The story behind it:** [The computer that beat its programmer](../history/01-learning-from-examples.md)

## Intuition

Try to write down how you recognise a ripe banana. "Yellow, some spots, slightly soft ..." How many spots? How soft? You know it, but you cannot write it as a clean rule.

Classic programming needs the rule: **rules + data → answers**. Machine learning turns this around: **data + answers → rules**. You show many bananas together with the right answer, and the computer adjusts itself until its answers fit.

![Learning from examples: The two rows differ in one thing only: rules and answers have changed places.](../images/01-learning-from-examples.png)

*What to see: The two rows differ in one thing only: rules and answers have changed places.*

## How it works

1. Collect examples with known answers.
2. Choose a family of possible rules (a *model*).
3. Measure how wrong the current rule is (a *loss*).
4. Change the rule so that it becomes less wrong. Repeat.
5. Test it on examples it has never seen.

Step 5 is the important one. Repeating known answers is memory. Being right on **new** cases is learning.

## In our project

Nobody told us when a storage room is `Good` or `Bad`. We only had 8,115 different sensor rows with a label. From 1,600 of them the models found the thresholds themselves, and then labelled 3,115 new rows with 99.3 to 99.6 % accuracy.

## When to use it, and when not

Use it when examples are easy to get and rules are hard to write. Do not use it when the rule is known. If somebody had given us the labelling rule, four lines of `if` would beat every model.

## Common trap

Thinking that the machine "understands" fruit. It finds patterns that connect inputs with labels. If the labels are odd, the patterns are odd too, see [Labels and ground truth](08-ground-truth.md).

## Check yourself

A tax calculator applies fixed tax brackets. Is it machine learning?
<details><summary>Answer</summary>

No. The rules are written by people. Nothing is learned from examples.
</details>

---

[All lessons](../README.md) · [Supervised learning](02-supervised-learning.md) →
