# Will the sun rise tomorrow?

**The maths behind it:** [Binomial distribution and add-one smoothing](../lessons/78-binomial-and-smoothing.md)

**The triangle.** The numbers $\binom nk$ stand in a triangle that is named after Blaise Pascal (1654) in the West. Al-Karaji in Baghdad knew it around 1000, Omar Khayyam in Persia wrote about it, and Yang Hui drew it in China in the 13th century.

**The distribution.** Jacob Bernoulli derived the formula in *Ars Conjectandi* (1713). In 1733 Abraham de Moivre found that for large $n$ it approaches the bell curve. It was the first appearance of the normal distribution.

**The sunrise.** In 1774 and later Pierre-Simon Laplace asked: something has happened $k$ times in $n$ tries, what is the chance that it happens next time? His answer was the *rule of succession*, $\frac{k+1}{n+2}$. As an example he took the sunrise. On the basis of 5,000 years he offered a bet of 1,826,214 to one that the sun would rise the next day. He added that the number is far greater for someone who understands the workings of nature. This second sentence is usually left out, and he has been laughed at ever since.

**Horse kicks.** In 1898 Ladislaus von Bortkiewicz showed that the number of Prussian cavalrymen killed by horse kicks follows Poisson's law of rare events almost perfectly.

**Text.** Language models before the neural era needed Laplace's trick every day. Without it a sentence with a single unseen word would have had probability zero.

**Sources**

- Bernoulli, J. (1713). *Ars Conjectandi*. Basel.
- Laplace, P.-S. (1814). *Essai philosophique sur les probabilités*. Paris.
- von Bortkiewicz, L. (1898). *Das Gesetz der kleinen Zahlen*. Teubner.

---

← [Temperature scaling](77-temperature-scaling.md) · [All lessons](../README.md) · [Standard error and the law of large numbers](79-standard-error.md) →
