# Is seed 3407 all you need?

**The lesson:** [Repeated runs and seeds](../lessons/42-repeated-runs.md)

**Robots that sometimes run.** In 2018 Peter Henderson, Riashat Islam, Philip Bachman, Joelle Pineau, Doina Precup and David Meger published *Deep Reinforcement Learning that Matters*. They ran the **same** algorithm with the **same** settings ten times and changed only the seed. Then they averaged runs 1 to 5 and runs 6 to 10. The two curves looked like two different methods. Many published "improvements" could have been pure luck.

**In language processing** Nils Reimers and Iryna Gurevych from Darmstadt had shown something similar the year before. With only the seed changed, the difference between two runs of a leading system could be large enough to count as a significant discovery.

**A serious joke.** In 2021 David Picard examined the influence of the seed on image recognition and called his article: *torch.manual_seed(3407) is all you need*. He tried up to 10,000 seeds. Most results lay close together. But there were outliers, good and bad ones, that would have been worth a publication. The number 3407 has been spreading through the code of the world ever since, often without the joke.

**The consequence.** Large conferences now ask in their checklists: how many seeds, which error bars, what do they mean?

**Sources**

- Henderson, P., et al. (2018). Deep reinforcement learning that matters. *AAAI*.
- Picard, D. (2021). torch.manual_seed(3407) is all you need. arXiv:2109.08203.
- Reimers, N., & Gurevych, I. (2017). Reporting score distributions makes a difference. *EMNLP*.

---

← [Using probabilities in practice](41-probabilities-in-practice.md) · [All lessons](../README.md) · [A fair comparison](43-fair-comparison.md) →
