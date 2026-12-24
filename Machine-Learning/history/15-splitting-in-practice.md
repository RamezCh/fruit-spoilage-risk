# A sealed envelope for speech recognition

**The lesson:** [Splitting the data in practice](../lessons/15-splitting-in-practice.md)

**A harsh letter.** In 1969 John Pierce of Bell Labs wrote that speech recognition attracted money like schemes for turning water into gasoline. Funding in the United States dried up for years. The accusation: everybody demonstrated successes, and nobody could compare them.

**The common task.** In the mid-1980s Charles Wayne of the research agency DARPA found a way out. All groups received the same training data and the same task. The test data were held back by a neutral office, the National Institute of Standards and Technology, which also did the scoring. No more excuses, no more private demonstrations.

**It worked.** The error rates fell year after year, visible to everybody. The pattern was adopted for translation, search engines and face recognition. The linguist Mark Liberman called it the *common task method*, and the statistician David Donoho described it in 2017 as the "secret sauce" of machine learning.

**The locked box leaks.** On platforms like Kaggle you can submit again and again. Therefore there are two hidden test sets: a public one that shows the ranking during the competition, and a private one that decides at the end. The jump between the two lists, the *shake-up*, shows who had only learned the public list.

**Sources**

- Donoho, D. (2017). 50 years of data science. *Journal of Computational and Graphical Statistics*, 26.
- Liberman, M. (2010). Fred Jelinek. *Computational Linguistics*, 36.
- Pierce, J. R. (1969). Whither speech recognition? *Journal of the Acoustical Society of America*, 46.

---

← [Preprocessing pipelines](14-preprocessing-pipelines.md) · [All lessons](../README.md) · [Grouped splits and leakage checks](16-grouped-splits.md) →
