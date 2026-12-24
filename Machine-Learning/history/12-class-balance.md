# A few dark spots on an X-ray

**The lesson:** [Class balance](../lessons/12-class-balance.md)

**Mammograms.** At the beginning of the 1990s researchers tried to detect tiny calcium deposits in breast X-rays by computer. In a well-known data set only 260 of 11,183 candidates were really suspicious, about 2 %. A program that always answered "harmless" reached almost 98 %.

**Two camps.** Some deleted examples of the frequent class, others copied the rare ones. Both had disadvantages: the first threw away knowledge, the second led to memorizing.

**Invented neighbours.** In 2002 Nitesh Chawla, Kevin Bowyer, Lawrence Hall and Philip Kegelmeyer proposed **SMOTE**: create new rare examples *between* existing ones. The mammogram data were among their test cases. The method became extremely popular, with dozens of variants.

**Second thoughts.** Later comparisons were more sober. With strong models such as boosting and a well-chosen threshold SMOTE often brings little. In 2022 Ruben van den Goorbergh and colleagues showed for medical models that balancing can badly damage the probabilities without improving the ranking.

**The core of the matter.** Rarity is mostly not a defect of the data. It is a fact about the world. What is missing is usually not balance but a clear statement of what a mistake costs.

**Sources**

- Chawla, N. V., et al. (2002). SMOTE: synthetic minority over-sampling technique. *JAIR*, 16.
- van den Goorbergh, R., et al. (2022). The harm of class imbalance corrections for risk prediction models. *JAMIA*, 29.

---

← [Duplicate rows](11-duplicate-rows.md) · [All lessons](../README.md) · [Feature engineering](13-feature-engineering.md) →
