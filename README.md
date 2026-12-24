# Fruit Spoilage Risk

Can the fruit type and four sensor readings (temperature, humidity, light, CO₂) tell us whether storage conditions put fruit at risk? This project compares a neural network (MLP, PyTorch) with gradient boosted trees (scikit-learn), using logistic regression as a linear reference.

Group project for a Machine Learning 2 course, winter term 2026/27.

## Results

Average of 10 seeds on 3,115 rows that were locked until the end:

| Model | Accuracy | Mistakes | Missed `Bad` rows (of 1,361) | Log loss | Training time |
|---|---|---|---|---|---|
| Logistic regression | 91.8 % | 256 | 77 | 0.267 | 0.003 s |
| Logistic regression + fruit terms* | 99.0 % | 31 | 3 | 0.056 | not measured |
| MLP | 99.3 % | 20.5 | 10.3 | 0.025 | 1.7 s |
| **Gradient boosting** | **99.6 %** | **12.6** | **4.1** | **0.019** | **0.04 s** |

\* Same linear model, plus each sensor multiplied by each fruit, so every fruit gets its own slopes. It was chosen on the development data (cross-validation: 91.6 % to 98.6 %) but added after the test set had been opened. It misses few risky rows and raises more false alarms (28).

Boosting's lead in error rate is small but detectable: 0.25 percentage points, 95 % bootstrap interval 0.08 to 0.45. On the standard 400-row test set the two methods cannot be told apart.

![Predicted risk of the three models for an orange and a tomato](docs/figures/decision_surfaces.png)

*The MLP draws smooth borders, boosting draws steps. The labels follow sharp cut-offs, which suits the steps.*

## Read this before trusting the 99.6 %

- **The labels look rule-based.** One light threshold separates `Good` from `Bad` for every orange in our development data. How the labels were assigned is not documented, so the scores show that the models recover this labelling, not that they predict real spoilage.
- **Rows are probably related.** There are no timestamps or session IDs, so a test on a completely new session was not possible.
- **The room was warm.** All readings are between 21 and 27 °C, not at cold-storage temperatures.

## What is inside

| Path | Content |
|---|---|
| [`fruit_spoilage_risk.ipynb`](fruit_spoilage_risk.ipynb) | Full report with code, plots and bibliography, already executed |
| [`slides/slides.pdf`](slides/slides.pdf) | 20-minute presentation |
| [`docs/explained_in_3_levels.md`](docs/explained_in_3_levels.md) | Every concept explained for a kid, a teenager and a data scientist |
| [`Machine-Learning/`](Machine-Learning/README.md) | 52 illustrated lessons on the machine learning ideas behind the project, each with a page on its history |
| [`Math/`](Math/README.md) | 85 illustrated lessons on the maths behind the project, each with a page on its history |
| [`data/`](data/) | The original data set and its licence |

The notebook covers cross-validation, optimizers (SGD, momentum, Adam, AdamW), weight initialization, random search, regularization with clean and deliberately flipped labels, learning curves, calibration, compute time and inductive bias.

## Run it

Tested with Python 3.13. No GPU needed.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab fruit_spoilage_risk.ipynb
```

Start Jupyter in the repository root, because the notebook reads `data/Dataset.csv`. A full run takes about 15 minutes on two CPU cores. Seeds are fixed, so the scores should repeat with the same package versions; timings depend on your machine.

## Data

Marius, N., & Mugisha, S. (2025). *A Multi-Parameter Dataset for Machine Learning Based Fruit Spoilage Prediction in an IoT-Enabled Cold Storage System* (Version 1). Mendeley Data. https://doi.org/10.17632/czz68d9fwj.1

The data are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and included unchanged.
