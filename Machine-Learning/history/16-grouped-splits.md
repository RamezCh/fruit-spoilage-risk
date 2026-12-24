# Who is being tested, the disease or the patient?

**The lesson:** [Grouped splits and leakage checks](../lessons/16-grouped-splits.md)

**Telephones as doctors.** Around 2010 smartphones and wristbands began to deliver enormous amounts of movement data. Many studies tried to detect Parkinson's disease, depression or sleep disorders from them, often with excellent results.

**The doubt.** In 2017 Sohrab Saeb, Luca Lonini, Arun Jayaraman, David Mohr and Konrad Kording examined how such studies split their data. A large part of them, nearly half, had split *recordings* and not *people*. In a simulation they showed what this does: the model recognises the person and remembers the diagnosis. The error looks much smaller than it is for a new patient.

**The rule they gave.** The test must approximate the use case. If the app is meant for new patients, whole patients belong in the test.

**The same mistake in other fields.** Speech recognition needs new speakers, face recognition new faces, chemistry new families of molecules. Ecologists found that neighbouring places in a forest look alike, so a random split makes maps seem much more precise than they are. They split into blocks on the map.

**Why it survives.** The wrong split gives better numbers, needs no additional column and produces no error message. Nobody has a motive to look for it, except the later user.

**Sources**

- Roberts, D. R., et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography*, 40.
- Saeb, S., et al. (2017). The need to approximate the use-case in clinical machine learning. *GigaScience*, 6.

---

← [Splitting the data in practice](15-splitting-in-practice.md) · [All lessons](../README.md) · [Baseline models](17-baseline-models.md) →
