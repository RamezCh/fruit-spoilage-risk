# Tanks, moles and a crisis of trust

**The maths behind it:** [Duplicates and data leakage](../lessons/32-data-leakage.md)

**The tank legend.** Every course tells it: the army trains a network to find tanks in photos. It works perfectly, until someone notices that all tank photos were taken on cloudy days. The network had learned the weather. The writer Gwern Branwen searched for the origin and found many versions but no reliable source. Treat it as a fable. The danger it describes is real.

**A documented case.** Studies of skin cancer images found that dermatologists often place a ruler next to suspicious spots. A network can learn that rulers mean cancer.

**Naming the problem.** Shachar Kaufman, Saharon Rosset and Claudia Perlich gave leakage a formal treatment in 2011–12. Their examples included data competitions in which the winners had found the leak rather than the signal. In one contest a patient number alone predicted breast cancer, probably because it revealed which hospital the patient came from.

**The scale.** In 2023 Sayash Kapoor and Arvind Narayanan reported leakage in 17 scientific fields, affecting about 290 papers. In a case study on predicting civil wars, the advantage of complex models over simple ones disappeared once the errors were fixed.

**The lesson.** When a result looks too good, the first hypothesis should be a leak. That is why our report spends a section on it.

**Sources**

- Kaufman, S., Rosset, S., Perlich, C., & Stitelman, O. (2012). Leakage in data mining. *ACM TKDD*, 6.
- Kapoor, S., & Narayanan, A. (2023). Leakage and the reproducibility crisis in machine-learning-based science. *Patterns*, 4.
- Branwen, G. *The Neural Net Tank Urban Legend*. gwern.net/tank

---

← [Cross-validation](31-cross-validation.md) · [All lessons](../README.md) · [Interactions](33-interactions.md) →
