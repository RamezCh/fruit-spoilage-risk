# Fruit Spoilage Project: Everything Explained in 3 Levels

Every idea in our notebook and slides, explained three times:

- 🧒 **Kid**: the idea as a small story, no jargon.
- 🧑 **Teenager**: what we did and why, in plain words with our numbers.
- 🧑‍🔬 **Data scientist**: precise, with the maths.

**How to use it:** read the kid and teenager levels straight through once. Then read the data scientist level next to the matching notebook section (given in brackets). Finish with the [likely questions](#likely-questions-from-the-professor) and the [numbers to remember](#numbers-to-remember).

## Contents

1. [The whole project in one minute](#1-the-whole-project-in-one-minute)
2. [Data](#2-data): classification, cleaning, sampling, splitting, cross-validation, leakage, exploring, preprocessing
3. [Predicting probabilities](#3-predicting-probabilities): logit, sigmoid, log loss, baselines
4. [The neural network (MLP)](#4-the-neural-network-mlp): neurons, backpropagation, optimizers, initialization
5. [Gradient boosting](#5-gradient-boosting): trees, residuals, leaf values, settings
6. [Tuning and overfitting](#6-tuning-and-overfitting): search, regularization, label noise, learning curves
7. [Judging the result](#7-judging-the-result): metrics, seeds, bootstrap, calibration, time
8. [Understanding the models](#8-understanding-the-models): importance, inductive bias, limits
9. [Numbers to remember](#numbers-to-remember)
10. [Likely questions from the professor](#likely-questions-from-the-professor)
11. [Glossary](#glossary)

---

## 1. The whole project in one minute

🧒 **Kid.** Fruit in a storage room can go bad. We have little helpers in the room that feel how warm, wet and bright it is, and how much "used air" there is. We taught two computer students to look at those numbers and say "this is fine" or "careful!". One student draws smooth curves. The other asks lots of yes/no questions. Both got almost everything right. Then we found out why: the test was easy, because the answers followed a simple secret rule.

🧑 **Teenager.** We have about 11,000 sensor readings, each labelled `Good` or `Bad`. We trained a neural network and a team of small decision trees ("boosting") to predict the label. Both are right about 99.5 % of the time on readings they never saw. A simple straight-line model gets about 92 %. Boosting makes slightly fewer mistakes and trains much faster. But the labels follow sharp cut-offs, such as "orange and light above about 13 lux means Bad". So we proved that the computer can find that rule. We did not prove that it can predict real rotting.

🧑‍🔬 **Data scientist.** Binary classification, $x=(\text{fruit},T,RH,\text{light},CO_2)\mapsto P(y=1\mid x)$ with $y=1$ for `Bad`. MLP (PyTorch) against histogram gradient boosting (scikit-learn), with logistic regression as a linear reference. Equal search budget, shared 5-fold CV, selection by log loss, 10 seeds, two locked test sets ($n=400$ and $n=3115$). On the large set the error rates are 0.66 % (MLP) and 0.40 % (boosting). The paired bootstrap 95 % interval for the difference is $[+0.08,+0.45]$ percentage points. The label is a noise-free, almost piecewise-constant function of the inputs, so the main limitation is **construct validity** (does the label mean spoilage?), not model quality.

---

## 2. Data

### 2.1 Supervised learning and classification (notebook 1.1)

🧒 **Kid.** You show the computer many cards. The front has numbers, the back says "good" or "bad". After many cards it can guess the back from the front.

🧑 **Teenager.** The numbers on the front are **features** (inputs), the back is the **target** (label). Because the right answers are given during training, it is called *supervised*. Because the answer is one of two categories, it is *binary classification*. If the answer were a number, such as "days until spoiled", it would be *regression*.

🧑‍🔬 **Data scientist.** Given $\mathcal D=\{(x_i,y_i)\}_{i=1}^n$ assumed i.i.d. from $P(X,Y)$, find $f$ minimizing the risk $R(f)=\mathbb E[\ell(Y,f(X))]$. We can only minimize the empirical risk $\hat R(f)=\frac1n\sum_i\ell(y_i,f(x_i))$, so everything about splitting and regularization is about the gap $R(f)-\hat R(f)$.

### 2.2 Cleaning: spelling, duplicates, contradictions (1.2)

🧒 **Kid.** Some cards said "Bad" and some "BAD". That is the same word, so we made them the same. Some cards were exact copies, so we threw the copies away. Otherwise the test could contain a card you had already seen.

🧑 **Teenager.** The raw file has 10,995 rows. 2,880 were exact copies (26 %), leaving 8,115. If a copy sat in both training and test data, the model could simply remember it and look smarter than it is. We also checked for the same inputs with different labels. There were none, which was our first hint that the label follows a fixed rule.

🧑‍🔬 **Data scientist.** Deduplicate *before* splitting, otherwise $P(\text{test row}\in\text{train})>0$ and the test error is biased downwards. Duplicates were not random: the share of `Bad` drops from 48.5 % to 43.7 %, so removing them changes the class prior. Zero contradictions among 8,115 distinct inputs is consistent with $H(Y\mid X)\approx0$, i.e. a Bayes error close to 0. That explains why 99 %+ is possible.

### 2.3 Stratified sampling and random seeds (1.3)

🧒 **Kid.** We take a small bowl from a big pot of soup. We make sure the bowl has the same mix of carrots and peas as the pot. And we write down exactly how we stirred, so anyone can get the same bowl.

🧑 **Teenager.** The assignment prefers 1,000–2,000 rows, so we drew 2,000. **Stratified** means the Good/Bad mix stays the same (about 44 % Bad). The **random seed** (42) is the starting number of the random generator. With the same seed everybody gets the same sample.

🧑‍🔬 **Data scientist.** Sampling within each class with a fixed fraction removes the between-class component of sampling variance: the class share is fixed up to rounding instead of having variance $\pi(1-\pi)/n$.

### 2.4 Train, validation and test (1.3)

🧒 **Kid.** Homework, practice test, real exam. You learn from homework, check yourself with the practice test, and see the real exam only once, at the end.

🧑 **Teenager.** Our 2,000 rows became 1,600 for development and 400 for the **test**, which stays locked. The rows outside the sample were useful too: 3,000 for "would more data help?" and 3,115 as a **second, bigger exam** (`big_test`). Why bigger? If a model makes under 1 % mistakes, 400 questions contain only two or three of them. You cannot rank two students on two or three mistakes.

🧑‍🔬 **Data scientist.** Selecting the best of $K$ models by a score makes that score optimistic: $\mathbb E[\min_k\hat R_k]\le\min_k\mathbb E[\hat R_k]$. So an untouched test set is needed. Precision of an estimated error rate $\hat e$: $SE=\sqrt{e(1-e)/n}$. For $e=0.005$ this is $0.0035$ at $n=400$, almost as large as $e$ itself, and $0.0013$ at $n=3115$.

### 2.5 Cross-validation (1.3)

🧒 **Kid.** Five friends share a cake cut in five pieces. Five times, a different piece is the practice test and the other four are for learning. Every piece gets its turn.

🧑 **Teenager.** One practice test could be lucky. With **5-fold cross-validation** we get five scores and look at their average *and* how much they differ. Every model uses the same five folds, so nobody gets an easier test.

🧑‍🔬 **Data scientist.** $\widehat{CV}=\frac1K\sum_{k}\frac{1}{|V_k|}\sum_{i\in V_k}\ell(y_i,\hat f^{(-k)}(x_i))$ with $K=5$, so 1,280 rows train and 320 validate. We report the sd over folds or the standard error $sd/\sqrt5$. Fold scores are correlated because training sets overlap, so this SE is only approximate. Folds are stratified and identical for all models, which makes comparisons paired.

### 2.6 Leakage and grouped folds (3.2)

🧒 **Kid.** If the practice questions are almost the same as the homework, a high score does not mean you understood. So we put look-alike questions into the same pile.

🧑 **Teenager.** Exact copies were gone, but 64 % of the development rows still shared fruit, temperature, humidity and light with another row and differed only in CO₂. We repeated the test with such look-alikes kept together (**grouped folds**). The scores did not drop (boosting 99.3 % → 99.5 %, MLP 99.4 % → 99.7 %). So this kind of copying is not the reason for our high scores.

🧑‍🔬 **Data scientist.** Leakage is any information in training that would be unavailable at prediction time. Two measures: (1) preprocessing parameters are estimated on the training part of each fold only; (2) `StratifiedGroupKFold` with groups defined by $(\text{fruit},T,RH,\text{light})$. This does **not** exclude autocorrelation within recording sessions, because the file has neither timestamps nor session IDs.

### 2.7 Exploring the data (1.4)

🧒 **Kid.** Before playing, we look at the pieces. We saw that the "wetness" helper almost always shouts the same number. Maybe it cannot count any higher.

🧑 **Teenager.** What we saw:
- 68 % of rows show exactly 95 % humidity, the highest value in the file. That looks like a sensor at its limit (**saturation**).
- All temperatures are 21–27 °C. That is a warm room, not a fridge.
- CO₂ alone looks useless, but within one fruit it matters: *low* CO₂ is bad for bananas, *high* CO₂ is bad for pineapples. When the effect of one input depends on another, it is called an **interaction**.

🧑‍🔬 **Data scientist.** Spearman's $\rho$ is Pearson's correlation of the ranks, so it measures *monotone marginal* association. For CO₂ and risk $\rho\approx0$ although $I(Y;CO_2\mid\text{fruit})>0$: the conditional effects have opposite signs and cancel. A model that is additive on the logit scale without a fruit×CO₂ term cannot represent this. Exploration used only the 1,600 development rows.

### 2.8 Preprocessing: one-hot, logarithm, standardizing (3.1)

🧒 **Kid.** Computers like numbers, so each fruit gets its own light switch: "banana on, others off". And we make all numbers about the same size, so a loud one does not drown out the quiet ones.

🧑 **Teenager.**
- **One-hot encoding:** four columns, one per fruit, exactly one is 1. Writing banana=1, orange=2 would wrongly say that an orange is "twice a banana".
- **Logarithm for light:** most values are under 20 lux, a few above 90. The log squeezes the large ones.
- **Standardizing:** subtract the mean, divide by the spread. CO₂ (hundreds) and temperature (twenties) then have similar size.

That gives 4 + 4 = 8 inputs.

🧑‍🔬 **Data scientist.** $x'=(x-\hat\mu_{train})/\hat\sigma_{train}$, and for light first $\log(1+x)$. Scaling improves the conditioning of the loss surface for gradient methods and makes weight decay act comparably on all inputs. Trees are invariant to strictly monotone transformations of a feature (up to binning and the exact position of split points), so using the same matrix for boosting does no harm and keeps the comparison simple.

---

## 3. Predicting probabilities

### 3.1 Probability, logit and sigmoid (2.1)

🧒 **Kid.** The weather lady says "70 % rain", not just "rain". Our computer also says how sure it is.

🧑 **Teenager.** Inside, the model calculates a score that can be any number. The **sigmoid** squeezes it into 0 to 1. Score 0 becomes 50 %, a large positive score is close to 100 %, a large negative one close to 0 %.

🧑‍🔬 **Data scientist.** $p=\sigma(z)=\dfrac{1}{1+e^{-z}}$, inverse $z=\log\dfrac{p}{1-p}$ (log-odds, "logit"), derivative $\sigma'(z)=\sigma(z)(1-\sigma(z))$. The network outputs the logit and the loss applies the sigmoid (`BCEWithLogitsLoss`), which is numerically stable. Boosting is also additive on the logit scale.

### 3.2 Log loss (binary cross-entropy) (2.1)

🧒 **Kid.** If you say "I am totally sure!" and you are wrong, you lose many points. If you say "hmm, maybe" and you are wrong, you lose only a few.

🧑 **Teenager.** **Accuracy** only counts right or wrong. **Log loss** also looks at confidence. If the truth is Bad: saying 90 % costs 0.11, saying 50 % costs 0.69, saying 1 % costs 4.6. Smaller is better. We choose models by log loss because a warning system should know how sure it is, and because accuracy is almost the same for all our good models.

🧑‍🔬 **Data scientist.** With $y_i\sim\text{Bernoulli}(p_i)$ the likelihood is $\prod_i p_i^{y_i}(1-p_i)^{1-y_i}$, and minus the mean log is
$$L=-\frac1n\sum_i\big[y_i\log p_i+(1-y_i)\log(1-p_i)\big].$$
**Gradient with respect to the logit:**
$$\frac{\partial\ell}{\partial z}=\frac{\partial\ell}{\partial p}\frac{\partial p}{\partial z}=\Big(-\frac yp+\frac{1-y}{1-p}\Big)p(1-p)=p-y,\qquad\frac{\partial^2\ell}{\partial z^2}=p(1-p).$$
Both methods are driven by $p-y$. **Proper scoring rule:** if the true probability is $q$, the expected loss is $-q\log p-(1-q)\log(1-p)=H(q)+KL(q\|p)$, minimal exactly at $p=q$.

### 3.3 Baselines: majority class and logistic regression (3.2)

🧒 **Kid.** Before cheering, ask how well a lazy student does who always writes "good".

🧑 **Teenager.** Always answering "Good" gives 56 %. **Logistic regression**, which draws one straight border, gives about 92 %. Our two real methods reach above 99 %. So one straight line for all fruits is not enough. If we let **every fruit have its own line**, the same simple model jumps to about 99 %. Warm is risky for oranges and pineapples but good for bananas, and one shared line cannot say both.

🧑‍🔬 **Data scientist.** Logistic regression: $z=w^\top x+b$, convex loss, 9 parameters (8 weights and a bias), a linear decision boundary in the transformed inputs. scikit-learn adds a mild L2 penalty by default ($C=1$). CV log loss: majority 0.685 (the entropy of the class prior), logistic regression 0.269, untuned boosting 0.025, untuned MLP 0.044. Adding the 16 products fruit indicator × scaled sensor (24 inputs, 25 parameters) gives every fruit its own slopes: CV accuracy 0.916 → 0.986, log loss 0.269 → 0.067; on the 3,115-row test set 91.8 → 99.0 %, 256 → 31 mistakes, 3 missed `Bad` rows and 28 false alarms. The test-set check was added after the test sets had been opened and nothing was selected with it. Most of the apparent nonlinearity is therefore the fruit × sensor interaction; trees and MLP learn it without being told.

---

## 4. The neural network (MLP)

### 4.1 Neurons, layers and ReLU (2.2)

🧒 **Kid.** Imagine rows of children. Each listens to everyone in the row before, makes a small calculation and whispers the result on. The last child says the answer.

🧑 **Teenager.** Each **neuron** multiplies its inputs by **weights**, adds a **bias** and passes the result through a bend called **ReLU**: negative becomes 0, positive stays. Without the bend, many layers together would still be one straight line. Our final network has two hidden layers of 64 neurons and 4,801 adjustable numbers. The name: **m**ulti-**l**ayer **p**erceptron.

🧑‍🔬 **Data scientist.** $a^{(0)}=x$, $z^{(\ell)}=W^{(\ell)}a^{(\ell-1)}+b^{(\ell)}$, $a^{(\ell)}=\max(0,z^{(\ell)})$, output $p=\sigma(z^{(\Lambda)})$. Parameters: $(8\cdot64+64)+(64\cdot64+64)+(64+1)=576+4160+65=4801$. A ReLU network is a continuous, piecewise linear function; wide enough networks approximate any continuous function on a compact set.

### 4.2 Gradient descent and backpropagation (2.2)

🧒 **Kid.** You stand on a foggy hill and want to reach the valley. You feel with your foot which way goes down, take a small step, and repeat.

🧑 **Teenager.** The height of the hill is the loss. The **gradient** tells for every weight whether to turn it up or down. **Backpropagation** is the bookkeeping: it starts with the mistake at the end and works out, layer by layer backwards, how much each weight contributed.

🧑‍🔬 **Data scientist.** Define $\delta^{(\ell)}=\partial\ell/\partial z^{(\ell)}$. Then
$$\delta^{(\Lambda)}=p-y,\qquad\delta^{(\ell)}=\big(W^{(\ell+1)\top}\delta^{(\ell+1)}\big)\odot\mathbb 1[z^{(\ell)}>0],\qquad\frac{\partial\ell}{\partial W^{(\ell)}}=\delta^{(\ell)}a^{(\ell-1)\top},\quad\frac{\partial\ell}{\partial b^{(\ell)}}=\delta^{(\ell)}.$$
It is reverse-mode automatic differentiation: all partial derivatives cost only a small constant multiple of one forward pass.

### 4.3 Learning rate, batches and epochs (3.3)

🧒 **Kid.** Steps that are too tiny take forever. Steps that are too big jump over the valley.

🧑 **Teenager.** The **learning rate** is the step size. A **batch** is a handful of rows (64 for us) used for one step. An **epoch** is one trip through all training rows. Small batches make the steps a bit wobbly, but fast.

🧑‍🔬 **Data scientist.** $\theta\leftarrow\theta-\eta\,\frac1{|B|}\sum_{i\in B}\nabla\ell_i(\theta)$. The mini-batch gradient is unbiased with variance $\propto1/|B|$. For a quadratic with largest curvature $\lambda_{max}$, plain gradient descent diverges when $\eta>2/\lambda_{max}$. This is why the rates 0.1–0.3 make Adam unstable in our figure: the validation curve of AdamW at 0.1 jumps by more than a factor of ten.

### 4.4 Optimizers: SGD, momentum, Adam, AdamW (3.3)

🧒 **Kid.** Four ways down the hill. One walks. One rolls like a ball and gathers speed. One has smart shoes that take small steps on steep ground and big steps on flat ground. The last has the smart shoes and also keeps its backpack light.

🧑 **Teenager.**
- **SGD** follows the slope of the current batch.
- **Momentum** remembers earlier steps and rolls on.
- **Adam** gives every weight its own step size.
- **AdamW** is Adam that also shrinks all weights a little at each step.

We tested six learning rates for *each*. A single shared rate would be unfair, because each optimizer likes a different one. Result: Adam learns fastest (15 epochs to a loss below 0.05, SGD needs 30), but it overfits later. At the end the differences are smaller than the wobble between folds, so there is **no clear winner**. We chose AdamW with small rates and early stopping.

🧑‍🔬 **Data scientist.**
- SGD: $\theta_{t+1}=\theta_t-\eta g_t$
- Momentum: $v_{t+1}=\mu v_t+g_t,\ \theta_{t+1}=\theta_t-\eta v_{t+1}$. For a constant gradient $v\to g/(1-\mu)$, so the effective rate is $\eta/(1-\mu)$. With $\mu=0.9$ that is $10\eta$, which is why SGD at 0.1 and momentum at 0.01 have nearly identical curves.
- Adam: $m_t=\beta_1m_{t-1}+(1-\beta_1)g_t$, $s_t=\beta_2s_{t-1}+(1-\beta_2)g_t^2$, bias correction $\hat m_t=m_t/(1-\beta_1^t)$, $\hat s_t=s_t/(1-\beta_2^t)$, step $-\eta\hat m_t/(\sqrt{\hat s_t}+\epsilon)$.
- AdamW: additionally $-\eta\lambda\theta_t$, outside the adaptive scaling. In Adam with an L2 term, $\lambda\theta$ enters $g_t$ and is divided by $\sqrt{\hat s_t}$, so weights with large gradients are regularized *less*. For plain SGD, L2 and weight decay are equivalent.

Final validation loss at the best rate: SGD 0.022, momentum 0.022, Adam 0.034, AdamW 0.029; fold sd about 0.025.

### 4.5 Weight initialization (3.3)

🧒 **Kid.** In the whispering game, if everyone whispers too softly, nothing arrives. If everyone shouts, the last child only hears noise. If everyone says exactly the same thing, you do not need many children.

🧑 **Teenager.** The weights need starting values. All **zeros**: every neuron does the same and the network never learns. **Too large**: numbers explode, especially in deep networks (loss above 40 with 8 layers). **Xavier** and **He** choose just the right size. With 2 layers it hardly matters. With 8 layers Xavier and He learn faster at the start (loss 0.025 against 0.048 for the PyTorch default after 5 epochs).

🧑‍🔬 **Data scientist.** For independent zero-mean weights, $\operatorname{Var}(z^{(\ell)})=n_{in}\operatorname{Var}(w)\,\mathbb E[(a^{(\ell-1)})^2]$. With ReLU and symmetric $z$, $\mathbb E[a^2]=\tfrac12\operatorname{Var}(z)$, so the variance is multiplied by $\tfrac12n_{in}\operatorname{Var}(w)$ per layer.
- **He:** set the factor to 1: $\operatorname{Var}(w)=2/n_{in}$.
- **Xavier:** $\operatorname{Var}(w)=2/(n_{in}+n_{out})$, a compromise between the forward and backward pass for near-linear activations. With equal widths the ReLU factor is $\tfrac12$.
- **PyTorch default:** $U(-1/\sqrt{n_{in}},1/\sqrt{n_{in}})$, so $\operatorname{Var}(w)=1/(3n_{in})$ and the factor is $\tfrac16$ per layer.
- **$N(0,1)$ with width 32:** factor 16 per layer, exponential growth.
- **Zeros:** hidden activations are 0 and $W^{(\ell+1)\top}\delta=0$, so all weight gradients vanish. Only the output bias learns, i.e. the class prior: loss 0.685.

---

## 5. Gradient boosting

### 5.1 Decision trees and thresholds (1.5, 2.3)

🧒 **Kid.** It is the game "20 questions": Is it an orange? Is it brighter than 13? Then: careful!

🧑 **Teenager.** A **decision tree** asks yes/no questions with a cut-off (**threshold**). The end points are called **leaves**. A tiny tree per fruit with at most four leaves already labels 97–100 % of the rows correctly. For oranges *one* question about light is enough. This was our big clue that the labels come from simple rules.

🧑‍🔬 **Data scientist.** A tree is $T(x)=\sum_jw_j\mathbb 1[x\in R_j]$ with axis-parallel rectangles $R_j$. Fitted depth-2 accuracy on the development rows: banana 96.9 %, orange 100 %, pineapple 100 %, tomato 97.5 %. These are *training* accuracies and serve as a description of the label, not as a performance estimate.

### 5.2 Boosting: learning from what is still wrong (2.3)

🧒 **Kid.** The first student guesses. The second only corrects the first one's mistakes. The third corrects what is still wrong. Together they are very good, although each one is simple.

🧑 **Teenager.** Boosting starts with one guess for everybody (the average). Then it adds small trees one after another. Each new tree is trained on the remaining errors, "truth minus prediction". Every correction is made a bit smaller (**shrinkage**), so no single tree can take over. Our final models use a few dozen trees (69 in the one we inspected).

🧑‍🔬 **Data scientist.** $F_0=\log\frac{\bar y}{1-\bar y}$, $F_m=F_{m-1}+\nu T_m$. The negative functional gradient at $x_i$ is the pseudo-residual $r_i=-\partial\ell/\partial F=y_i-p_i$, so fitting $T_m$ to $r_i$ is steepest descent in function space, projected onto the set of small trees.

*Boosting is not bagging.* A random forest averages independent deep trees and mainly reduces variance. Boosting adds dependent shallow trees and mainly reduces bias, so it *can* overfit when there are too many trees.

### 5.3 Leaf values, splits and histograms (2.3)

🧒 **Kid.** Each group at the end of the questions votes on how much to correct. Small groups are not allowed to shout too loudly.

🧑 **Teenager.** For every possible question the algorithm calculates how much the error would shrink, and takes the best one. To be fast, it sorts values into at most 255 boxes (a **histogram**) and only tries borders between boxes.

🧑‍🔬 **Data scientist.** Second-order Taylor expansion with $g_i=p_i-y_i$, $h_i=p_i(1-p_i)$. For leaf $j$ with $G_j=\sum g_i$, $H_j=\sum h_i$ minimize
$$G_jw+\tfrac12(H_j+\lambda)w^2\ \Rightarrow\ w_j^*=-\frac{G_j}{H_j+\lambda},\qquad\text{value}=-\tfrac12\frac{G_j^2}{H_j+\lambda}.$$
Hence the split gain, up to a factor ½: $\dfrac{G_L^2}{H_L+\lambda}+\dfrac{G_R^2}{H_R+\lambda}-\dfrac{(G_L+G_R)^2}{H_L+H_R+\lambda}$. This is one Newton step per leaf. Binning reduces the split search per node from all distinct values to at most 255 candidates per feature.

### 5.4 Boosting settings (3.4, 3.5)

🧒 **Kid.** You can decide how many helpers there are, how many questions each may ask, and how loudly each may speak.

🧑 **Teenager.**

| Setting | Meaning | Our value |
|---|---|---|
| `learning_rate` | how loudly each tree speaks (shrinkage) | 0.24 |
| `max_leaf_nodes` | how many end points per tree | 7 |
| `min_samples_leaf` | rows needed in a leaf | 10 |
| `l2_regularization` | damping of the leaf votes | 0.002 |
| `max_features` | share of features tried per split | 75 % |
| number of trees | decided by early stopping | at most 600 |

🧑‍🔬 **Data scientist.** Shrinkage and the number of trees trade off: roughly, $\nu M$ controls the length of the optimization path. A tree with $J$ leaves has $J-1$ splits and can model interactions of order at most $J-1$. With 3 leaves that is 2, too few for fruit × light × CO₂ × humidity patterns, so 3-leaf configurations were usually worst. With shrinkage 0.05 and 4 leaves the validation loss was still falling at 400 trees.

---

## 6. Tuning and overfitting

### 6.1 Hyperparameter search (3.4)

🧒 **Kid.** Before baking you choose oven heat and time. We tried 24 random recipes for each cake and kept the tastiest.

🧑 **Teenager.** **Parameters** (weights, leaf values) are learned. **Hyperparameters** (learning rate, number of layers) are chosen by us. We tried 24 random combinations per method with the same 5 folds and took the lowest validation log loss. Honest remark: the next best ones were almost as good, so the exact winner is partly luck.

🧑‍🔬 **Data scientist.** Random search covers each individual dimension with 24 distinct values, where a grid would repeat a few. Rates and penalties are sampled log-uniformly. Winners: MLP $0.021\pm0.009$, boosting $0.017\pm0.002$ (mean ± SE). The runners-up lie within about 1 SE (MLP) and 2 SE (boosting). With the same configuration but another early-stopping split the MLP scored 0.046 in the learning-curve experiment. That is large seed variance, and the reason for 10 final seeds.

### 6.2 Overfitting and underfitting (3.5)

🧒 **Kid.** One child learns the answers by heart, including the typing mistakes. Another barely reads the book. Neither does well on new questions.

🧑 **Teenager.** **Overfitting**: great on training data, worse on new data. **Underfitting**: too simple even for the training data (our logistic regression). For our big network the training loss fell to almost 0 while the validation loss rose after about 10 epochs. The surprise: accuracy stayed at 99.4 %. The network did not make more mistakes, it became **too sure** about the few it made.

🧑‍🔬 **Data scientist.** On (almost) separable data the log loss has no finite minimizer: scaling the logits up by $c>1$ keeps reducing the training loss. A misclassified validation row with logit $-m$ then costs about $cm$, so the validation loss grows although the decision boundary hardly moves. Log loss and accuracy can therefore disagree.

*Bias and variance:* logistic regression has high bias (training ≈ validation ≈ 0.27, more data does not help). The MLP has low bias and noticeable variance.

### 6.3 Regularization (2.2, 3.5, 4.7)

🧒 **Kid.** Rules that stop you from learning by heart: do not write too many notes, sometimes practise with a friend missing, stop when practice tests stop improving, and slow down near the end.

🧑 **Teenager.**
- **Weight decay:** pulls all weights towards 0, so the model stays calm.
- **Dropout:** randomly switches off neurons during training, so the network does not rely on single ones.
- **Early stopping:** stop when the score on held-out rows no longer improves, and go back to the best moment.
- **Learning-rate schedule (cosine):** big steps first, tiny steps at the end.

**Explicit** regularization is a rule you add on purpose (weight decay, dropout, tree size). **Implicit** regularization comes from *how* you train (stopping early, small batches, shrinkage).

🧑‍🔬 **Data scientist.**
- Weight decay (for SGD) is MAP estimation with a Gaussian prior: $\min L+\frac\lambda2\|\theta\|^2$.
- Dropout: $\tilde a=a\odot m/(1-q)$, $m_j\sim\text{Bernoulli}(1-q)$; $\mathbb E[\tilde a]=a$, so nothing changes at test time. It can be read as approximate averaging over many thinned networks.
- Early stopping: for a quadratic loss, gradient descent after $t$ steps shrinks the component along an eigenvector with curvature $\kappa$ by $1-(1-\eta\kappa)^t$, against $\kappa/(\kappa+\lambda)$ for ridge. Matching the two gives $\lambda\approx1/(\eta t)$ for small $\eta\kappa$: fewer steps act like a stronger penalty.
- Cosine: $\eta_t=\frac\eta2(1+\cos(\pi t/T))$.
- The number of boosting iterations plays the same role as epochs.

### 6.4 The stress test with wrong labels (3.5)

🧒 **Kid.** We secretly swapped every tenth answer in the homework. A child who learns by heart learns the wrong answers too. A child who looks for the pattern is hardly bothered.

🧑 **Teenager.** Our labels are so clean that overfitting hardly hurts. So we flipped 10 % of the *training* labels and kept the validation labels correct. Without regularization the MLP fell to 97.6 %. With weight decay, dropout or early stopping it was back at about 99.2 %. All four measures together had top accuracy but the *worst* log loss (0.148): too careful is also not ideal.

🧑‍🔬 **Data scientist.** With symmetric noise rate $\varepsilon$, the population minimizer of the training loss is $p^*=(1-\varepsilon)$ for true class 1 and $\varepsilon$ for class 0. On clean labels it costs $-\log(1-\varepsilon)=-\log0.9\approx0.105$. So about 0.105 is the expected loss of a model that learned the *noisy* distribution perfectly, and early stopping came close (0.119). The noisy training loss of that same model would be $H(0.1)\approx0.325$, which is why training loss lies *above* validation loss in the figure. The argmax decision is unaffected as long as $\varepsilon<0.5$.

For boosting with shrinkage 0.3 and 31 leaves under noise: best at 45 trees (0.124), but 0.329 at 400 trees.

### 6.5 Learning curves (3.6)

🧒 **Kid.** Does more homework still help, or have you already understood?

🧑 **Teenager.** We trained with 100, 200, 400, … up to 4,280 rows. Up to about 800 rows it helps a lot, then the curve flattens. Going far beyond 2,000 rows helped a little, but less than the normal wobble. So **2,000 rows are enough here**. Logistic regression barely improves: it is not short of data, it is the wrong shape.

🧑‍🔬 **Data scientist.** Validation log loss from 1,280 to 4,280 training rows: MLP $0.046\to0.023$, boosting $0.020\to0.017$, both changes smaller than the fold sd. The train–validation gap hardly moves (MLP about $0.021\to0.020$, boosting $0.017\to0.016$) because the training loss falls too.

---

## 7. Judging the result

### 7.1 Metrics (4.1, 4.2)

🧒 **Kid.** There are different ways to count points: how many right, how many bad fruits you missed, and how honest you were about being sure.

🧑 **Teenager.** The **confusion matrix** counts four cases. For boosting on 3,115 rows (average of 10 runs):

| | predicted Good | predicted Bad |
|---|---|---|
| **really Good** | 1,745.5 | 8.5 false alarms |
| **really Bad** | 4.1 **missed** | 1,356.9 |

- **Accuracy:** share of correct answers.
- **Precision:** of all alarms, how many were real? **Recall:** of all real problems, how many did we catch?
- **F1:** combines precision and recall.
- **ROC-AUC:** how well are Bad cases ranked above Good ones? 1 is perfect, 0.5 is guessing.
- **Log loss** and **Brier score:** quality of the probabilities.

Missing a real problem is the expensive mistake. Boosting misses 4 of 1,361, the MLP 10, logistic regression 77.

🧑‍🔬 **Data scientist.** $P=\frac{TP}{TP+FP}$, $R=\frac{TP}{TP+FN}$, $F_1=\frac{2PR}{P+R}=\frac{2TP}{2TP+FP+FN}$. $AUC=P(s(X^+)>s(X^-))+\tfrac12P(\text{tie})$, a pure ranking measure and invariant to monotone transformations, so it says nothing about calibration. Brier: $\frac1n\sum(p_i-y_i)^2$, a bounded proper score, while log loss is unbounded. That is why the MLP/boosting ranking by log loss can flip between test sets: a few confident errors dominate it. Classification uses the threshold 0.5. With costs $c_{FN},c_{FP}$ and calibrated probabilities the optimal threshold is $c_{FP}/(c_{FP}+c_{FN})$.

### 7.2 Seeds, standard deviation and error bars (4.1)

🧒 **Kid.** If you throw one dart and hit the middle, maybe you were lucky. Throw ten.

🧑 **Teenager.** Training contains chance: starting weights, order of rows, which rows are used for stopping. So we trained each final model with **10 seeds** and report mean ± standard deviation. Logistic regression has no bar because it always gives the same result.

🧑‍🔬 **Data scientist.** The sd over seeds measures *training* randomness given fixed development and test data. It does **not** include the uncertainty from the choice of test rows (see bootstrap) or of the development sample. sd describes the spread of single runs; SE $=sd/\sqrt n$ describes the uncertainty of the mean.

### 7.3 Bootstrap: is the difference real? (4.1)

🧒 **Kid.** We put all exam questions into a bag, draw a new exam from it, and see who wins. We do this 2,000 times. If the same student wins nearly always, we believe it.

🧑 **Teenager.** On the 400-row test we cannot say who is better: the interval includes 0. On the 3,115-row test boosting makes 0.25 percentage points fewer errors, and the interval (0.08 to 0.45) does not include 0. So the difference is probably real, but tiny: about 8 rows out of 3,115.

🧑‍🔬 **Data scientist.** Paired bootstrap with $B=2000$: with per-row differences $d_i=\bar e_i^{MLP}-\bar e_i^{GB}$ averaged over seeds, resample rows with replacement and take the 2.5 % and 97.5 % quantiles of $\bar d^*$. Pairing removes the shared row difficulty. Results: error rate $+0.0020\,[-0.0020,+0.0068]$ on test, $+0.0025\,[+0.0008,+0.0045]$ on big_test; log loss $-0.0100\,[-0.0436,+0.0090]$ and $+0.0059\,[-0.0057,+0.0193]$. Caveat: rows are resampled as if independent. With session clustering the effective sample size is smaller and the interval too narrow.

### 7.4 Calibration (4.3)

🧒 **Kid.** If someone says "70 % rain" on ten days, it should rain on about seven of them. Then you can trust that person.

🧑 **Teenager.** The **reliability diagram** compares "what the model said" with "what happened". On the diagonal is perfect. Our two good models look excellent on average, but about 99 % of their predictions are nearly 0 % or nearly 100 %. In the middle there are only a few rows, so we **cannot judge** how honest a "60 %" is. Logistic regression is clearly off.

🧑‍🔬 **Data scientist.** Calibrated: $P(Y=1\mid\hat p=p)=p$. $ECE=\sum_b\frac{n_b}{n}|\bar y_b-\bar p_b|$ with 10 equal-width bins: MLP 0.0046, boosting 0.0035, logistic regression 0.0656. ECE is dominated by the two extreme bins here and depends on the binning. Temperature scaling, $p=\sigma(z/T)$ with $T$ fitted on validation data, would be the standard fix; we skipped it because there are too few uncertain rows to gain anything.

### 7.5 Compute time (4.4)

🧒 **Kid.** One student learns fast but answers a bit slower. The other learns slowly but answers at once. Both are faster than you can blink.

🧑 **Teenager.** Training: boosting about 0.04 s, MLP about 1.7 s. Predicting one row: MLP 0.035 ms, boosting 0.33 ms. A sensor needs far longer to measure, so prediction time does not matter here. Training time matters while tuning: 15 s against about 3 minutes for the search.

🧑‍🔬 **Data scientist.** MLP inference is a few dense matrix products ($O(\sum n_{\ell}n_{\ell+1})$, vectorized). Boosting costs $O(M\cdot\text{depth})$ branches per row plus per-call overhead in scikit-learn, which dominates for a single row. Measured on 2 CPU cores, one PyTorch thread; absolute values depend on the machine.

---

## 8. Understanding the models

### 8.1 Permutation importance (4.5)

🧒 **Kid.** To find out which helper matters most, we mix up one helper's answers and see how much worse the team gets.

🧑 **Teenager.** Mixing up **light** hurts most: about 20–23 percentage points more errors. That is strange, because light should not decide whether an orange spoils. It fits our clue that the labels follow a rule. The two models also rely on different things: the MLP uses fruit and temperature much more than boosting does.

🧑‍🔬 **Data scientist.** $I_j=\hat e(\text{column }j\text{ permuted})-\hat e$. It measures the *model's* reliance on a feature, not causal effect. With correlated features permutation creates unrealistic inputs and importance can be shared or shifted between them. That the two models have almost equal accuracy but different importance profiles is an example of many good models existing for the same data.

### 8.2 Inductive bias (2.4, 4.6)

🧒 **Kid.** Ask two children to draw the border between two countries, but part of the map is empty. One draws a smooth curve, the other a staircase. Nobody told them how. It is just their habit.

🧑 **Teenager.** **Inductive bias** is the habit of a method: what it assumes where there is no data. The MLP draws smooth curves, boosting draws steps and rectangles, logistic regression one straight border. For oranges there are no measurements between about 12.4 and 13.8 lux, and exactly there the models disagree. Our labels are made of cut-offs, so the staircase habit fits better. That explains boosting's small lead.

🧑‍🔬 **Data scientist.** The hypothesis class together with the training algorithm determines which of the many interpolating functions is chosen. ReLU MLPs: continuous, piecewise linear, tending towards smooth solutions; approximating a jump of width $\epsilon$ needs slopes $\sim1/\epsilon$. Trees: piecewise constant, axis-aligned, invariant to monotone transforms, but not to rotations. Grinsztajn et al. (2022) discuss the same contrast for tabular data. Averaged over 10 seeds, the boosting curve shows several small steps because each seed places its thresholds elsewhere in the gap.

### 8.3 Model selection: which one would we use? (4.7)

🧒 **Kid.** Both are great. We pick the one that misses fewer bad fruits.

🧑 **Teenager.** **Boosting.** It is at least as accurate, misses fewer risky cases, trains faster and is less moody between runs. The MLP is a good alternative if the model must keep learning continuously.

🧑‍🔬 **Data scientist.** Selection used CV log loss only; test sets were used once for reporting. Secondary criteria (missed risky rows, variance over folds, tuning cost) agree. The accuracy gain alone would not justify a strong claim.

### 8.4 What our results do *not* show (4.7)

🧒 **Kid.** If a quiz has a secret trick, a perfect score means you found the trick. It does not mean you know everything about fruit.

🧑 **Teenager.**
1. Nobody explains how `Good` and `Bad` were decided. Bananas are mostly Bad at 24 °C but always Good at 26 °C, which makes little biological sense.
2. Readings from one session look alike (in our tomato figure they lie on a curved path). A new room or season could be harder.
3. Warm room only: 21–27 °C, and humidity stuck at 95 %.
4. We tried only 24 recipes per method.

🧑‍🔬 **Data scientist.** (1) **Construct validity:** the target may encode a rule or session rather than spoilage. (2) **Dependence:** without session IDs there is no leave-one-session-out CV, so generalization to new sessions is unidentified and our scores are probably optimistic. (3) **Support:** no guarantee outside the training range; neither model signals out-of-distribution inputs. (4) **Selection noise** from a finite search. What would help: several sessions with timestamps, real cold-storage temperatures, and labels from inspecting the fruit.

---

## Numbers to remember

| What | Value |
|---|---|
| Raw rows → after removing copies | 10,995 → 8,115 |
| Development / test / big test / extra training | 1,600 / 400 / 3,115 / 3,000 |
| Share of Bad | 44 % |
| Accuracy on big test: LogReg / MLP / boosting | 91.8 % / 99.3 % / 99.6 % |
| Accuracy on the 400-row test: LogReg / MLP / boosting | 88.8 % / 99.2 % / 99.4 % |
| Log loss on big test: LogReg / MLP / boosting | 0.267 / 0.025 / 0.019 |
| Missed Bad rows (of 1,361): LogReg / MLP / boosting | 77 / 10.3 / 4.1 |
| Error difference, 95 % interval (big test) | 0.25 points [0.08, 0.45] |
| MLP | 64-64, 4,801 parameters, AdamW, lr 0.003, dropout 0.2 |
| Boosting | shrinkage 0.24, 7 leaves, a few dozen trees |
| Training time: MLP / boosting | about 1.7 s / 0.04 s |

---

## Likely questions from the professor

**Your accuracy is 99.6 %. Isn't that suspicious?**
Yes, and we checked. No exact copies, preprocessing fitted inside the folds, and grouped folds give the same score. The reason is the label: it follows a few sharp thresholds without noise. The score is real for this data set but says little about real spoilage.

**Why log loss and not accuracy?**
Accuracy is nearly equal for all good configurations and ignores confidence. Log loss is a proper scoring rule and is what both methods optimize.

**Isn't using rows outside the 2,000 sample cheating?**
No. `big_test` was never used for a decision, only for the final report. `extra_train` was used only in the learning curve, not in the final models.

**Is boosting significantly better?**
In error rate on 3,115 rows the bootstrap interval excludes 0. In log loss it does not. On 400 rows neither does. And the interval assumes independent rows. We would say "slightly better on this data".

**Why does Adam look worse than SGD?**
We compared after 150 epochs *without* early stopping. Adam reaches the same minimum around epoch 30 and then overfits. With early stopping this disadvantage disappears.

**Why does initialization hardly matter in your final model?**
It has only two hidden layers. The factor per layer has little depth to compound over. With 8 layers the effect is visible.

**Why is the training loss above the validation loss in the noise experiment?**
Training labels contain 10 % errors, validation labels do not. A perfect model of the noisy labels has a training loss of about 0.325 and a clean validation loss of about 0.105.

**Where is implicit regularization in your project?**
Early stopping, mini-batch noise, the learning-rate schedule and initialization for the MLP; early stopping, shrinkage, greedy growth and binning for boosting.

**Why does "all four regularizers" have a worse log loss?**
Its probabilities are pushed towards the middle (mild underfitting). The decisions stay correct, so accuracy is high while log loss suffers.

**Why does the seed matter for boosting?**
It changes the early-stopping split and which 75 % of the features each split may use.

**Why no random forest or SVM?**
The task asks for at least two methods, one of them an ANN. We preferred a deep comparison of two methods with opposite inductive biases, plus a linear reference.

**What would you do next?**
Collect several sessions with timestamps and labels based on the fruit itself, then validate by leaving out whole sessions.

---

## Glossary

| Term | In one sentence |
|---|---|
| Activation (ReLU) | The bend after each neuron: $\max(0,z)$ |
| AdamW | Adam with weight decay kept separate from the adaptive step |
| AUC | Probability that a random Bad row gets a higher score than a random Good row |
| Backpropagation | Chain rule from the output back to all weights |
| Batch / epoch | Rows for one step / one pass through all rows |
| Bias (of a model) | Error from being too simple |
| Bootstrap | Resampling the data to estimate uncertainty |
| Brier score | Mean squared error of probabilities |
| Calibration | Predicted probabilities match observed frequencies |
| Confusion matrix | Table of true against predicted classes |
| Cross-validation | Every fold is the validation set once |
| Dropout | Randomly switching off neurons in training |
| Early stopping | Keep the model from the best moment on held-out rows |
| ECE | Average gap between predicted and observed frequency |
| Error bar | Shows spread or uncertainty of a value |
| Generalization | Performing well on new data |
| Gradient | Direction of steepest increase of the loss |
| Hyperparameter | A setting chosen before training |
| Inductive bias | What a method assumes where data are missing |
| Interaction | The effect of one input depends on another |
| Leakage | Test information slipping into training |
| Logit | Log-odds, the score before the sigmoid |
| Log loss | Penalty that grows with confident mistakes |
| One-hot encoding | One 0/1 column per category |
| Overfitting | Learning noise instead of the pattern |
| Permutation importance | Extra error after shuffling one input |
| Pseudo-residual | What boosting still has to fix: $y-p$ |
| Regularization | Anything that keeps a model from overfitting |
| Seed | Starting number of the random generator |
| Shrinkage | Learning rate of boosting |
| Stratified | Keeping the class mix the same in each part |
| Threshold | Cut-off value in a yes/no question |
| Variance (of a model) | How much the model changes with other data or seeds |
| Weight decay | Pulling weights towards zero |
