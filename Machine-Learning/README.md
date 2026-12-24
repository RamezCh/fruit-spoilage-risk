# Machine learning behind the project

Fifty-two short lessons, one for every machine learning idea used in this project, from the first look at the data to the honest report. Each lesson has a picture and a companion page with a story from its history.

The formulas live next door in [Math](../Math/README.md). Here you find the practice: what to do, why, how it looks in code, and what happened in our project.

![A network learns: the border bends around the points](images/21-training-loop.gif)

## How to use it

- **New to machine learning?** Go in order. The first group needs no formulas.
- **Preparing for questions?** Read *In our project* and *Common trap*, then try *Check yourself*.
- **Want the maths?** Follow the link at the top of a lesson.

Each picture says in its corner whether it shows our project data or an illustration.

**Extra experiments.** Some lessons show results marked as *Extra experiment (not in the notebook)*. We ran them only for these lessons, on the same data and with the selected models. They were not used for any decision in the project. You can repeat them with [`extra_experiments.py`](extra_experiments.py).

## All lessons

### What machine learning is

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 1 | [Learning from examples](lessons/01-learning-from-examples.md) | Do not write the rules. Show the machine enough cases and let it find the rules. | [The computer that beat its programmer](history/01-learning-from-examples.md) |
| 2 | [Supervised learning](lessons/02-supervised-learning.md) | Learning with a teacher: every example comes with the right answer. | [Three kinds of iris on a Canadian peninsula](history/02-supervised-learning.md) |
| 3 | [Classification](lessons/03-classification.md) | Which of the given boxes does this case belong to? | [Reading a million envelopes](history/03-classification.md) |
| 4 | [Features, target and rows](lessons/04-features-and-target.md) | A table is all the machine sees of the world: one row per case, one column per clue. | [Eleven measurements to recognise a man](history/04-features-and-target.md) |
| 5 | [Training and prediction](lessons/05-training-and-prediction.md) | First the model studies, then it works. Two phases with different rules. | [The comet that kept its appointment](history/05-training-and-prediction.md) |
| 6 | [Parameters and hyperparameters](lessons/06-parameters-and-hyperparameters.md) | What the model learns by itself, and what you have to decide beforehand. | [The knobs above the knobs](history/06-parameters-and-hyperparameters.md) |
| 7 | [The workflow of a project](lessons/07-project-workflow.md) | Question, data, split, baseline, model, tuning, one honest test. In this order. | [How a car maker, a computer company and an insurer agreed](history/07-project-workflow.md) |

### Getting the data right

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 8 | [Labels and ground truth](lessons/08-ground-truth.md) | The model learns what the labels say, not what is true. Always ask who wrote the labels, and how. | [Fifty thousand strangers and three million pictures](history/08-ground-truth.md) |
| 9 | [Exploratory data analysis](lessons/09-exploratory-data-analysis.md) | Look before you calculate. A few simple plots find what no score will tell you. | [The lady with the diagram, and the dinosaur](history/09-exploratory-data-analysis.md) |
| 10 | [Data cleaning](lessons/10-data-cleaning.md) | Repair what is clearly wrong, and write down every repair. | [A spacecraft lost to a unit](history/10-data-cleaning.md) |
| 11 | [Duplicate rows](lessons/11-duplicate-rows.md) | A copy in the test set is an exam question the student has already seen. | [The same person, twice, in the book of life](history/11-duplicate-rows.md) |
| 12 | [Class balance](lessons/12-class-balance.md) | If one class is rare, a lazy model looks brilliant. Check the shares first. | [A few dark spots on an X-ray](history/12-class-balance.md) |
| 13 | [Feature engineering](lessons/13-feature-engineering.md) | Present the clues in a form that this model can use. | [From hand-made clues to learned ones](history/13-feature-engineering.md) |
| 14 | [Preprocessing pipelines](lessons/14-preprocessing-pipelines.md) | Pack all preparation steps and the model into one object, so that nothing can be forgotten or mixed up. | [A garden hose, and a summer job](history/14-preprocessing-pipelines.md) |
| 15 | [Splitting the data in practice](lessons/15-splitting-in-practice.md) | Decide who may see what before you train anything. | [A sealed envelope for speech recognition](history/15-splitting-in-practice.md) |
| 16 | [Grouped splits and leakage checks](lessons/16-grouped-splits.md) | Rows that belong together must stay together, or the exam contains the homework. | [Who is being tested, the disease or the patient?](history/16-grouped-splits.md) |

### Simple models first

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 17 | [Baseline models](lessons/17-baseline-models.md) | The simplest answer that could work. Everything else has to beat it. | [Very simple rules, and a worrying analysis](history/17-baseline-models.md) |
| 18 | [Linear models](lessons/18-linear-models.md) | Weigh each clue, add everything up, decide. One straight border, easy to read. | [The robust beauty of improper models](history/18-linear-models.md) |

### Neural networks in practice

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 19 | [The multilayer perceptron (MLP)](lessons/19-multilayer-perceptron.md) | Several layers of simple units. Each layer makes new clues out of the clues of the layer before. | [A machine learns to read aloud](history/19-multilayer-perceptron.md) |
| 20 | [Hidden representations](lessons/20-hidden-representations.md) | Inside the network the data are rearranged until a straight cut is enough. | [Family trees, cats and queens](history/20-hidden-representations.md) |
| 21 | [The training loop](lessons/21-training-loop.md) | Guess, measure, trace the blame, adjust. A few lines of code, repeated thousands of times. | [Forty neurons, a bomber and a maze](history/21-training-loop.md) |
| 22 | [Automatic differentiation](lessons/22-automatic-differentiation.md) | You write the forward calculation. The computer derives all slopes by itself. | [The most useful tool nobody noticed](history/22-automatic-differentiation.md) |
| 23 | [Tuning the learning rate](lessons/23-learning-rate-tuning.md) | The one knob you should always turn first. Try powers of ten or three. | [ImageNet before the coffee break](history/23-learning-rate-tuning.md) |
| 24 | [Choosing an optimizer](lessons/24-choosing-an-optimizer.md) | Fast start or careful finish? Compare each one at its own best rate. | [A crowded valley](history/24-choosing-an-optimizer.md) |
| 25 | [Network size and capacity](lessons/25-network-size.md) | Too small cannot express the rule. Larger costs time and needs brakes. | [With four parameters I can fit an elephant](history/25-network-size.md) |
| 26 | [Training mode and evaluation mode](lessons/26-training-and-evaluation-mode.md) | Some parts of a network behave differently while learning. Remember to switch. | [The layer with two faces](history/26-training-and-evaluation-mode.md) |

### Trees and boosting in practice

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 27 | [Trees as readable models](lessons/27-trees-as-explanations.md) | A small tree is a model you can print, discuss and doubt. | [What the soybean doctor could not explain](history/27-trees-as-explanations.md) |
| 28 | [Ensembles](lessons/28-ensembles.md) | Many models that make different mistakes are better than one good one. | [The marquis and the majority](history/28-ensembles.md) |
| 29 | [Gradient boosting in practice](lessons/29-boosting-in-practice.md) | Five settings, sensible defaults, early stopping. Often the best first choice for tables. | [The workhorse in the engine room](history/29-boosting-in-practice.md) |
| 30 | [Trees and networks on tables](lessons/30-trees-and-networks-on-tables.md) | Networks rule pictures and text. For tables, trees are still hard to beat. | [Deep learning is not all you need](history/30-trees-and-networks-on-tables.md) |

### Generalizing and tuning

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 31 | [Overfitting](lessons/31-overfitting.md) | Learning the homework by heart instead of the subject. | [When Google caught the flu](history/31-overfitting.md) |
| 32 | [Underfitting](lessons/32-underfitting.md) | The model is too simple, or too tightly reined, to grasp the pattern. More data will not help. | [Lord Kelvin's young earth](history/32-underfitting.md) |
| 33 | [The regularization toolbox](lessons/33-regularization-toolbox.md) | Many brakes, one purpose: prefer the simpler explanation. | [The network that memorized noise](history/33-regularization-toolbox.md) |
| 34 | [Overconfidence](lessons/34-overconfidence.md) | The decisions stay right, but the probabilities become too extreme. | [99.6 percent sure that this static is a cheetah](history/34-overconfidence.md) |
| 35 | [A stress test with wrong labels](lessons/35-stress-test-with-noise.md) | Damage the training data on purpose and see which method survives. | [A fuselage in a water tank](history/35-stress-test-with-noise.md) |
| 36 | [Hyperparameter tuning](lessons/36-hyperparameter-tuning.md) | Try settings systematically, score them on validation data, and keep count. | [The settings of a world-class player](history/36-hyperparameter-tuning.md) |
| 37 | [Model selection](lessons/37-model-selection.md) | Choosing among many candidates is a contest with luck in it. Know how much. | [An idea on the morning train](history/37-model-selection.md) |
| 38 | [How much data is enough?](lessons/38-how-much-data.md) | Train on growing portions and watch the curve. It tells you whether collecting more is worthwhile. | [A billion words and an unreasonable effect](history/38-how-much-data.md) |

### Judging honestly

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 39 | [Choosing a metric](lessons/39-choosing-metrics.md) | First ask what a mistake costs. Then choose the number. | [When a measure becomes a target](history/39-choosing-metrics.md) |
| 40 | [Error analysis](lessons/40-error-analysis.md) | Do not only count the mistakes. Look at them. | [A white mask](history/40-error-analysis.md) |
| 41 | [Using probabilities in practice](lessons/41-probabilities-in-practice.md) | A percentage is only useful if it means what it says, and if somebody acts on it. | [What do you mean by "serious possibility"?](history/41-probabilities-in-practice.md) |
| 42 | [Repeated runs and seeds](lessons/42-repeated-runs.md) | One training run is an anecdote. Ten runs are a result. | [Is seed 3407 all you need?](history/42-repeated-runs.md) |
| 43 | [A fair comparison](lessons/43-fair-comparison.md) | Same data, same effort, same rules. Otherwise you compare the effort and not the methods. | [Improvements that don't add up](history/43-fair-comparison.md) |
| 44 | [Controlled experiments and ablations](lessons/44-controlled-experiments.md) | Change one thing at a time. Otherwise you do not know what helped. | [Twelve sailors with scurvy](history/44-controlled-experiments.md) |
| 45 | [Speed and size](lessons/45-speed-and-size.md) | Training happens rarely, predicting all the time. Count both, and ask whether it matters. | [Three minutes of talking a day](history/45-speed-and-size.md) |

### Understanding models and their limits

| | Lesson | In one sentence | The story |
|---|---|---|---|
| 46 | [Explaining a model](lessons/46-explaining-models.md) | Which clues does it use, and would an expert agree? | [Asthma saves lives, said the machine](history/46-explaining-models.md) |
| 47 | [Probing a model](lessons/47-probing-a-model.md) | Hold everything still, turn one knob, and watch the answer. | [The panda that became a gibbon](history/47-probing-a-model.md) |
| 48 | [Unknown inputs and extrapolation](lessons/48-unknown-inputs.md) | Outside its experience a model still answers, just as confidently. | [Thirty-one degrees Fahrenheit](history/48-unknown-inputs.md) |
| 49 | [Distribution shift](lessons/49-distribution-shift.md) | The world changes, the model does not. Test it on what it has never met. | [Good in the brochure, blind in the hospital](history/49-distribution-shift.md) |
| 50 | [Shortcut learning](lessons/50-shortcut-learning.md) | The model finds the easiest clue that works, not the one you had in mind. | [The horse that could read faces](history/50-shortcut-learning.md) |
| 51 | [Reproducibility](lessons/51-reproducibility.md) | Somebody else presses "Run all" and gets the same result. That somebody may be you, in a year. | [Two detectives in Houston](history/51-reproducibility.md) |
| 52 | [Reporting results and limits](lessons/52-reporting-limits.md) | Say what you found, how sure you are, and where it stops being true. | [A package leaflet for models](history/52-reporting-limits.md) |

## About the history pages

Each page lists the original papers and books. The main facts were looked up online for these topics: [Learning from examples](history/01-learning-from-examples.md), [Duplicate rows](history/11-duplicate-rows.md), [Baseline models](history/17-baseline-models.md), [The training loop](history/21-training-loop.md), [Overfitting](history/31-overfitting.md), [Hyperparameter tuning](history/36-hyperparameter-tuning.md), [Model selection](history/37-model-selection.md), [Using probabilities in practice](history/41-probabilities-in-practice.md), [Explaining a model](history/46-explaining-models.md), [Unknown inputs and extrapolation](history/48-unknown-inputs.md), [Distribution shift](history/49-distribution-shift.md). The other pages were written from general knowledge and have not been checked line by line, so check a date or a number before you quote it.

[Back to the project](../README.md)
