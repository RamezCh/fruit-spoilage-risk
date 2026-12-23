# From dying insects to every hospital

**The maths behind it:** [Logistic regression](../lessons/39-logistic-regression.md)

**The curve** came from Verhulst and Berkson, see the story of the [Odds, logit and sigmoid](../lessons/34-sigmoid-and-logit.md). Turning it into a tool with many inputs took longer.

**David Cox**, a British statistician, wrote in 1958 about yes/no outcomes that depend on several factors, and in 1970 a short book that made the approach popular. He also gave us the main method for survival times. In 2017 he became the first winner of the International Prize in Statistics, at the age of 92.

**Hearts.** Since 1948 researchers have followed the people of Framingham, a small town in Massachusetts, to learn who gets heart disease. With several risk factors the tables became hopelessly large. In 1967 Jeanne Truett, Jerome Cornfield and William Kannel used a logistic function of seven factors instead. The language of *risk factors* that we hear at the doctor comes from this study.

**Economics.** Daniel McFadden used the logit for choices such as car, bus or train, and predicted how many people would use the planned BART railway in San Francisco. His forecast was much closer than the official one. He shared the Nobel prize in 2000.

**The computer.** Fitting needs repeated calculation. The method spread when software arrived in the 1970s and 1980s. In 1972 John Nelder and Robert Wedderburn showed that it belongs to one large family, the *generalized linear models*.

**Sources**

- Cox, D. R. (1958). The regression analysis of binary sequences. *JRSS B*, 20.
- Truett, J., Cornfield, J., & Kannel, W. (1967). A multivariate analysis of the risk of coronary heart disease in Framingham. *Journal of Chronic Diseases*, 20.
- Nelder, J. A., & Wedderburn, R. W. M. (1972). Generalized linear models. *JRSS A*, 135.

---

← [Proper scoring rules](38-proper-scoring-rules.md) · [All lessons](../README.md) · [Baselines and the class share](40-baselines-and-class-share.md) →
