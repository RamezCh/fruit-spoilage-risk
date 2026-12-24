# 11. Duplicate rows

> A copy in the test set is an exam question the student has already seen.

**The story behind it:** [The same person, twice, in the book of life](../history/11-duplicate-rows.md)  
**The maths behind it:** [Duplicates and data leakage](../../Math/lessons/32-data-leakage.md)

## Intuition

A teacher sets 100 exam questions. 32 of them were in the homework, word for word. The result says little about what the students can do with *new* questions.

Copies do this silently. After a random split many of them end up on both sides.

![Duplicate rows: In the raw file about a third of the test rows had already been seen in training. For this easy rule the score hardly changed, but you only know that afterwards.](../images/11-duplicate-rows.png)

*What to see: In the raw file about a third of the test rows had already been seen in training. For this easy rule the score hardly changed, but you only know that afterwards.*

## How it works

Copies cause two separate problems:
1. **Leakage:** test rows are known from training. The score is too good.
2. **Hidden weights:** a row that appears five times counts five times. It shifts the shares and pulls the model towards itself.

Order matters: **first remove, then split**.

```python
clean = df.drop_duplicates()              # first
dev, test = train_test_split(clean, ...)  # then
```

## In our project

2,880 of 10,995 rows (26 %) were exact copies. They were more often `Bad`, so the share of `Bad` fell from 48.5 to 43.7 %.

*Extra experiment (not in the notebook):* we split the raw file at random, ten times. On average **32 %** of the test rows also stood in the training data. The simplest memorizer, which copies the label of its nearest neighbour, got 99.88 % on the raw data and 99.83 % on the clean data. So for this data set the damage was small, because the rule is learnable anyway. You only know that *after* checking. With noisy labels the same mistake can turn pure chance into 90 %, as [Duplicates and data leakage](../../Math/lessons/32-data-leakage.md) shows.

## Common trap

Near-copies. Two readings one second apart differ in the last digit and are still the same situation. `drop_duplicates` does not find them. See [Grouped splits and leakage checks](16-grouped-splits.md).

## Check yourself

Are identical rows always a mistake?
<details><summary>Answer</summary>

No. Two customers may really have bought the same things. If every row is a separate real event, copies are information about frequency. Then keep them, but keep equal rows on the same side of the split.
</details>

---

← [Data cleaning](10-data-cleaning.md) · [All lessons](../README.md) · [Class balance](12-class-balance.md) →
