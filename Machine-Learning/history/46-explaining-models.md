# Asthma saves lives, said the machine

**The lesson:** [Explaining a model](../lessons/46-explaining-models.md)

**A good cause.** In the middle of the 1990s several research groups in the United States examined whether computers can predict the risk of dying from pneumonia. Patients with a low risk could then recover at home. The most accurate model was a neural network. Rich Caruana, then a doctoral student, had trained it.

**A strange rule.** Another group used a method that yields readable rules. One of them said: patients with **asthma** have a *lower* risk. To doctors this is nonsense, asthma makes pneumonia more dangerous.

**The pattern was real.** Asthma patients who arrived with pneumonia were regarded as emergencies and often taken straight to intensive care. The good treatment lowered their mortality below that of the others. The data showed the *result of the treatment*. A machine that had then sent them home would have taken away precisely this treatment.

**The decision.** The network had probably learned the same thing, only one could not see it. One could have repaired the asthma problem. But which other rules of this kind were hidden inside? It was not used on patients. A simpler model was chosen.

**Twenty years later** Caruana, meanwhile at Microsoft, published with colleagues a method that is almost as accurate as black boxes and nevertheless readable. He applied it to the old data. It showed asthma, and also chest pain and heart disease, as apparently protective.

**Sources**

- Caruana, R., et al. (2015). Intelligible models for healthcare: predicting pneumonia risk and hospital 30-day readmission. *KDD*.
- Cooper, G. F., et al. (1997). An evaluation of machine-learning methods for predicting pneumonia mortality. *Artificial Intelligence in Medicine*, 9.

---

← [Speed and size](45-speed-and-size.md) · [All lessons](../README.md) · [Probing a model](47-probing-a-model.md) →
