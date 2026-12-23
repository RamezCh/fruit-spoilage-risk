# Counting villages instead of people

**The maths behind it:** [Dependent rows and effective sample size](../lessons/83-dependent-rows.md)

**A cheap way of sampling.** To survey a country it is much cheaper to visit a few villages and ask many people there than to travel to thousands of places. Statisticians in the 1930s and 1940s had to find out what this saving costs in accuracy.

**India.** Prasanta Chandra Mahalanobis organized huge crop surveys in Bengal around 1940 and studied systematically how large the groups should be. He used small repeated samples to measure the true uncertainty.

**The name.** Leslie Kish, who had come to the United States from Hungary and had fought in the Spanish Civil War, made the term **design effect** a standard tool with his book *Survey Sampling* (1965). His formula $1+(m-1)\rho$ stands on the first pages of every course on surveys.

**Forgotten elsewhere.** In 1984 the ecologist Stuart Hurlbert went through the experiments of his field and found that a quarter or more of the studies treated dependent measurements as independent ones. He called it *pseudoreplication*. The word has annoyed many authors since.

**In machine learning** the same mistake shows up as images of one patient in both training and test data. The reported accuracy is then excellent, and in the next hospital it is not.

**Sources**

- Hurlbert, S. H. (1984). Pseudoreplication and the design of ecological field experiments. *Ecological Monographs*, 54.
- Kish, L. (1965). *Survey Sampling*. Wiley.
- Mahalanobis, P. C. (1944). On large-scale sample surveys. *Philosophical Transactions B*, 231.

---

← [Paired comparison](82-paired-comparison.md) · [All lessons](../README.md) · [Permutation importance](84-permutation-importance.md) →
