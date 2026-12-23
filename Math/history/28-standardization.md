# From school marks to Box and Cox

**The maths behind it:** [Standardization](../lessons/28-standardization.md)

**Comparing the incomparable.** Francis Galton wanted to compare people on very different scales: height, strength of grip, keenness of hearing. In the 1880s he began to describe each value by its position relative to the average and the spread of the group. This is the idea behind the *z-score*.

**Schools and armies.** In the early 20th century psychologists built tests with arbitrary points. The only way to interpret 37 points was to ask how others had done. Standard scores became the common language of testing. The usual IQ scale is one of them: mean 100, standard deviation 15.

**Changing the shape.** Sometimes scaling is not enough. In 1964 George Box and David Cox published a family of transformations that contains the logarithm as a special case and lets the data choose. By their own account they decided to write a paper together partly because their names sounded so good side by side.

**Neural networks.** In 1998 Yann LeCun, Léon Bottou, Genevieve Orr and Klaus-Robert Müller collected practical advice in *Efficient BackProp*. One rule: shift inputs to mean zero and scale them to a similar size. The reason was the shape of the loss landscape in our picture.

**Sources**

- Box, G. E. P., & Cox, D. R. (1964). An analysis of transformations. *Journal of the Royal Statistical Society B*, 26.
- LeCun, Y., Bottou, L., Orr, G. B., & Müller, K.-R. (1998). Efficient BackProp. In *Neural Networks: Tricks of the Trade*. Springer.

---

← [Skewness and the log transform](27-skewness-and-log-transform.md) · [All lessons](../README.md) · [Random sampling and stratification](29-sampling-and-stratification.md) →
