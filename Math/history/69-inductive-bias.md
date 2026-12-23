# The chicken that trusted the farmer

**The maths behind it:** [Inductive bias](../lessons/69-inductive-bias.md)

**The problem of induction.** In the 18th century David Hume asked why we believe the sun will rise tomorrow. Because it always did? That already assumes that the future resembles the past. Logic alone does not give us this. Bertrand Russell illustrated it with a chicken that is fed every day, grows more confident every morning, and finally has its neck wrung by the same farmer.

**The name.** In 1980 Tom Mitchell wrote a short report with a bold title: *The Need for Biases in Learning Generalizations*. A learner without bias, he argued, can only repeat what it has seen. Bias is not a defect but the source of every leap beyond the data.

**No free lunch.** In 1996 David Wolpert proved it formally: averaged over all possible worlds, every learner is equally good. In 1997 he and William Macready extended this to optimization. The name comes from the free lunch in American bars that one paid for with the drinks.

**Built-in knowledge.** Image networks assume that a cat is a cat wherever it is in the picture. This bias made them strong long before data were plentiful.

**The bitter lesson.** In 2019 Richard Sutton looked back on 70 years of research: general methods with more computing have repeatedly beaten built-in human knowledge. Others disagree. How much bias is right remains an open question, and for tables Léo Grinsztajn, Edouard Oyallon and Gaël Varoquaux found in 2022 that the bias of trees still fits better.

**Sources**

- Mitchell, T. M. (1980). *The Need for Biases in Learning Generalizations*. Rutgers University, CBM-TR-117.
- Wolpert, D. H. (1996). The lack of a priori distinctions between learning algorithms. *Neural Computation*, 8.
- Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). Why do tree-based models still outperform deep learning on typical tabular data? *NeurIPS*, 35.

---

← [Random search](68-random-search.md) · [All lessons](../README.md) · [Accuracy and error rate](70-accuracy-and-error-rate.md) →
