# The workhorse in the engine room

**The lesson:** [Gradient boosting in practice](../lessons/29-boosting-in-practice.md)

**Search engines.** In 2010 Yahoo held a competition: sort search results so that the best ones are on top. The winners, a team around Chris Burges at Microsoft, used an ensemble with **LambdaMART**, boosted trees for rankings, at its core. All the leading teams relied on trees. The breakthrough of deep learning was already near, but for this job boosting was unbeatable.

**Advertising.** In 2014 Facebook described how it predicts clicks: boosted trees produce features, a logistic regression on top does the calculation. Billions of predictions a day.

**Physics.** At CERN boosted trees have been helping for years to separate interesting collisions from uninteresting ones, among other things in the analyses around the Higgs boson.

**The machine that came for tables.** XGBoost (2014), LightGBM (2017) and CatBoost (2017) made it fast and convenient. In 2019 scikit-learn followed with its own histogram version, the one we use.

**No glamour.** Boosting rarely appears in the news. But whoever applies for a credit, books a flight or gets a parcel has probably been processed by a few hundred small trees.

**Sources**

- Burges, C. J. C. (2010). *From RankNet to LambdaRank to LambdaMART: an overview*. Microsoft Research.
- Chapelle, O., & Chang, Y. (2011). Yahoo! learning to rank challenge overview. *JMLR Workshop and Conference Proceedings*, 14.
- He, X., et al. (2014). Practical lessons from predicting clicks on ads at Facebook. *ADKDD*.

---

← [Ensembles](28-ensembles.md) · [All lessons](../README.md) · [Trees and networks on tables](30-trees-and-networks-on-tables.md) →
