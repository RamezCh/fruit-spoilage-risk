# The same person, twice, in the book of life

**The lesson:** [Duplicate rows](../lessons/11-duplicate-rows.md)

**A public health problem.** In 1946 Halbert Dunn, head of the US office of vital statistics, imagined a *book of life* for each person: birth, marriage, illness, death. The pages lay in different offices. Putting them together he called **record linkage**. The difficulty was recognising that two slightly different entries mean the same person.

**The theory.** Howard Newcombe used computers for this in Canada in 1959. In 1969 Ivan Fellegi and Alan Sunter gave the problem its mathematics: how much does an agreeing surname speak for a match, and how much a deviating year of birth? Their model is still the basis of the field.

**The benchmark with copies.** CIFAR-10 and CIFAR-100 are among the most used picture collections of machine learning. In 2019 Björn Barz and Joachim Denzler from Jena reported that 3.3 % and 10 % of the test pictures have a near-duplicate in the training set. On cleaned test sets the models did noticeably worse. The order of the methods, fortunately, hardly changed.

**Language models** made the topic urgent. Whether an exam question was somewhere on the internet and thus in the training data is hard to find out. The word for it is *contamination*.

**Sources**

- Barz, B., & Denzler, J. (2020). Do we train on test data? Purging CIFAR of near-duplicates. *Journal of Imaging*, 6(6).
- Dunn, H. L. (1946). Record linkage. *American Journal of Public Health*, 36.
- Fellegi, I. P., & Sunter, A. B. (1969). A theory for record linkage. *JASA*, 64.

---

← [Data cleaning](10-data-cleaning.md) · [All lessons](../README.md) · [Class balance](12-class-balance.md) →
