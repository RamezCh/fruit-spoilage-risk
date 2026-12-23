# The sound of a string

**The maths behind it:** [The harmonic mean](../lessons/73-harmonic-mean.md)

**Pythagoreans.** The three averages were known in the school of Pythagoras. According to tradition the harmonic one was named by Archytas of Tarentum or Hippasus around 400 BC, replacing an older name.

**Why harmonic?** Because of music. A string of length 12 sounds an octave lower than one of length 6. The harmonic mean of 6 and 12 is 8, the arithmetic mean 9. The lengths 12, 9, 8 and 6 give the basic note, the fourth, the fifth and the octave: the pillars of Greek harmony.

**A geometric proof.** Pappus of Alexandria showed around 320 AD how all three means can be seen in one semicircle. The inequality $H\le G\le A$ is then visible at a glance.

**Into the search engine.** In 1979 the computer scientist C. J. van Rijsbergen looked for a single number to judge search results and derived his *effectiveness measure* from a few simple demands. One minus this measure is the weighted harmonic mean of precision and recall. At a conference on understanding messages in 1992 it was named *F-measure*.

**Criticism.** David Hand and Peter Christen pointed out that F1 can also be written as an *arithmetic* average of precision and recall, with weights that depend on the classifier itself. So two models may be judged by different standards.

**Sources**

- Hand, D., & Christen, P. (2018). A note on using the F-measure for evaluating record linkage algorithms. *Statistics and Computing*, 28.
- Heath, T. L. (1921). *A History of Greek Mathematics*. Clarendon Press.
- van Rijsbergen, C. J. (1979). *Information Retrieval* (2nd ed.). Butterworths.

---

← [Confusion matrix, precision, recall and F1](72-confusion-matrix-and-f1.md) · [All lessons](../README.md) · [ROC curve and AUC](74-roc-and-auc.md) →
