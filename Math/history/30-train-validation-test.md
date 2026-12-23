# The prediction that shrank

**The maths behind it:** [Training, validation and test data](../lessons/30-train-validation-test.md)

**The disappointment.** In the 1920s and 1930s psychologists used regression to predict success at school or at work from tests. The formulas fitted wonderfully, until they were used on new people. The effect was so regular that it got a name: *shrinkage*.

**The experiment.** In 1931 Selmer Larson divided his data at random, built the formula on one part and tried it on the other. It is one of the earliest documented uses of a hold-out sample. He wrote that this matters because equations are normally used on data other than those from which they were made.

**Pattern recognition** met the same problem in the 1960s. Error rates measured on the training data were far too good. "Testing on the training set" slowly became a mistake one had to apologise for.

**The common task.** In the late 1980s the American agency DARPA funded speech recognition and wanted to know who really made progress. Everybody received the same training data, and a neutral party kept the test data secret. This format spread to language, images and data competitions such as Kaggle. The statistician David Donoho has called the "common task framework" the secret sauce of machine learning's success.

**Still a live issue.** Researchers rebuilt the ImageNet test set in 2019. Accuracy fell by 11 to 14 points, but the ranking of the models stayed nearly the same.

**Sources**

- Larson, S. C. (1931). The shrinkage of the coefficient of multiple correlation. *Journal of Educational Psychology*, 22.
- Donoho, D. (2017). 50 years of data science. *Journal of Computational and Graphical Statistics*, 26.
- Recht, B., et al. (2019). Do ImageNet classifiers generalize to ImageNet? *ICML*.

---

← [Random sampling and stratification](29-sampling-and-stratification.md) · [All lessons](../README.md) · [Cross-validation](31-cross-validation.md) →
