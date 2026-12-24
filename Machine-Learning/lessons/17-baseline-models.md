# 17. Baseline models

> The simplest answer that could work. Everything else has to beat it.

**The story behind it:** [Very simple rules, and a worrying analysis](../history/17-baseline-models.md)  
**The maths behind it:** [Baselines and the class share](../../Math/lessons/40-baselines-and-class-share.md)

## Intuition

Somebody sells you a navigation system for the way to your kitchen. It works perfectly. You still do not need it.

A baseline asks: what do I get **without effort**? Only the part above it is the merit of your model.

![Baseline models: Each step of the ladder shows what the extra effort brings. The largest jump has nothing to do with tuning.](../images/17-baseline-models.png)

*What to see: Each step of the ladder shows what the extra effort brings. The largest jump has nothing to do with tuning.*

## How it works

Build a ladder, from lazy to strong:
1. **Constant:** always the most frequent class.
2. **Simple rule:** one threshold on one feature.
3. **Linear model:** logistic regression.
4. **Strong method with default settings:** boosting out of the box.
5. **Your tuned model.**

Each step shows what the additional effort brings.

## In our project

Accuracy in 5-fold cross-validation:

| Step | Accuracy | Log loss |
|---|---|---|
| Majority class | 56.3 % | 0.685 |
| Logistic regression | 91.6 % | 0.269 |
| Boosting, library defaults | 99.3 % | 0.025 |
| MLP, untuned | 99.4 % | 0.044 |
| Boosting, tuned | 99.5 % | 0.017 |

Two lessons. The jump from 92 to 99 % shows that the problem is **nonlinear**. And tuning brought hardly any accuracy, but better probabilities.

## When a baseline wins

Then be glad. A simple model is easier to explain, faster and more robust. "The complicated model brings nothing" is a result.

## Common trap

A baseline that nobody took seriously: not scaled, not tuned, wrong inputs. Our own logistic regression is an example. With fruit interactions it would have reached 99.0 %, see [Feature engineering](13-feature-engineering.md).

## Check yourself

You forecast tomorrow's temperature. What is a good baseline?
<details><summary>Answer</summary>

"The same as today." It is surprisingly hard to beat.
</details>

---

← [Grouped splits and leakage checks](16-grouped-splits.md) · [All lessons](../README.md) · [Linear models](18-linear-models.md) →
