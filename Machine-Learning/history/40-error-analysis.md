# A white mask

**The lesson:** [Error analysis](../lessons/40-error-analysis.md)

**A project for fun.** As a student at MIT Joy Buolamwini wanted to build a mirror that projects a lion's face onto one's own. The face recognition did not find her. When she put on a white mask, it worked immediately.

**The investigation.** From this came a study, published in 2018 with Timnit Gebru: *Gender Shades*. They tested commercial programs by IBM, Microsoft and Face++ that determine the sex from a photo. Overall the accuracy looked good. Then they split it by skin colour and sex. For light-skinned men the error was at most **0.8 %**. For dark-skinned women it was up to **34.7 %**.

**Why nobody had noticed.** The usual test sets consisted mainly of light-skinned faces. The average was honest and misleading at the same time.

**The effect.** The companies improved their programs within months, and the error for the worst group fell drastically. In 2020 IBM withdrew from general face recognition, and others stopped selling to the police for a time. A simple table with four rows had achieved this.

**The method** is as old as statistics: do not trust the average before you have looked at the groups. In 1973 it appeared at the University of California that women were admitted less often than men. Looking at the single departments the picture turned round, since women had applied to the more competitive ones. This is called *Simpson's paradox*.

**Sources**

- Bickel, P. J., Hammel, E. A., & O'Connell, J. W. (1975). Sex bias in graduate admissions: data from Berkeley. *Science*, 187.
- Buolamwini, J., & Gebru, T. (2018). Gender shades: intersectional accuracy disparities in commercial gender classification. *FAT**.

---

← [Choosing a metric](39-choosing-metrics.md) · [All lessons](../README.md) · [Using probabilities in practice](41-probabilities-in-practice.md) →
