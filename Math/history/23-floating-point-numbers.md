# A third of a second

**The maths behind it:** [Floating-point numbers](../lessons/23-floating-point-numbers.md)

**A pioneer.** Konrad Zuse in Berlin built the Z3, finished in 1941. It was a working programmable computer and used binary floating-point numbers, decades before this became standard.

**Chaos.** Until the 1980s every manufacturer rounded in its own way. The same program could give different results on two computers. William Kahan, a mathematician in Berkeley, led the work that became the standard **IEEE 754** in 1985. He received the Turing Award in 1989.

**Dhahran.** On 25 February 1991 a Patriot battery in Saudi Arabia failed to intercept a Scud missile, which hit a barracks and killed 28 American soldiers. The investigation found a rounding problem. The system counted time in tenths of a second, and 0.1 has no finite binary form. The chopped value was wrong by about one part in a million. After 100 hours of operation the clock was off by about a third of a second. In that time a Scud flies more than half a kilometre. According to the report, corrected software arrived the day after.

**The reverse trend.** Neural networks tolerate errors well. Today they are trained with 16 or even 8 bits per number, because less accuracy means more speed.

**Sources**

- Goldberg, D. (1991). What every computer scientist should know about floating-point arithmetic. *ACM Computing Surveys*, 23.
- U.S. General Accounting Office (1992). *Patriot Missile Defense: Software Problem Led to System Failure at Dhahran, Saudi Arabia*. GAO/IMTEC-92-26.

---

← [Eigenvalues and conditioning](22-eigenvalues-and-conditioning.md) · [All lessons](../README.md) · [Random numbers and seeds](24-random-numbers-and-seeds.md) →
