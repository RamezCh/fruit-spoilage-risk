# An idea on the morning train

**The lesson:** [Model selection](../lessons/37-model-selection.md)

**The problem.** At the end of the 1960s Hirotugu Akaike at the Institute of Statistical Mathematics in Tokyo worked on the control of cement kilns. He needed models for time series. How many past values should one use? A longer model always fits better. When is enough enough?

**16 March 1971.** According to his obituary Akaike was just taking his seat in the crowded morning train when the idea came to him. One must not ask how well a model fits the present data but how well it will describe **future** ones. The good fit is an illusion, and on average it is exactly as large as the number of parameters.

**A short formula.** It became $AIC=-2\log L+2k$: take the fit and pay a price for each of the $k$ parameters. He himself modestly called it "an information criterion". The world read the A as *Akaike*. The article of 1974 is among the most cited in statistics.

**The rival.** In 1978 Gideon Schwarz proposed a stricter price that grows with the number of rows: the *BIC*. Which one is better depends on the question. AIC wants to predict well, BIC wants to find the true model.

**Today** cross-validation usually takes over this job. In 1977 Mervyn Stone showed that for large samples leaving one out and AIC lead to the same choice. Two paths, one idea.

**Sources**

- Akaike, H. (1974). A new look at the statistical model identification. *IEEE Transactions on Automatic Control*, 19.
- Breiman, L., et al. (1984). *Classification and Regression Trees*. Wadsworth. (One-standard-error rule)
- Schwarz, G. (1978). Estimating the dimension of a model. *Annals of Statistics*, 6.
- Tong, H. (2011). Obituary: Professor Hirotugu Akaike.

---

← [Hyperparameter tuning](36-hyperparameter-tuning.md) · [All lessons](../README.md) · [How much data is enough?](38-how-much-data.md) →
