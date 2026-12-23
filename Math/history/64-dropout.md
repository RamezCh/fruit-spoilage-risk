# Bank tellers, conspiracies and sex

**The maths behind it:** [Dropout](../lessons/64-dropout.md)

**The bank.** Geoffrey Hinton has told where part of the idea came from. The clerks at his bank kept changing. He asked why, was told they were moved around a lot, and concluded that it must be hard to defraud the bank if the clerks cannot plan together for long. Neurons, he thought, might form conspiracies too. **How sure is this?** It is his own recollection from talks and online discussions, not from the paper. I could not confirm the exact wording in a primary source.

**Biology.** The paper offers another motivation: sexual reproduction. It breaks up well-tuned sets of genes and mixes half of one parent with half of the other. That seems wasteful, yet it is how most complex life works. A gene that must cooperate with a random set of partners has to be useful on its own.

**The path.** The idea was described in 2012 by Hinton with Nitish Srivastava, Alex Krizhevsky, Ilya Sutskever and Ruslan Salakhutdinov. In the same year the network that won ImageNet used it in its large layers. The authors wrote that without it the network overfitted substantially. The full paper followed in 2014.

**The explanations.** Later work found other readings. Yarin Gal and Zoubin Ghahramani showed in 2016 that leaving dropout *on* while predicting, and looking at how much the answers vary, gives a rough measure of uncertainty.

**Today** many large networks use little or no dropout. With enormous amounts of data there is less to memorize.

**Sources**

- Srivastava, N., et al. (2014). Dropout: A simple way to prevent neural networks from overfitting. *JMLR*, 15, 1929–1958.
- Hinton, G. E., et al. (2012). Improving neural networks by preventing co-adaptation of feature detectors. arXiv:1207.0580.
- Gal, Y., & Ghahramani, Z. (2016). Dropout as a Bayesian approximation. *ICML*.

---

← [Weight decay and the L2 penalty](63-weight-decay.md) · [All lessons](../README.md) · [Early stopping](65-early-stopping.md) →
