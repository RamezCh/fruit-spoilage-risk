# Thirty-one degrees Fahrenheit

**The lesson:** [Unknown inputs and extrapolation](../lessons/48-unknown-inputs.md)

**The night before.** On 27 January 1986 engineers of the company Morton Thiokol warned against launching the space shuttle *Challenger* the next morning. It was going to be unusually cold. Rubber rings that seal the joints of the boosters become stiff in the cold. The coldest launch so far had been at 53 °F (12 °C), and it had shown damage. Their recommendation: not below 53 °F. Now about **31 °F** (−1 °C) was expected.

**The wrong diagram.** In the discussion people looked at the launches *with* damage. There, damage occurred both in the cold and in the warm. No clear connection. The many launches **without** damage were missing from the picture. All of them had taken place at 65 °F or more.

The managers overruled the engineers. On 28 January Challenger broke apart after 73 seconds. Seven people died.

**The calculation afterwards.** In 1989 Siddhartha Dalal, Edward Fowlkes and Bruce Hoadley published an analysis with *logistic regression* on all 23 earlier launches. At 31 °F the estimated probability of a catastrophic failure of a joint was at least 13 %. They stressed how uncertain it is, because it lies far outside all experience.

**Two lessons.** Include the cases in which nothing happened. And if the question lies far outside the data, the honest answer is not a number but: *we do not know, so do not launch.*

**Sources**

- Dalal, S. R., Fowlkes, E. B., & Hoadley, B. (1989). Risk analysis of the space shuttle: pre-Challenger prediction of failure. *JASA*, 84.
- Presidential Commission on the Space Shuttle Challenger Accident (1986). *Report* (Rogers Commission).

---

← [Probing a model](47-probing-a-model.md) · [All lessons](../README.md) · [Distribution shift](49-distribution-shift.md) →
