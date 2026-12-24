# 14. Preprocessing pipelines

> Pack all preparation steps and the model into one object, so that nothing can be forgotten or mixed up.

**The story behind it:** [A garden hose, and a summer job](../history/14-preprocessing-pipelines.md)  
**The maths behind it:** [Standardization](../../Math/lessons/28-standardization.md) · [Duplicates and data leakage](../../Math/lessons/32-data-leakage.md)

## Intuition

A coffee machine grinds, doses and brews. You press one button. Nobody can forget the grinding, and nobody brews with yesterday's dose by mistake.

A pipeline does this with data. The steps are fixed in their order, and everything the steps *learn* (means, spreads, categories) is learned from the training data only.

![Preprocessing pipelines: Training rows teach every step. New rows only pass through and teach nothing.](../images/14-preprocessing-pipelines.png)

*What to see: Training rows teach every step. New rows only pass through and teach nothing.*

## How it works

Two verbs must be kept apart:

- **fit:** learn the mean and the spread. *Training data only.*
- **transform:** apply them. All data.

```python
prep = ColumnTransformer([
    ("fruit", OneHotEncoder(), ["fruit"]),
    ("light", make_pipeline(FunctionTransformer(np.log1p), StandardScaler()), ["light_lux"]),
    ("num",   StandardScaler(), ["temp_c", "humidity_pct", "co2_ppm"])])
prep.fit(train)              # learns from train
X_val = prep.transform(val)  # only applies
```

## In our project

The function `prepare(train, *others)` does exactly this. In cross-validation it runs again **in every fold**. So five slightly different means are used, one per fold.

How much would the mistake of fitting on everything have cost? Here hardly anything, since the mean of 1,600 rows barely changes. With 50 rows, or if features are *selected* with the labels, the effect can be large. The clean way costs nothing, so there is no reason to gamble.

## Common trap

`fit_transform` on the test data. The code runs without an error message, and the numbers look normal. The model nevertheless gets inputs on a different scale.

## Check yourself

A new fruit "Mango" arrives that was not in the training data. What should the encoder do?
<details><summary>Answer</summary>

By default scikit-learn raises an error. That is honest: the model knows nothing about mangos. The alternative `handle_unknown="ignore"` gives four zeros, and the model answers anyway. Then you should at least record a warning.
</details>

---

← [Feature engineering](13-feature-engineering.md) · [All lessons](../README.md) · [Splitting the data in practice](15-splitting-in-practice.md) →
