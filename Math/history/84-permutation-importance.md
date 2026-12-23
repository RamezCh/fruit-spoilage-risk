# Shuffling, from a cup of tea to black boxes

**The maths behind it:** [Permutation importance](../lessons/84-permutation-importance.md)

**The tea.** At a tea party a lady said she could taste whether the milk or the tea had been poured first. Ronald Fisher proposed a test: eight cups, four of each kind, in random order. If she only guesses, she names all four correctly in just 1 of 70 cases. The story opens the discussion of experiments in his 1935 book. The lady was Muriel Bristol, a biologist at Rothamsted. Whether she got all of them right rests on later retellings, which say she did. The core is the same as here: compare the result with what **shuffling** would produce.

**Forests.** In 2001 Leo Breiman introduced random forests. They predicted excellently, but nobody could read hundreds of trees. He offered a simple answer: shuffle one variable and watch the error rise. In his forest it was almost free, because every tree has rows it did not see in training.

**For every model.** In 2019 Aaron Fisher, Cynthia Rudin and Francesca Dominici turned it into a method for any model and pointed to something important. For one problem there are often many equally good models, and they rely on different inputs. Breiman had called this the *Rashomon effect*, after Akira Kurosawa's film in which every witness tells a different and plausible version of the same crime. Our two models are a small example.

**Doubts.** Several authors warn against shuffling when inputs are related, because the model is then judged on situations that do not exist.

**Sources**

- Breiman, L. (2001). Random forests. *Machine Learning*, 45, 5–32.
- Fisher, A., Rudin, C., & Dominici, F. (2019). All models are wrong, but many are useful. *JMLR*, 20.
- Fisher, R. A. (1935). *The Design of Experiments*. Oliver & Boyd.

---

← [Dependent rows and effective sample size](83-dependent-rows.md) · [All lessons](../README.md) · [Computational cost and big O](85-computational-cost.md) →
