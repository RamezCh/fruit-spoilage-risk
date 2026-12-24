# When Google caught the flu

**The lesson:** [Overfitting](../lessons/31-overfitting.md)

**A brilliant idea.** In 2008 Google presented *Flu Trends*. People with flu search for symptoms before they see a doctor. From 50 million search terms the engineers picked those that had matched the flu statistics of past years best. The service could report almost immediately what the health authorities published one to two weeks later.

**A warning sign.** The developers themselves reported that they had to remove terms about *high school basketball*. The season happens to run in winter, like the flu. With 50 million candidates and only 1,152 data points, many will fit by pure accident.

**The fall.** In 2009 it missed the swine flu, which did not come in winter. The system was revised. From August 2011 to September 2013 it was too high in 100 of 108 weeks, and at the peak of early 2013 about twice as high as the official figures. In 2015 it was discontinued.

**The analysis.** In 2014 David Lazer and colleagues wrote *The Parable of Google Flu* in *Science*. Two causes: overfitting to a few seasons, and Google's own changes to the search engine, which altered how people search. A simple forecast from the official figures of two weeks before was often better.

**The lesson.** A lot of data is not the same as many independent cases. There were millions of searches, but only a handful of flu seasons.

**Sources**

- Ginsberg, J., et al. (2009). Detecting influenza epidemics using search engine query data. *Nature*, 457.
- Lazer, D., et al. (2014). The parable of Google Flu: traps in big data analysis. *Science*, 343.

---

← [Trees and networks on tables](30-trees-and-networks-on-tables.md) · [All lessons](../README.md) · [Underfitting](32-underfitting.md) →
