# From hand-made clues to learned ones

**The lesson:** [Feature engineering](../lessons/13-feature-engineering.md)

**Faces in real time.** In 2001 Paul Viola and Michael Jones presented a program that found faces in video on an ordinary computer. Its clues were simple: is the area of the eyes darker than the area of the cheeks? Black and white rectangles in all sizes gave about 180,000 possible features. Boosting selected the few that worked. Soon this was in every digital camera, with a small frame around each face.

**The age of craftsmanship.** Until about 2010 progress in image recognition mainly meant better hand-made features. David Lowe's SIFT was the most famous of them. Experts spent years on a single one. In 2012 Pedro Domingos wrote in a much-read article that features are the most important factor for the success of a project.

**The turn.** In the same year a deep network won the ImageNet competition. It received raw pixels and built its features itself. For pictures, sound and text the craft largely disappeared.

**Not for tables.** With tabular data the opposite is still often true. Many winners of Kaggle competitions report that most of their time went into features, with a boosting model at the end. A column called "CO₂" already has a meaning, which a person can use.

**Sources**

- Domingos, P. (2012). A few useful things to know about machine learning. *Communications of the ACM*, 55(10).
- Lowe, D. G. (2004). Distinctive image features from scale-invariant keypoints. *IJCV*, 60.
- Viola, P., & Jones, M. (2001). Rapid object detection using a boosted cascade of simple features. *CVPR*.

---

← [Class balance](12-class-balance.md) · [All lessons](../README.md) · [Preprocessing pipelines](14-preprocessing-pipelines.md) →
