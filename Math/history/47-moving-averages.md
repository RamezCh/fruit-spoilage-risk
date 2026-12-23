# From submarines to spare parts

**The maths behind it:** [Exponential moving averages](../lessons/47-moving-averages.md)

**1944.** Robert G. Brown worked as an analyst for the US Navy on the hunt for submarines. A mechanical device had to track a target from imprecise readings. Brown's solution was a smoothed value in which older readings fade away. It needed only one stored number, ideal for a machine made of cogs and discs.

**Peace.** After the war he saw that the Navy's stores had the same problem: how many spare parts will be needed next month? He presented his method for inventories in 1956 and published a book in 1959.

**Twice invented.** Charles Holt developed the idea independently in 1957, also in work sponsored by the Navy, and added trends. His student Peter Winters added seasons in 1960. *Holt–Winters* is still a benchmark that is hard to beat in business forecasts.

**Stock markets** know it as the EMA line, engineers as a low-pass filter, epidemiologists as a way to smooth case numbers.

**Learning machines.** In 2012 Geoffrey Hinton showed a running average of squared slopes in an online course. This was *RMSProp*, an algorithm that was never properly published and is cited as a lecture slide. In 2014 Diederik Kingma and Jimmy Ba combined it with momentum and added the bias correction. The result was Adam.

**Sources**

- Gardner, E. S. (2006). Exponential smoothing: the state of the art, part II. *International Journal of Forecasting*, 22.
- Kingma, D. P., & Ba, J. (2015). Adam: a method for stochastic optimization. *ICLR*.

---

← [Momentum](46-momentum.md) · [All lessons](../README.md) · [Adam and AdamW](48-adam-and-adamw.md) →
