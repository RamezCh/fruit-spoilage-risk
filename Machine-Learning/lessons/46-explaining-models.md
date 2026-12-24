# 46. Explaining a model

> Which clues does it use, and would an expert agree?

**The story behind it:** [Asthma saves lives, said the machine](../history/46-explaining-models.md)  
**The maths behind it:** [Permutation importance](../../Math/lessons/84-permutation-importance.md)

## Intuition

A new employee always gives the right answer. You ask why. "Because the form is blue." Now you know that you must not rely on him, although he has not made a mistake so far.

![Explaining a model: Both models rely on light, but only the network relies as much on fruit and temperature. This describes the models and not nature.](../images/46-explaining-models.png)

*What to see: Both models rely on light, but only the network relies as much on fruit and temperature. This describes the models and not nature.*

## How it works

- **Look inside:** small trees and linear models can be read directly.
- **Shake from outside:** shuffle one column and count the additional mistakes. Works with every model.
- **Vary one input:** draw a curve, see [Probing a model](47-probing-a-model.md).
- **Explain one row:** which clues led to *this* decision? (SHAP, LIME)

An explanation describes the **model**, not the world. "Light is important" means: the model uses light. It does not mean that light spoils fruit.

## In our project

Additional error in percentage points after shuffling a column:

| | Fruit | Temp. | Humidity | Light | CO₂ |
|---|---|---|---|---|---|
| MLP | 17.1 | 19.3 | 7.5 | 19.9 | 5.4 |
| Boosting | 6.2 | 8.5 | 9.6 | 22.8 | 4.2 |

Both rely most on light. The network spreads its trust over three clues, boosting concentrates. **Two models with nearly the same accuracy have learned different functions.** If the light sensor fails, they fail in different ways.

For somebody who knows about fruit, light as the main reason is implausible. The explanation thus says something about the *labels*, see [Labels and ground truth](08-ground-truth.md).

## Common trap

Correlated columns. If two columns say the same, shuffling one does little, and both look unimportant.

## Check yourself

A model for loans uses the postcode as its strongest clue. What do you do?
<details><summary>Answer</summary>

Ask what the postcode stands for. It can be a proxy for origin or income. Then the model may discriminate although the sensitive column is not in the table.
</details>

---

← [Speed and size](45-speed-and-size.md) · [All lessons](../README.md) · [Probing a model](47-probing-a-model.md) →
