# Fifty thousand strangers and three million pictures

**The lesson:** [Labels and ground truth](../lessons/08-ground-truth.md)

**On the ground.** The expression *ground truth* is used in mapping and remote sensing: an aerial or satellite picture suggests a forest, and somebody goes there and looks. The ground decides, not the picture.

**A bottleneck.** In 2007 Fei-Fei Li wanted to build a collection of pictures for thousands of everyday objects. With students as helpers it would have taken many years. The solution was Amazon's *Mechanical Turk*, where people all over the world do small tasks for small sums. Nearly 50,000 helpers from more than 160 countries sorted the pictures. In 2009 *ImageNet* was presented with more than three million of them.

**The turning point.** The competition based on it triggered the breakthrough of deep learning in 2012. The labels were as important as the network.

**The truth has errors.** In 2021 Curtis Northcutt, Anish Athalye and Jonas Mueller examined ten famous test sets and estimated on average more than 3 % wrong labels. In some cases the ranking of the models changed after correction.

**And consequences.** Some categories for people in ImageNet were insulting. The makers removed many of them in 2019 and 2020. Whoever writes labels decides what a machine takes for the world.

**Sources**

- Deng, J., et al. (2009). ImageNet: a large-scale hierarchical image database. *CVPR*.
- Li, F.-F. (2023). *The Worlds I See*. Flatiron Books.
- Northcutt, C. G., Athalye, A., & Mueller, J. (2021). Pervasive label errors in test sets destabilize machine learning benchmarks. *NeurIPS Datasets and Benchmarks*.

---

← [The workflow of a project](07-project-workflow.md) · [All lessons](../README.md) · [Exploratory data analysis](09-exploratory-data-analysis.md) →
