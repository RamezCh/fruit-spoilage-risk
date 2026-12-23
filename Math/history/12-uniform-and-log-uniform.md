# The dirty first pages

**The maths behind it:** [Uniform and log-uniform distributions](../lessons/12-uniform-and-log-uniform.md)

**Equally likely.** For Pierre-Simon Laplace equal chances were the natural starting point: if nothing speaks for one case over another, treat them alike. Critics later showed how slippery this is. Equal chances for the *side* of a square are not equal chances for its *area*. So "uniform" always depends on the scale you choose.

**The astronomer's observation.** In 1881 Simon Newcomb noticed that the first pages of books of logarithms were dirtier than the last. People looked up numbers beginning with 1 much more often than numbers beginning with 9. He gave the formula but no data.

**The physicist's collection.** In 1938 Frank Benford at General Electric rediscovered the effect and collected about 20,000 numbers: river areas, addresses, physical constants. About 30 % began with a 1 and fewer than 5 % with a 9. This is precisely what a **log-uniform** distribution gives.

**Detectives.** The pattern is now called *Benford's law* and helps to find suspicious accounts, because people who invent numbers choose their first digits too evenly.

**Machine learning.** James Bergstra and Yoshua Bengio recommended log-uniform draws for learning rates in 2012, and the search libraries have offered them ever since.

**Sources**

- Benford, F. (1938). The law of anomalous numbers. *Proceedings of the American Philosophical Society*, 78.
- Bergstra, J., & Bengio, Y. (2012). Random search for hyper-parameter optimization. *JMLR*, 13.
- Newcomb, S. (1881). Note on the frequency of use of the different digits in natural numbers. *American Journal of Mathematics*, 4.

---

← [The law of large numbers](11-law-of-large-numbers.md) · [All lessons](../README.md) · [Exponential function and logarithm](13-exponential-and-logarithm.md) →
