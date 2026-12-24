# A garden hose, and a summer job

**The lesson:** [Preprocessing pipelines](../lessons/14-preprocessing-pipelines.md)

**The hose.** In 1964 Doug McIlroy at Bell Labs wrote a memo: programs should be coupled "like garden hose", screw on another piece when it is needed. In 1973 Ken Thompson built the idea into Unix in a single night, as the story goes. The sign for it is `|`. Small programs that do one thing well, connected in a row: it became a philosophy.

**A summer project.** In 2007 the student David Cournapeau began a toolbox for machine learning as part of Google's *Summer of Code*. The name **scikit-learn** comes from "SciPy toolkit". From 2010 a team at the French research institute INRIA around Fabian Pedregosa, Gaël Varoquaux, Alexandre Gramfort and Vincent Michel took over and published the first official version.

**The quiet strength.** The library did not become a standard because of new algorithms but because of its order. Everything has the same few verbs: `fit`, `predict`, `transform`. So hundreds of methods can be exchanged and put in a row. In 2013 the team published a paper about this design alone.

**The error it prevents.** In 2023 Sayash Kapoor and Arvind Narayanan collected cases of data leakage from 17 fields of science that together affected about 300 papers. Preparation on the entire data set before the split is one of the classic types on their list.

**Sources**

- Buitinck, L., et al. (2013). API design for machine learning software: experiences from the scikit-learn project. *ECML PKDD Workshop*.
- Kapoor, S., & Narayanan, A. (2023). Leakage and the reproducibility crisis in machine-learning-based science. *Patterns*, 4.
- Pedregosa, F., et al. (2011). Scikit-learn: machine learning in Python. *JMLR*, 12.

---

← [Feature engineering](13-feature-engineering.md) · [All lessons](../README.md) · [Splitting the data in practice](15-splitting-in-practice.md) →
