# A billion words and an unreasonable effect

**The lesson:** [How much data is enough?](../lessons/38-how-much-data.md)

**The bet on quantity.** In 2001 Michele Banko and Eric Brill at Microsoft took a simple language task: is it *then* or *than*, *to* or *two*? Usual at the time were training texts of a million words. They took up to a **billion**. The result shook the field: methods that differed clearly with little data became similarly good with a lot, and the worst method with much data beat the best with little.

**A title with a wink.** In 2009 Alon Halevy, Peter Norvig and Fernando Pereira of Google wrote *The Unreasonable Effectiveness of Data*. It alluded to Eugene Wigner's famous essay about mathematics in physics. Their advice: follow the data.

**Laws of scaling.** In 2020 Jared Kaplan and colleagues at OpenAI measured how the error of language models falls with data, size and computing time. It gave straight lines on a logarithmic scale over many orders of magnitude. In 2022 a team at DeepMind around Jordan Hoffmann corrected the proportions: most large models had been trained on far too little text.

**The other side.** For a hospital or a cold store there are no billions. There the rule of the statistician Xiao-Li Meng applies: a small well-chosen sample can say more than a gigantic biased one. In 2018 he calculated with an election poll of 2.3 million participants that it was worth about as much as a genuine random sample of 400 people.

**Sources**

- Banko, M., & Brill, E. (2001). Scaling to very very large corpora for natural language disambiguation. *ACL*.
- Halevy, A., Norvig, P., & Pereira, F. (2009). The unreasonable effectiveness of data. *IEEE Intelligent Systems*, 24.
- Hoffmann, J., et al. (2022). Training compute-optimal large language models. *NeurIPS*.
- Meng, X.-L. (2018). Statistical paradises and paradoxes in big data (I). *Annals of Applied Statistics*, 12.

---

← [Model selection](37-model-selection.md) · [All lessons](../README.md) · [Choosing a metric](39-choosing-metrics.md) →
