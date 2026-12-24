# Deep learning is not all you need

**The lesson:** [Trees and networks on tables](../lessons/30-trees-and-networks-on-tables.md)

**A white spot.** After 2012 deep learning conquered one field after the other: pictures, speech, Go, protein structures. Only in the most boring and most common kind of data, the table, nothing seemed to happen.

**Many attempts.** From 2017 on dozens of special networks for tables appeared. Each paper reported a victory over boosting. In 2021 Ravid Shwartz-Ziv and Amitai Armon at Intel tested several of them on the data sets of *the others*. There XGBoost usually won, and with less tuning. The title of their article: *Tabular data: deep learning is not all you need*.

**Why?** In 2022 Léo Grinsztajn, Edouard Oyallon and Gaël Varoquaux in France did a careful comparison on 45 data sets with about 10,000 rows each. They also changed the data on purpose. If they smoothed the target, trees lost their lead. If they rotated the columns into each other, networks were ahead. The result thus depended on the *nature* of tables, not on badly built networks.

**The next twist.** Also in 2022 Noah Hollmann, Samuel Müller, Katharina Eggensperger and Frank Hutter in Freiburg presented **TabPFN**: a network trained in advance on millions of *invented* tables. It gets a new small table and answers without any training of its own. An improved version appeared in *Nature* in 2025 and beat tuned boosting on many small data sets. The question is open again.

**Sources**

- Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). Why do tree-based models still outperform deep learning on typical tabular data? *NeurIPS*.
- Hollmann, N., et al. (2025). Accurate predictions on small data with a tabular foundation model. *Nature*, 637.
- Shwartz-Ziv, R., & Armon, A. (2022). Tabular data: deep learning is not all you need. *Information Fusion*, 81.

---

← [Gradient boosting in practice](29-boosting-in-practice.md) · [All lessons](../README.md) · [Overfitting](31-overfitting.md) →
