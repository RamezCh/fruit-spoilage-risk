# 60. Risk and generalization

> We want to be good on all future rows, but we can only measure the rows we have.

**The story behind it:** [What can be learned at all?](../history/60-risk-and-generalization.md)

## Intuition

A chef wants to please all future guests. She only knows the opinion of tonight's guests. If she adapts the menu perfectly to these thirty people, the next evening may be a disaster.

The loss over all possible rows is called the **risk**. We can never see it. The average loss over our rows is the **empirical risk**. Learning means making the second small in the hope that the first becomes small too. The picture shows the gap between them for our models.

![Risk and generalization: The shaded area is what the training loss hides. For the final settings the gap is much smaller, and logistic regression has almost none.](../images/60-risk-and-generalization.png)

*What to see: The shaded area is what the training loss hides. For the final settings the gap is much smaller, and logistic regression has almost none.*

## The maths

$$R(f)=E\left[\ell(y,f(\mathbf x))\right],\qquad\hat R(f)=\frac1n\sum_{i=1}^n\ell(y_i,f(\mathbf x_i))$$

For a **fixed** $f$ the empirical risk is unbiased: $E[\hat R(f)]=R(f)$. But training *chooses* $\hat f$ because $\hat R$ is small on these rows. From then on it is too optimistic. The difference

$$R(\hat f)-\hat R(\hat f)$$

is the **generalization gap**. On rows that played no part in training or choosing, $\hat f$ is fixed again and the estimate is honest.

If one tries $K$ fixed models, Hoeffding's inequality limits how far the error rate of any of them can deviate: with probability $1-\delta$ by at most $\sqrt{\log(2K/\delta)/(2n)}$.

## Worked example

$n=400$ test rows, one model, $\delta=0.05$: $\sqrt{\log40/800}=0.068$. With $n=3115$: 0.024. For 24 models on 400 rows: 0.093. The bound holds for every distribution and is therefore very careful.

## In our project

An unregularized network reaches a training loss of about 0.00001 and a validation loss of 0.058: a gap factor of thousands. That is why every number in the final tables comes from locked rows. And the risk refers to **the same source**. For another storage room or another season our test says nothing.

## Common trap

"The model generalizes" is not a property of the model alone. It is a statement about a model *and* a source of data.

## Check yourself

Why may the test set be used only once?
<details><summary>Answer</summary>

As soon as you choose something because of the test result, the model depends on these rows, and the estimate becomes too optimistic.
</details>

---

← [Averaging models and random features](59-averaging-and-feature-subsampling.md) · [All lessons](../README.md) · [Overfitting, bias and variance](61-bias-and-variance.md) →
