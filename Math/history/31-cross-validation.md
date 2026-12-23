# An idea so obvious that nobody claimed it

**The maths behind it:** [Cross-validation](../lessons/31-cross-validation.md)

**Halves.** After Larson's hold-out experiment of 1931, psychologists went a step further. In 1951 Charles Mosier described using both halves: build on A and test on B, then the other way round. That is twofold cross-validation. The term *cross-validation* comes from this community.

**Everything but one.** In the 1960s several people had the idea of leaving out a single case, predicting it, and repeating this for all cases. Peter Lachenbruch and Ray Mickey used it in 1968 for classification errors. In the same year Frederick Mosteller and John Tukey described the general idea in a handbook chapter.

**The theory.** In 1974 Mervyn Stone turned it into a principle for *choosing* models. Seymour Geisser developed nearly the same independently and published in 1975 under the name "predictive sample reuse". David Allen reached it from regression in 1974.

**The computer.** Fitting a model hundreds of times was once absurd. Cross-validation became routine only when computing became cheap. In 1995 Ron Kohavi compared the variants in many experiments and recommended ten stratified folds, which made that number a habit.

**A quiet revolution.** Older statistics asked whether a model is *true*. Cross-validation asks only whether it *predicts*. Geisser fought for this view all his life.

**Sources**

- Stone, M. (1974). Cross-validatory choice and assessment of statistical predictions. *JRSS B*, 36, 111–147.
- Geisser, S. (1975). The predictive sample reuse method with applications. *JASA*, 70, 320–328.
- Kohavi, R. (1995). A study of cross-validation and bootstrap. *IJCAI*.

---

← [Training, validation and test data](30-train-validation-test.md) · [All lessons](../README.md) · [Duplicates and data leakage](32-data-leakage.md) →
