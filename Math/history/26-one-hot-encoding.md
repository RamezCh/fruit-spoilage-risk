# One hot wire among cold ones

**The maths behind it:** [One-hot encoding](../lessons/26-one-hot-encoding.md)

**The name comes from hardware.** In a digital circuit a state can be shown by a group of wires of which exactly one carries a signal: one wire is "hot", the others are "cold". Engineers like it because the state can be read without decoding, although it needs more wires than a binary code. Machine learning borrowed the name.

**The idea is older in statistics.** There the switches are called *dummy variables* or indicator variables. Economists used them to put seasons, regions or war years into regression equations. Daniel Suits published a well-known explanation in 1957, including the trap of keeping all columns together with an intercept.

**An even older root.** George Boole's *Laws of Thought* (1854) treated statements as quantities that can only be 0 or 1 and calculated with them. A one-hot column is exactly such a statement: "this is a banana".

**A modern grandchild.** Language models start with a one-hot vector for each word piece and multiply it by a matrix. That simply picks out one column: the *embedding* of the word. So the humble switch sits at the entrance of every large language model.

**How sure is this?** Who first said "one-hot" is not clearly documented. The hardware origin of the term is well established.

**Sources**

- Suits, D. B. (1957). Use of dummy variables in regression equations. *Journal of the American Statistical Association*, 52.
- Boole, G. (1854). *An Investigation of the Laws of Thought*.

---

← [Permutations and counting](25-permutations-and-counting.md) · [All lessons](../README.md) · [Skewness and the log transform](27-skewness-and-log-transform.md) →
