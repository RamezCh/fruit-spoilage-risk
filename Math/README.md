# The maths behind the project

Eighty-five short lessons, one for every mathematical idea used in this project, from the mean to the bootstrap. Each lesson has a picture and a companion page that tells where the idea came from.

![A boosting model learns a curve tree by tree](images/54-gradient-boosting.gif)

The practice, from cleaning the data to reporting the limits, is next door in [Machine Learning](../Machine-Learning/README.md).

## How to use it

- **In a hurry?** Read *Intuition* and look at the picture.
- **Learning it properly?** Go in order. Every lesson only needs the ones before it, except where it links ahead.
- **Preparing for questions?** Read *In our project* and *Common trap*, then try *Check yourself*.

Each picture says in its corner whether it shows our project data or an illustration.

## All lessons

### Building blocks

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 1 | [Sums, products and argmin](lessons/01-sums-products-and-argmin.md) | Three short signs that replace long sentences: add everything, multiply everything, find the best input. | [Euler picks a Greek letter](history/01-sums-products-and-argmin.md) |
| 2 | [Percentages, percentage points and ratios](lessons/02-percentages-and-ratios.md) | Going from 4 % to 5 % is one point more, but a quarter more. Always say which. | [A tax of one in a hundred](history/02-percentages-and-ratios.md) |
| 3 | [Mean, variance and standard deviation](lessons/03-mean-and-variance.md) | The mean says where the data sit. The standard deviation says how far they usually stray. | [Why astronomers stopped picking their favourite number](history/03-mean-and-variance.md) |
| 4 | [Histograms and the normal distribution](lessons/04-histograms-and-normal-distribution.md) | Sort values into bins and count. If many small independent effects add up, the picture becomes a bell. | [The gambler's formula, the astronomer's curve and the banknote](history/04-histograms-and-normal-distribution.md) |
| 5 | [Quantiles, percentiles and the median](lessons/05-quantiles-and-percentiles.md) | Line everybody up by size and ask who stands at a given place. | [The value in the middle](history/05-quantiles-and-percentiles.md) |
| 6 | [Correlation: Pearson and Spearman](lessons/06-correlation.md) | A number between −1 and 1 that says whether two things rise and fall together. | [Peas, parents and the search for "co-relation"](history/06-correlation.md) |
| 7 | [Ranks and monotone functions](lessons/07-ranks-and-monotone-functions.md) | Keep the order and forget the distances. Many methods need nothing else. | [Counting places instead of measuring](history/07-ranks-and-monotone-functions.md) |
| 8 | [Probability and the Bernoulli distribution](lessons/08-probability-and-bernoulli.md) | A coin with a chance p of landing on "Bad": the simplest random thing, and the basis of our whole model. | [An unfinished game and a posthumous book](history/08-probability-and-bernoulli.md) |
| 9 | [Conditional probability and independence](lessons/09-conditional-probability-and-independence.md) | Zoom in on the cases you know about, then count again. If nothing changes, the two things are independent. | [The interrupted game](history/09-conditional-probability-and-independence.md) |
| 10 | [Expected value and the rules of variance](lessons/10-expected-value.md) | The long-run average of a chance process, and what happens to spread when you add things. | [What is a gamble worth?](history/10-expected-value.md) |
| 11 | [The law of large numbers](lessons/11-law-of-large-numbers.md) | Averages of many independent values settle down at the expected value. | [Twenty years for one theorem](history/11-law-of-large-numbers.md) |
| 12 | [Uniform and log-uniform distributions](lessons/12-uniform-and-log-uniform.md) | Every value equally likely, or every order of magnitude equally likely. | [The dirty first pages](history/12-uniform-and-log-uniform.md) |
| 13 | [Exponential function and logarithm](lessons/13-exponential-and-logarithm.md) | The exponential turns adding into multiplying. The logarithm turns it back. | [Twenty years of calculating to save others the work](history/13-exponential-and-logarithm.md) |
| 14 | [Continuous, smooth and piecewise functions](lessons/14-continuity-and-piecewise-functions.md) | Can you draw it without lifting the pen, and does it have corners? | [Monsters without a slope](history/14-continuity-and-piecewise-functions.md) |
| 15 | [The cosine](lessons/15-cosine.md) | The horizontal position on a turning wheel. It measures agreement between directions and gives a gentle S-shaped descent. | [From the stars to the wheel](history/15-cosine.md) |
| 16 | [Derivative and chain rule](lessons/16-derivative-and-chain-rule.md) | The derivative is the slope at one point. The chain rule multiplies slopes along a chain. | [The bitterest quarrel in mathematics](history/16-derivative-and-chain-rule.md) |
| 17 | [Second derivative, curvature and convexity](lessons/17-second-derivative-and-convexity.md) | The second derivative says how the slope changes. If it is never negative, the function is a bowl with one bottom. | [The engineer who found an inequality](history/17-second-derivative-and-convexity.md) |
| 18 | [Partial derivatives and the gradient](lessons/18-gradient.md) | With many inputs, the gradient is the arrow that points straight uphill. | [A harp, a triangle and flowing heat](history/18-gradient.md) |
| 19 | [Vectors, dot products and matrices](lessons/19-vectors-and-matrices.md) | A vector is a list of numbers with a direction. A matrix is a machine that turns one vector into another. | [From counting rods to a bridge in Dublin](history/19-vectors-and-matrices.md) |
| 20 | [Norms and distances](lessons/20-norms-and-distances.md) | One number for the length of an arrow, and with it a measure of how far apart two things are. | [Taxi drivers in geometry](history/20-norms-and-distances.md) |
| 21 | [Transpose, outer product and elementwise product](lessons/21-outer-and-elementwise-products.md) | Three small operations that turn backpropagation into one line. | [The schoolteacher ahead of his time](history/21-outer-and-elementwise-products.md) |
| 22 | [Eigenvalues and conditioning](lessons/22-eigenvalues-and-conditioning.md) | Every valley has main axes. If one is far steeper than the other, walking down becomes hard. | [Turing measures annoyance](history/22-eigenvalues-and-conditioning.md) |
| 23 | [Floating-point numbers](lessons/23-floating-point-numbers.md) | A computer has a fixed number of digits. Most of the time you do not notice, and sometimes it breaks everything. | [A third of a second](history/23-floating-point-numbers.md) |
| 24 | [Random numbers and seeds](lessons/24-random-numbers-and-seeds.md) | A computer cannot roll dice. It calculates numbers that look random, always the same ones from the same start. | [A roulette wheel in Santa Monica](history/24-random-numbers-and-seeds.md) |
| 25 | [Permutations and counting](lessons/25-permutations-and-counting.md) | How many orders, how many combinations? The numbers explode much faster than we feel. | [Bells, poems and playing cards](history/25-permutations-and-counting.md) |

### Preparing the data

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 26 | [One-hot encoding](lessons/26-one-hot-encoding.md) | Give every category its own on/off switch, so that no false order sneaks in. | [One hot wire among cold ones](history/26-one-hot-encoding.md) |
| 27 | [Skewness and the log transform](lessons/27-skewness-and-log-transform.md) | If a few giants stretch the scale, take the logarithm and everybody becomes visible again. | [Why incomes are not bells](history/27-skewness-and-log-transform.md) |
| 28 | [Standardization](lessons/28-standardization.md) | Measure every input in units of its own spread, so that no input shouts louder than the others. | [From school marks to Box and Cox](history/28-standardization.md) |
| 29 | [Random sampling and stratification](lessons/29-sampling-and-stratification.md) | Draw by chance so that nobody can cheat. Draw within each group so that chance cannot cheat you either. | [The poll that asked two million people and got it wrong](history/29-sampling-and-stratification.md) |
| 30 | [Training, validation and test data](lessons/30-train-validation-test.md) | Learn on one part, choose on a second, and be judged once on a third. | [The prediction that shrank](history/30-train-validation-test.md) |
| 31 | [Cross-validation](lessons/31-cross-validation.md) | Let every part of the data be the mock exam once, then average. | [An idea so obvious that nobody claimed it](history/31-cross-validation.md) |
| 32 | [Duplicates and data leakage](lessons/32-data-leakage.md) | If the test contains something the model has already seen, the score measures memory. | [Tanks, moles and a crisis of trust](history/32-data-leakage.md) |
| 33 | [Interactions](lessons/33-interactions.md) | Sometimes the effect of one thing depends on another thing. | [Potatoes, tea and a book that stopped a field](history/33-interactions.md) |

### Predicting probabilities

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 34 | [Odds, logit and sigmoid](lessons/34-sigmoid-and-logit.md) | The sigmoid squeezes any score into a probability. The logit stretches it back. | [A Belgian, a forgotten curve and a pair of poison doses](history/34-sigmoid-and-logit.md) |
| 35 | [Maximum likelihood](lessons/35-maximum-likelihood.md) | Choose the explanation under which the data you saw are least surprising. | [The student who disliked his textbook](history/35-maximum-likelihood.md) |
| 36 | [Entropy and KL divergence](lessons/36-entropy-and-kl-divergence.md) | Entropy measures how surprised you will be on average. KL divergence measures the price of believing the wrong thing. | [The name that wins every argument](history/36-entropy-and-kl-divergence.md) |
| 37 | [Log loss (binary cross-entropy)](lessons/37-log-loss.md) | You pay for being wrong, and you pay a lot for being confidently wrong. | [Weather, horses and honest experts](history/37-log-loss.md) |
| 38 | [Proper scoring rules](lessons/38-proper-scoring-rules.md) | A fair way of giving points: nobody can gain by saying something other than what they believe. | [How to make forecasters honest](history/38-proper-scoring-rules.md) |
| 39 | [Logistic regression](lessons/39-logistic-regression.md) | Weigh the evidence, add it up, and turn the sum into a probability. | [From dying insects to every hospital](history/39-logistic-regression.md) |
| 40 | [Baselines and the class share](lessons/40-baselines-and-class-share.md) | Before you praise a model, find out how well the laziest possible answer does. | [The tornado that was never forecast](history/40-baselines-and-class-share.md) |

### Neural networks

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 41 | [Neurons, layers and the MLP](lessons/41-neurons-and-layers.md) | Many simple judges, stacked so that later ones judge the opinions of earlier ones. | [The runaway, the machine that would walk, and the long winter](history/41-neurons-and-layers.md) |
| 42 | [The ReLU activation](lessons/42-relu.md) | Let positive numbers through, set negative ones to zero. That one bend is enough. | [The simplest idea arrived last](history/42-relu.md) |
| 43 | [Backpropagation](lessons/43-backpropagation.md) | Send the error backwards through the network and tell every weight its share of the blame. | [The algorithm that was invented again and again](history/43-backpropagation.md) |
| 44 | [Gradient descent, batches and the learning rate](lessons/44-gradient-descent.md) | Feel the slope under your feet, take a step downhill, repeat. | [A note by Cauchy and the birth of learning from noise](history/44-gradient-descent.md) |
| 45 | [Mini-batches and epochs](lessons/45-mini-batches.md) | Ask 64 rows for the way instead of all 1,600. The answer is rough, but you can ask much more often. | [Learning from one example at a time](history/45-mini-batches.md) |
| 46 | [Momentum](lessons/46-momentum.md) | Do not start from zero at every step. Keep rolling. | [The heavy ball from Moscow](history/46-momentum.md) |
| 47 | [Exponential moving averages](lessons/47-moving-averages.md) | A memory that fades: today counts most, yesterday a little less, last month hardly at all. | [From submarines to spare parts](history/47-moving-averages.md) |
| 48 | [Adam and AdamW](lessons/48-adam-and-adamw.md) | Give every weight its own step size, based on how large its slopes usually are. | [A chain of small fixes, and a mistake in every library](history/48-adam-and-adamw.md) |
| 49 | [Weight initialization](lessons/49-weight-initialization.md) | Start with weights that neither whisper nor shout. | [The detour that turned out to be unnecessary](history/49-weight-initialization.md) |
| 50 | [Learning-rate schedules and the cosine](lessons/50-cosine-schedule.md) | Take big steps while you are far away and small ones when you are close. | [Cooling metal, falling stairs and warm restarts](history/50-cosine-schedule.md) |

### Trees and boosting

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 51 | [Decision trees](lessons/51-decision-trees.md) | Twenty questions: each answer cuts the world in two. | [Two teams, one idea, no contact](history/51-decision-trees.md) |
| 52 | [Gini impurity](lessons/52-gini-impurity.md) | How often would two random draws from a box disagree? Good questions make this rare. | [One name, two measures](history/52-gini-impurity.md) |
| 53 | [Taylor approximation and Newton's method](lessons/53-taylor-and-newton.md) | Replace a difficult curve by a simple parabola, and jump straight to its lowest point. | [A method Newton would hardly recognise](history/53-taylor-and-newton.md) |
| 54 | [Gradient boosting](lessons/54-gradient-boosting.md) | Build a team in which each new member only repairs what the team still gets wrong. | [A bet about weak students](history/54-gradient-boosting.md) |
| 55 | [Gradient descent in function space](lessons/55-functional-gradient-descent.md) | Do not adjust weights. Adjust the predictions themselves, and let a tree carry out the correction. | [Two views of the same machine](history/55-functional-gradient-descent.md) |
| 56 | [Leaf values and split gain](lessons/56-leaf-values-and-split-gain.md) | How much should a box correct, and is it worth cutting it in two? | [A competition and a clever formula](history/56-leaf-values-and-split-gain.md) |
| 57 | [Shrinkage](lessons/57-shrinkage.md) | Trust every new tree only a little. | [The baseball players and the shocking theorem](history/57-shrinkage.md) |
| 58 | [Histogram binning](lessons/58-histogram-binning.md) | Sort values into a few boxes and only try cuts between boxes. | [How to grow a tree on a mountain of data](history/58-histogram-binning.md) |
| 59 | [Averaging models and random features](lessons/59-averaging-and-feature-subsampling.md) | A group is wise if its members make different mistakes. So make them different on purpose. | [The weight of an ox](history/59-averaging-and-feature-subsampling.md) |

### Generalizing instead of memorizing

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 60 | [Risk and generalization](lessons/60-risk-and-generalization.md) | We want to be good on all future rows, but we can only measure the rows we have. | [What can be learned at all?](history/60-risk-and-generalization.md) |
| 61 | [Overfitting, bias and variance](lessons/61-bias-and-variance.md) | Too simple misses the pattern. Too flexible learns the noise. | [From Occam's razor to the double descent](history/61-bias-and-variance.md) |
| 62 | [Bayes' rule and priors](lessons/62-bayes-rule-and-priors.md) | Start with what you believed, multiply by what the evidence says, and you get what you should believe now. | [The papers of a dead minister](history/62-bayes-rule-and-priors.md) |
| 63 | [Weight decay and the L2 penalty](lessons/63-weight-decay.md) | Every weight pays rent for being large, so only useful ones stay large. | [Three inventions of the same rubber band](history/63-weight-decay.md) |
| 64 | [Dropout](lessons/64-dropout.md) | Send random team members home during practice, so that nobody becomes irreplaceable. | [Bank tellers, conspiracies and sex](history/64-dropout.md) |
| 65 | [Early stopping](lessons/65-early-stopping.md) | Watch the mock exam while you study, and stop when it no longer improves. | [The laziest good idea in machine learning](history/65-early-stopping.md) |
| 66 | [Label noise](lessons/66-label-noise.md) | Teach with some wrong answers and see who learns the rule and who learns the mistakes. | [Wrong labels, from noisy channels to ImageNet](history/66-label-noise.md) |
| 67 | [Learning curves](lessons/67-learning-curves.md) | Does the model need more data, or a better idea? | [Nonsense syllables and aeroplanes](history/67-learning-curves.md) |
| 68 | [Random search](lessons/68-random-search.md) | If you do not know which knob matters, turn all of them at random. | [Why throwing darts beats a tidy grid](history/68-random-search.md) |
| 69 | [Inductive bias](lessons/69-inductive-bias.md) | Where the data are silent, the method speaks. | [The chicken that trusted the farmer](history/69-inductive-bias.md) |

### Judging the result

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 70 | [Accuracy and error rate](lessons/70-accuracy-and-error-rate.md) | The share of correct answers. Easy to understand, and easy to misunderstand. | [Counting right answers](history/70-accuracy-and-error-rate.md) |
| 71 | [Decision threshold and costs](lessons/71-decision-threshold.md) | The model gives a probability. When to act is a second question, and the answer depends on what mistakes cost. | [Two kinds of mistakes](history/71-decision-threshold.md) |
| 72 | [Confusion matrix, precision, recall and F1](lessons/72-confusion-matrix-and-f1.md) | There are two ways to be right and two ways to be wrong, and they do not cost the same. | [Search engines before the search engine](history/72-confusion-matrix-and-f1.md) |
| 73 | [The harmonic mean](lessons/73-harmonic-mean.md) | The right average for rates. It stays close to the smaller value, and that is why F1 uses it. | [The sound of a string](history/73-harmonic-mean.md) |
| 74 | [ROC curve and AUC](lessons/74-roc-and-auc.md) | How well does the model rank Bad above Good, whatever threshold you choose? | [Is it a bomber or a flock of geese?](history/74-roc-and-auc.md) |
| 75 | [Brier score](lessons/75-brier-score.md) | The squared distance between what you said and what happened. | [The weatherman who wanted honest forecasts](history/75-brier-score.md) |
| 76 | [Calibration and ECE](lessons/76-calibration.md) | When the model says 70 %, it should happen 70 % of the time. | [Honest weathermen, overconfident doctors, overconfident networks](history/76-calibration.md) |
| 77 | [Temperature scaling](lessons/77-temperature-scaling.md) | One knob that makes a model bolder or more modest without changing a single decision. | [What a gas and a chatbot have in common](history/77-temperature-scaling.md) |
| 78 | [Binomial distribution and add-one smoothing](lessons/78-binomial-and-smoothing.md) | How many hits in n tries? And why "0 of 4" must not be read as "never". | [Will the sun rise tomorrow?](history/78-binomial-and-smoothing.md) |
| 79 | [Standard error and the law of large numbers](lessons/79-standard-error.md) | How far might your average be from the truth, just by luck? | [The most dangerous equation](history/79-standard-error.md) |
| 80 | [Confidence intervals](lessons/80-confidence-intervals.md) | A range built by a method that is right in 95 of 100 cases. | [A confidence trick?](history/80-confidence-intervals.md) |
| 81 | [Bootstrap and confidence intervals](lessons/81-bootstrap.md) | You have only one data set. Pretend it is the world, and draw new ones from it. | [The method with the wrong name and the right idea](history/81-bootstrap.md) |
| 82 | [Paired comparison](lessons/82-paired-comparison.md) | Let both compete under the same conditions and look only at the difference. | [A brewer called Student](history/82-paired-comparison.md) |
| 83 | [Dependent rows and effective sample size](lessons/83-dependent-rows.md) | A thousand rows that resemble each other can be worth less than a hundred independent ones. | [Counting villages instead of people](history/83-dependent-rows.md) |
| 84 | [Permutation importance](lessons/84-permutation-importance.md) | Shuffle one input and see how much the model suffers. | [Shuffling, from a cup of tea to black boxes](history/84-permutation-importance.md) |
| 85 | [Computational cost and big O](lessons/85-computational-cost.md) | Not how long it takes, but how the time grows. | [From a Persian name to a million-dollar question](history/85-computational-cost.md) |

## About the history pages

Each page lists the original papers and books. The main dates and stories were looked up online for these topics: [Eigenvalues and conditioning](history/22-eigenvalues-and-conditioning.md), [Floating-point numbers](history/23-floating-point-numbers.md), [Random numbers and seeds](history/24-random-numbers-and-seeds.md), [Cross-validation](history/31-cross-validation.md), [Odds, logit and sigmoid](history/34-sigmoid-and-logit.md), [Log loss (binary cross-entropy)](history/37-log-loss.md), [Baselines and the class share](history/40-baselines-and-class-share.md), [The ReLU activation](history/42-relu.md), [Backpropagation](history/43-backpropagation.md), [Exponential moving averages](history/47-moving-averages.md), [Gini impurity](history/52-gini-impurity.md), [Bayes' rule and priors](history/62-bayes-rule-and-priors.md), [Confusion matrix, precision, recall and F1](history/72-confusion-matrix-and-f1.md), [ROC curve and AUC](history/74-roc-and-auc.md), [Confidence intervals](history/80-confidence-intervals.md), [Bootstrap and confidence intervals](history/81-bootstrap.md), [Paired comparison](history/82-paired-comparison.md). The other pages were written from general knowledge and have not been checked line by line, so check a date before you quote it.

[Back to the project](../README.md)
