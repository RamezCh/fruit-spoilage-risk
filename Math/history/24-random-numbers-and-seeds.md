# A roulette wheel in Santa Monica

**The maths behind it:** [Random numbers and seeds](../lessons/24-random-numbers-and-seeds.md)

**The need.** In the 1940s John von Neumann, Stanisław Ulam and Nicholas Metropolis simulated neutrons for the American nuclear programme. The method needed huge amounts of random numbers. Because it relied on chance, it was named after the casino in *Monte Carlo*, where Ulam's uncle used to gamble.

**The first recipe.** Von Neumann proposed squaring a number and taking its middle digits as the next one. He knew that it was not truly random and joked that anyone who produces random digits by arithmetic is "in a state of sin". His method often ended in a short loop.

**The book.** In 1955 the RAND Corporation published *A Million Random Digits with 100,000 Normal Deviates*, made with an electronic roulette wheel. It is a real book, and its joking reader reviews are a small legend.

**The bad one.** IBM's RANDU generator was used widely from the 1960s. In 1968 George Marsaglia showed that generators of this family put all their points on a few flat planes in space. For RANDU there are only 15. Many simulations of that time had to be doubted.

**The modern one.** Makoto Matsumoto and Takuji Nishimura published the Mersenne Twister in 1998. Its period is $2^{19937}-1$.

**And 42?** It is the "answer to the ultimate question" in Douglas Adams' *The Hitchhiker's Guide to the Galaxy*. It has no mathematical advantage.

**Sources**

- Marsaglia, G. (1968). Random numbers fall mainly in the planes. *PNAS*, 61.
- Matsumoto, M., & Nishimura, T. (1998). Mersenne Twister. *ACM TOMACS*, 8.
- RAND Corporation (1955). *A Million Random Digits with 100,000 Normal Deviates*.

---

← [Floating-point numbers](23-floating-point-numbers.md) · [All lessons](../README.md) · [Permutations and counting](25-permutations-and-counting.md) →
