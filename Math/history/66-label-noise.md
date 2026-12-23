# Wrong labels, from noisy channels to ImageNet

**The maths behind it:** [Label noise](../lessons/66-label-noise.md)

**Theory first.** In 1988 Dana Angluin and Philip Laird asked whether a machine can learn if a teacher lies at random. They proved that it can, as long as fewer than half of the answers are wrong, and that it simply needs more examples. The picture came from communication theory: a noisy telephone line flips some bits, and with enough repetition the message still arrives.

**The experiment that shook the field.** In 2017 Chiyuan Zhang, Samy Bengio, Moritz Hardt, Benjamin Recht and Oriol Vinyals gave image networks completely random labels. The networks learned them perfectly. So these networks *can* memorize anything. Why, then, do they find real patterns when the labels are real? The usual explanations did not suffice.

**First the rule, then the noise.** Also in 2017 Devansh Arpit and colleagues observed that networks learn simple patterns first and memorize later. That is the reason why early stopping works.

**Mistakes in famous data.** Real data contain wrong labels as well. In 2021 Curtis Northcutt, Anish Athalye and Jonas Mueller examined ten well-known test sets and estimated about 3.4 % errors on average, and about 6 % in the ImageNet validation set. When they were corrected, smaller models sometimes overtook larger ones. The large ones had been better at reproducing the mistakes.

**Sources**

- Angluin, D., & Laird, P. (1988). Learning from noisy examples. *Machine Learning*, 2.
- Zhang, C., et al. (2017). Understanding deep learning requires rethinking generalization. *ICLR*.
- Northcutt, C. G., Athalye, A., & Mueller, J. (2021). Pervasive label errors in test sets destabilize machine learning benchmarks. *NeurIPS Datasets and Benchmarks*.

---

← [Early stopping](65-early-stopping.md) · [All lessons](../README.md) · [Learning curves](67-learning-curves.md) →
