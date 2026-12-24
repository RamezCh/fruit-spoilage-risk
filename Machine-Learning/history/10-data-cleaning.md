# A spacecraft lost to a unit

**The lesson:** [Data cleaning](../lessons/10-data-cleaning.md)

**125 million dollars.** In September 1999 NASA's *Mars Climate Orbiter* reached Mars, came far too close to the planet and was lost. The cause was found quickly. One program delivered the thruster data in pound-force seconds, the other expected newton-seconds. The numbers looked perfectly normal. Nobody had checked the unit.

**The hole nobody saw at first.** In 1985 Joe Farman and colleagues of the British Antarctic Survey reported a dramatic loss of ozone over Antarctica, measured with an old instrument on the ground. NASA satellites had flown over it for years. The very low values had been *flagged* as doubtful by the software. Often it is said that they were thrown away. In truth they were marked and set aside for checking, and the others published first.

**Two opposite lessons.** The first story says: check values that look normal. The second says: do not dismiss values that look wrong.

**The unloved job.** In 2021 Nithya Sambasivan and colleagues at Google published interviews with AI practitioners under the title *Everyone wants to do the model work, not the data work*. Nearly all of them reported damage caused by neglected data, often noticed only much later.

**Sources**

- Farman, J. C., Gardiner, B. G., & Shanklin, J. D. (1985). Large losses of total ozone in Antarctica reveal seasonal ClOx/NOx interaction. *Nature*, 315.
- NASA (1999). *Mars Climate Orbiter Mishap Investigation Board: Phase I Report*.
- Sambasivan, N., et al. (2021). "Everyone wants to do the model work, not the data work". *CHI*.

---

← [Exploratory data analysis](09-exploratory-data-analysis.md) · [All lessons](../README.md) · [Duplicate rows](11-duplicate-rows.md) →
