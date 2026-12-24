# Good in the brochure, blind in the hospital

**The lesson:** [Distribution shift](../lessons/49-distribution-shift.md)

**An alarm for blood poisoning.** Sepsis is one of the most frequent causes of death in hospitals, and every hour counts. The American software company Epic offered a warning system that hundreds of hospitals switched on. According to the manufacturer it separated ill from healthy with an AUC of 0.76 to 0.83.

**The independent test.** In 2021 Andrew Wong, Karandeep Singh and colleagues at the University of Michigan checked it with more than 38,000 hospital stays. Result: an AUC of **0.63**. Two out of three patients with sepsis were not recognised, and at the same time there was an alarm for 18 % of all patients.

**Why?** Among other things, the makers had defined the beginning of sepsis by the reaction of the doctors, such as ordering antibiotics. So the system partly learned to recognise what the doctors already knew. In other hospitals later studies found better values, depending on the house. That is what shift means: *the same model, a different world*.

**X-rays with a sender.** In 2018 John Zech and colleagues showed that a network for pneumonia did well in its own hospital and worse in others. It could almost perfectly tell *which hospital* a picture came from, and used this knowledge.

**The consequence.** In medicine an *external validation* is demanded: testing in a place that had nothing to do with the development.

**Sources**

- Wong, A., et al. (2021). External validation of a widely implemented proprietary sepsis prediction model in hospitalized patients. *JAMA Internal Medicine*, 181.
- Zech, J. R., et al. (2018). Variable generalization performance of a deep learning model to detect pneumonia in chest radiographs. *PLOS Medicine*, 15.

---

← [Unknown inputs and extrapolation](48-unknown-inputs.md) · [All lessons](../README.md) · [Shortcut learning](50-shortcut-learning.md) →
