# 19. The multilayer perceptron (MLP)

> Several layers of simple units. Each layer makes new clues out of the clues of the layer before.

**The story behind it:** [A machine learns to read aloud](../history/19-multilayer-perceptron.md)  
**The maths behind it:** [Neurons, layers and the MLP](../../Math/lessons/41-neurons-and-layers.md) · [The ReLU activation](../../Math/lessons/42-relu.md)

## Intuition

In a company the first floor collects raw messages, the second summarizes them, the third decides. Nobody on the first floor knows the final question. Together they answer it.

An MLP is built like that. Every unit takes a weighted sum of what comes in, and passes it on only if it is positive. The simplicity of the units is the point. The power lies in the number and in the layers.

![The multilayer perceptron (MLP): Every line is a weight. Ten circles stand for each layer of 64.](../images/19-multilayer-perceptron.png)

*What to see: Every line is a weight. Ten circles stand for each layer of 64.*

## How it works

```python
nn.Sequential(
    nn.Linear(8, 64),  nn.ReLU(), nn.Dropout(0.2),
    nn.Linear(64, 64), nn.ReLU(), nn.Dropout(0.2),
    nn.Linear(64, 1))          # one score, the sigmoid sits in the loss
```

*Fully connected* means that every unit is linked to every unit of the next layer. Without the ReLU in between the whole tower would collapse into a single linear model.

## In our project

8 inputs, two hidden layers with 64 units, one output: 4,801 weights. It has no idea what a "fruit" is. It gets four switches and four numbers. It makes 20.5 mistakes on 3,115 rows on average.

## When to use it, and when not

Good for smooth relationships, for many rows, for updating the model continuously, or as a building block in larger networks. For small tables boosting is usually the easier choice, see [Trees and networks on tables](30-trees-and-networks-on-tables.md). For pictures and text there are networks with a better structure.

## Common trap

Forgetting to scale the inputs. With raw numbers the same network only reached 65 %, see [Feature engineering](13-feature-engineering.md).

## Check yourself

Why does the output layer have no ReLU?
<details><summary>Answer</summary>

The score must also be able to be negative. ReLU would cut off everything below 0, and the probability could never fall below 50 %.
</details>

---

← [Linear models](18-linear-models.md) · [All lessons](../README.md) · [Hidden representations](20-hidden-representations.md) →
