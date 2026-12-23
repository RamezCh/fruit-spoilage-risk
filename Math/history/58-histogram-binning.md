# How to grow a tree on a mountain of data

**The maths behind it:** [Histogram binning](../lessons/58-histogram-binning.md)

**Sorting is expensive.** The first tree programs sorted the values at every node. In the 1990s companies wanted to analyse millions of customers, with data on disk and not in memory. Researchers at IBM, Manish Mehta, Rakesh Agrawal and Jorma Rissanen, sorted once at the beginning and reused the order (SLIQ, 1996, and its successor SPRINT).

**Approximate and win.** Others asked whether exact cuts are needed at all. The CLOUDS algorithm of 1998 used histograms and found trees of nearly the same quality in much less time. In 2007 Ping Li, Christopher Burges and Qiang Wu used binning for ranking web pages.

**The race.** Tianqi Chen's XGBoost became famous in 2014 when it helped to win a competition about finding the Higgs boson. In 2017 a team at Microsoft, Guolin Ke and colleagues, published **LightGBM**. It combined histograms with two further tricks: use mainly the rows with large errors, and merge inputs that are never active together. They reported speed-ups of up to 20 times over conventional boosting at almost the same accuracy.

**Our tool.** scikit-learn added its own histogram version in 2019 and says openly that it is inspired by LightGBM.

**The general lesson** is older than computers: a good approximation that is fast often beats an exact answer that is late.

**Sources**

- Ke, G., et al. (2017). LightGBM: A highly efficient gradient boosting decision tree. *NeurIPS*, 30, 3146–3154.
- Mehta, M., Agrawal, R., & Rissanen, J. (1996). SLIQ: A fast scalable classifier for data mining. *EDBT*.
- Li, P., Burges, C., & Wu, Q. (2007). McRank: Learning to rank using multiple classification and gradient boosting. *NeurIPS*.

---

← [Shrinkage](57-shrinkage.md) · [All lessons](../README.md) · [Averaging models and random features](59-averaging-and-feature-subsampling.md) →
