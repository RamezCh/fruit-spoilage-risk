# 51. Reproducibility

> Somebody else presses "Run all" and gets the same result. That somebody may be you, in a year.

**The story behind it:** [Two detectives in Houston](../history/51-reproducibility.md)  
**The maths behind it:** [Random numbers and seeds](../../Math/lessons/24-random-numbers-and-seeds.md)

## Intuition

A recipe with "a little flour, bake until done" cannot be repeated. A good recipe names amounts, temperature and time. And it works in somebody else's kitchen.

![Reproducibility: Each step is harder than the one before, and only the third says something about the world.](../images/51-reproducibility.png)

*What to see: Each step is harder than the one before, and only the third says something about the world.*

## How it works

| What must be fixed | How |
|---|---|
| Data | original file unchanged, source and version stated |
| Steps | everything in code, nothing by hand |
| Chance | seeds |
| Software | versions in `requirements.txt` |
| Order | restart and run from top to bottom |

Three levels: **repeatable** (I get the same again), **reproducible** (others get the same with my code and data), **replicable** (others find the same with *new* data). Only the third says something about the world.

## In our project

The notebook starts with the original file and needs nothing else. The seed is 42, the ten final models have seeds 0 to 9. The network runs on a single thread, because parallel adding changes the order and thus the last digits. A complete run takes about 13 minutes.

What remains different on another computer: the **times**. And with other library versions the last digits can deviate.

## Common trap

A notebook whose cells were executed out of order. It shows results that no longer exist in this form. *Restart and run all* before handing in.

## Check yourself

Another group collects new data in another cold store and does not find our pattern. Is our work irreproducible?
<details><summary>Answer</summary>

No, it is still reproducible: with our data and code the same comes out. But it could not be *replicated*. This says something about the generality of the claim.
</details>

---

← [Shortcut learning](50-shortcut-learning.md) · [All lessons](../README.md) · [Reporting results and limits](52-reporting-limits.md) →
