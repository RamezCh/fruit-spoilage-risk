# 10. Data cleaning

> Repair what is clearly wrong, and write down every repair.

**The story behind it:** [A spacecraft lost to a unit](../history/10-data-cleaning.md)

## Intuition

You inherit a kitchen with two jars, one labelled *Sugar* and one *SUGAR*. A person knows that it is the same. A computer counts two different things.

Cleaning means removing differences that carry no meaning, without removing differences that do.

![Data cleaning: A spelling difference would have created a third class. Each cleaning step is counted.](../images/10-data-cleaning.png)

*What to see: A spelling difference would have created a third class. Each cleaning step is counted.*

## How it works

- **Spelling:** `Bad` and `BAD`.
- **Names and units:** is it lux or something else?
- **Missing values:** real gaps or codes like −999?
- **Impossible values:** 140 % humidity.
- **Copies:** see [Duplicate rows](11-duplicate-rows.md).

Three rules: never change the original file, do every step in code, and count how many rows each step touches.

## In our project

```python
df["spoilage_risk"] = (df["label"].str.strip().str.lower() == "bad").astype(int)
clean = df.drop_duplicates()
```

- 711 of 10,995 rows said `BAD` and 4,617 said `Bad`. Without the repair we would have had **three** classes.
- The headers `Light (Fux)` and `CO2 (pmm)` are typing errors for lux and ppm.
- No missing values.
- A CO₂ value of 20 ppm is physically doubtful, since outdoor air has more than 400. We **kept** it, because we cannot know the right value, and trees and scaling can live with it.

## When not to clean

An unusual value is not automatically an error. The bright tomatoes above 90 lux look like outliers and are a genuine group.

## Common trap

Silently deleting "outliers" until the result looks nice. Every deletion needs a reason that has nothing to do with the result.

## Check yourself

Why should the raw file stay unchanged?
<details><summary>Answer</summary>

So that others can repeat every step, and you can correct a wrong decision later.
</details>

---

← [Exploratory data analysis](09-exploratory-data-analysis.md) · [All lessons](../README.md) · [Duplicate rows](11-duplicate-rows.md) →
