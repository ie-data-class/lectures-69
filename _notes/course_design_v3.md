# Industrial Data Analysis — Course Design v3 (Second Half)

**Instructor:** Nirand P., CMU-NR
**Course:** 255322 Industrial Data Analysis, second half (7 weeks, independently assessed)
**Meetings:** 2 sessions × 1.5 h per week → 14 sessions
**Students:** 3rd-year IE undergraduates (have taken Intro to Python; no pandas, no ML)
**Environment:** Google Colab (primary) or Kaggle Notebooks. **No local installation.**

> v3 replaces the content of v2 (data wrangling, SPC, DOE) with three machine learning modules: **prediction, clustering, forecasting**.
> The v2 teaching pattern is kept: hand calculation first, then code that reproduces it.

---

## 1. What Changed from v2, and Why

| v2                                               | v3                                                              |
| ------------------------------------------------ | --------------------------------------------------------------- |
| Module 1: data wrangling (4 sessions)            | 2 sessions: pandas essentials, data preparation for ML          |
| Module 2: SPC (4 sessions)                       | Dropped (partly repeated the QC course)                         |
| Module 3: DOE (4 sessions)                       | Dropped (not in the course description)                         |
| —                                                | **Prediction** (S1–S7), **Clustering** (S8–S9), **Forecasting** (S10–S13) |
| Lanna Caps data built around SPC and DOE faults  | Same fictional plant, redesigned around failures, machine profiles and demand |

**Reasons**

- The Thai section teaches data mining and machine learning. This section now follows the same direction.
- v2 Module 1 overlapped with the first half (Pivot Tables → `groupby`).

**Alignment with the Thai section (in spirit, no shared exam)**

| Thai section topic                         | Here                                                    |
| ------------------------------------------ | ------------------------------------------------------- |
| Intro to data mining & ML                  | S1                                                      |
| Getting started with analysis software     | S1 (Colab, pandas)                                      |
| Association rule analysis                  | **Not covered** (decided)                               |
| Clustering algorithms                      | S8–S9                                                   |
| Predictive modeling                        | S3–S7                                                   |
| Data preparation and automated modeling    | S2 (preparation), S7 (short AutoML demo)                |
| —                                          | S10–S13 time series forecasting (this section only)     |

**Links to the first half (Excel):** linear regression, R² and residuals return in S3 as the *first prediction model*. The question changes from "does this line fit?" to "how well does it predict data it has never seen?"

---

## 2. Teaching Pattern for Every Session

Unchanged from v2, Section 2. In short:

- One LaTeX note per session, with `\sol{}` blanks filled in during class. Short bullet sentences; extra detail goes in a `notebox`.
- One script per session with `# %%` cells. **The first code cells reproduce the hand calculation exactly**; the rest apply the same method to the full dataset.
- Students are not asked to write code from scratch. They modify, run and interpret.

| Session without quiz | Session with quiz | Activity                                         |
| -------------------- | ----------------- | ------------------------------------------------ |
| 0–10 min             | 0–5 min           | Industrial hook: a question the data must answer |
| 10–50 min            | 5–40 min          | Hand calculation in the note                     |
| 50–80 min            | 40–70 min         | Code walkthrough                                 |
| 80–90 min            | 70–75 min         | Interpretation / exit question                   |
| —                    | 75–90 min         | **Weekly quiz** (students may stay longer)       |

Quizzes are in the second session of each week (even-numbered sessions), so those sessions have 75 minutes of teaching.

**Folder naming:** `TXX_MX_SX` (T01 is the intro, so S1 is T02). Session numbers run through the course.

**Three ideas repeated in every module**

1. **Baseline first.** A model is only good compared with something simple.
2. **Evaluate on data the model has not seen**, split the way it will be used.
3. **No leakage.** Use only information available at the moment of prediction.

AI-written code often gets these wrong without any error message, so they are also tested directly in the exam.

---

## 3. Data Plan

### 3.1 Tiers

| Tier        | Purpose                          | Source                                          |
| ----------- | -------------------------------- | ----------------------------------------------- |
| **Toy**     | Hand calculation, quizzes        | Section 5 (main examples checked in code)       |
| **Bridge**  | Continuity with the first half   | Coffee-shop table, FoodSales (S1)               |
| **Spine**   | Walkthroughs                     | Synthetic plant **Lanna Caps Co.** (generated)  |
| **Assessment** | Practice, quizzes, exam       | Separate small tables and outputs (private repo) |

### 3.2 Spine dataset: Lanna Caps Co. (fictional)

Generator: `dataset/generate_lanna.py`, fixed seed. Checker: `dataset/check_lanna.py` tests that the lessons below are visible in the data.

| File                   | Grain                   | Main columns                                                                                                    | Rows    | Used in    |
| ---------------------- | ----------------------- | --------------------------------------------------------------------------------------------------------------- | ------- | ---------- |
| `shift_log.csv`        | 1 row / machine × shift | date, shift, machine_id, model, machine_age, barrel_temp, inj_pressure, vibration, cycle_time, energy_kwh, repair_minutes, **scrap_kg**, **failure_next_shift** | 21,600 (40 machines, 180 days) | S2–S7 |
| `machine_profiles.csv` | 1 row / machine         | machine_id, avg_temp, avg_vibration, avg_cycle_time, energy_per_shot, downtime_pct                             | 298     | S8–S9      |
| `demand_daily.csv`     | 1 row / product × day   | date, product_id, units, promo, holiday                                                                         | 5,480 (5 products, 2023–2025) | S10–S13 |

**Targets:** `scrap_kg` = regression. `failure_next_shift` = classification, 2.6% positive.

**Built-in features (the instructor's answer key)**

| File             | Feature                                                                             | Taught in |
| ---------------- | ----------------------------------------------------------------------------------- | --------- |
| shift_log        | Missing vibration readings; `-999` sentinel in barrel_temp                          | S2        |
| shift_log        | `repair_minutes` is recorded *after* the failure → **leaky column**                 | S2, S4    |
| shift_log        | Slow wear over time → a random split looks better than a time split                 | S3        |
| shift_log        | Failures are rare → accuracy is misleading                                          | S4        |
| shift_log        | Failure depends on a vibration × temperature interaction → trees beat a linear model | S5, S6    |
| machine_profiles | Columns on very different scales; `avg_temp` has the largest spread but is unrelated to the groups | S8 |
| machine_profiles | Groups with different densities plus a few odd machines → K-means and DBSCAN struggle | S9        |
| demand_daily     | Weekly and yearly seasonality, trend, promotions                                    | S10–S13   |
| demand_daily     | One product with strong growth → tree models cannot extrapolate                     | S13       |

**Warning:** this repo is public, so the table above is visible to students. Quiz and exam material must use a different seed *and* different built-in features, and stay in the private repo.

---

## 4. Schedule Overview

| Wk | S   | Topic                                                | Note                                      | Assessment       |
| -- | --- | ---------------------------------------------------- | ----------------------------------------- | ---------------- |
| 1  | S1  | What is ML? + pandas essentials                      | `T02_M1_S1/_ml_intro.tex`                 |                  |
| 1  | S2  | Data preparation and leakage                         | `T03_M1_S2/_data_prep.tex`                | Quiz 1           |
| 2  | S3  | Pipeline, train/validation/test, regression metrics  | `T04_M1_S3/_pipeline.tex`                 |                  |
| 2  | S4  | Classification metrics, thresholds, imbalance        | `T05_M1_S4/_classification.tex`           | Quiz 2           |
| 3  | S5  | Map of ML models + decision tree by hand             | `T06_M1_S5/_trees.tex`                    |                  |
| 3  | S6  | Boosting → XGBoost                                   | `T07_M1_S6/_xgboost.tex`                  | Quiz 3           |
| 4  | S7  | Tuning, importance, newer models (short session)     | `T08_M1_S7/_tuning.tex`                   | Practice 1       |
| 4  | S8  | K-means                                              | `T09_M2_S8/_kmeans.tex`                   | Quiz 4           |
| 5  | S9  | DBSCAN → HDBSCAN                                     | `T10_M2_S9/_hdbscan.tex`                  | Practice 2       |
| 5  | S10 | Forecasting baselines, horizons, rolling evaluation  | `T11_M3_S10/_forecast_eval.tex`           | Quiz 5           |
| 6  | S11 | Exponential smoothing (ETS)                          | `T12_M3_S11/_ets.tex`                     |                  |
| 6  | S12 | ARIMA                                                | `T13_M3_S12/_arima.tex`                   | Quiz 6           |
| 7  | S13 | Windowing, XGBoost with lags, modern models          | `T14_M3_S13/_ml_forecasting.tex`          |                  |
| 7  | S14 | Full case + exam review                              | `T15_S14/_review.tex`                     | Quiz 7           |

Association rules are dropped, and Prophet is dropped for now. The freed time gives ETS and ARIMA one session each.

---

## 5. Session Details

`[blank]` marks a `\sol{}` fill-in in the student copy.

### Module 1 — Prediction (S1–S7)

Module goal: build a prediction model the right way, judge it honestly, and explain how a boosted-tree model works inside.

#### S1 — What Is ML? + pandas Essentials

**Objectives**
- Distinguish regression, classification, clustering and forecasting from the *question being asked*.
- Know the words: feature, target, row (observation), model, prediction.
- Read, select, filter and summarize a table in pandas.

**Note part A: ML overview (about 25 min)**
- Match the task. Students fill in the type:
  - "How many kg of scrap next shift?" [regression]
  - "Will this machine fail next shift?" [classification]
  - "Which machines behave alike?" [clustering]
  - "How many caps will we sell next week?" [forecasting]
- Supervised (has a target) vs unsupervised (no target).
- `notebox`: first-half linear regression *was* supervised learning.

**Note part B: pandas (about 50 min)** — in `T02_M1_S1/_ml_intro.tex`
- **Keep:** the coffee-shop table, grain, look / select / filter / new column, `groupby` with mean and count.
- **Cut or move to an appendix:** two-way tables, the long Pivot Table mapping, count vs rate.

**Code:** `codes/T02_M1_S1/ml_intro.py`: the coffee-shop table, one FoodSales question, then a first look at `shift_log.csv`.

**Exit question:** "Choose the target and three features for predicting machine failure. What does one row represent?"

---

#### S2 — Data Preparation and Leakage

**Objectives**
- Handle missing values, sentinel values and categories, and know when scaling matters.
- Explain **fit on train, apply to test**.
- Spot a leaky column by asking "would I know this at prediction time?"

**Hand calculation**

Vibration: train `60, 62, NaN, 64, 66`; test `90, NaN`.

- Median from train only: [63]. Median using all data: [64] → the test set has leaked into training.
- Fill train with 63: mean = [63], standard deviation (÷ n) = [2].
- Scaled test values: 90 → [13.5]; NaN → 63 → [0].
- `notebox`: 13.5 is not a bug. The test value really is unusual compared with training data.
- One-hot encode model = {A, B, C} for 3 rows [3 × 3 table].
- Leaky column: which of `vibration`, `machine_age`, `repair_minutes` must be removed? [`repair_minutes`: recorded after the failure].
- `warnbox`: `-999` is a missing value, not a measurement.

**Code**
1. `SimpleImputer` and `StandardScaler` reproduce the toy numbers.
2. Spine `shift_log`: missing values, `-999 → NaN`.
3. `ColumnTransformer` + `Pipeline`: the tool that prevents this kind of leakage.

**Exit question:** "A model predicts failures with 99.9% accuracy. What do you check first?"

---

#### S3 — Pipeline, Train/Validation/Test, Regression Metrics

**Objectives**
- Explain what each of the three sets is for, and recognize overfitting.
- Compute MAE, MSE, RMSE and R² and compare them with a baseline.
- Choose a random split or a time split.

The model is a **black box** here: `fit`, then `predict`.

**Hand calculation**

Scrap (kg) on 4 test shifts. The baseline predicts the training mean, 14.

| Actual | Model | Error (actual − model) | Baseline | Error |
| ------ | ----- | ---------------------- | -------- | ----- |
| 10     | 11    | [−1]                   | 14       | [−4]  |
| 12     | 12    | [0]                    | 14       | [−2]  |
| 15     | 13    | [2]                    | 14       | [1]   |
| 19     | 22    | [−3]                   | 14       | [5]   |

|          | MAE   | MSE    | RMSE   | R²      |
| -------- | ----- | ------ | ------ | ------- |
| Model    | [1.5] | [3.5]  | [1.87] | [0.696] |
| Baseline | [3.0] | [11.5] | [3.39] | [0]     |

- `notebox`: the baseline R² is exactly 0 because the test mean is also 14. On test data, R² can be negative.
- MAE vs RMSE: which one punishes the single error of 3 more? [RMSE]
- Train = learn; validation = choose; test = report **once**.
- Cross-validation: draw 5 folds and mark the validation fold in each.

**Code**
1. `sklearn.metrics` reproduces both tables.
2. Spine: mean baseline → linear regression → random forest (black box), all in the same `Pipeline`.
3. Random split vs time split: the random split looks better. Which one is honest? (time)

**Exit question:** "Train RMSE is 0.5 and validation RMSE is 6. What happened?" [overfitting]

---

#### S4 — Classification Metrics, Thresholds, Imbalance

**Objectives**
- Build a confusion matrix; compute accuracy, precision, recall and F1.
- Explain why accuracy fails on rare events.
- Choose a threshold from business cost.

**Hand calculation 1** — 1,000 machine-shifts, 40 real failures:

|                | Predicted fail | Predicted OK |
| -------------- | -------------- | ------------ |
| **Actual fail** | TP = 30       | FN = 10      |
| **Actual OK**   | FP = 60       | TN = 900     |

- Accuracy = [930/1000 = 93%]. "Never fails" baseline = [96%] → the useless model wins on accuracy.
- Precision = [30/90 = 0.333]; recall = [30/40 = 0.75]; F1 = [60/130 = 0.462].

**Hand calculation 2** — moving the threshold. Ten predicted probabilities (F = really failed):

`0.95 F, 0.85 F, 0.70 –, 0.60 F, 0.40 –, 0.35 –, 0.30 F, 0.20 –, 0.10 –, 0.05 –`

Cost: a missed failure is 10,000 THB; a false alarm is 500 THB.

| Threshold | Flagged | Precision | Recall | Cost (THB) |
| --------- | ------- | --------- | ------ | ---------- |
| 0.50      | [4]     | [0.75]    | [0.75] | [10,500]   |
| 0.25      | [7]     | [0.571]   | [1.00] | [1,500]    |

- `resultbox`: the default threshold of 0.5 is a choice, not a law.

**Code**
1. Toy tables with `sklearn.metrics`.
2. Spine: "never fails" baseline → logistic regression; confusion matrix; precision–recall curve.
3. Cost vs threshold, chosen on **validation** data.
4. Put `repair_minutes` back in: the metrics become nearly perfect. This is what leakage looks like.

**Exit question:** "Cancer screening vs spam filter: which needs high recall, which needs high precision?"

---

#### S5 — Map of ML Models + Decision Tree by Hand

**Objectives**
- Place the common models on one map, with one strength and one weakness each.
- Build a decision tree split using Gini impurity.
- Explain why a deep tree overfits and how a random forest helps.

**Model map (light, about 20 min)**

| Family                              | Idea                              | Note                                    |
| ----------------------------------- | --------------------------------- | --------------------------------------- |
| Linear / logistic regression        | Weighted sum                      | Readable; misses interactions by default |
| k-nearest neighbors                 | Copy similar rows                 | Needs scaling                           |
| Decision tree                       | If–then questions                 | Readable; unstable                      |
| Random forest                       | Average many independent trees    | Strong with little tuning               |
| Gradient boosting (XGBoost, LightGBM, CatBoost) | Each tree fixes earlier errors | Standard for tabular data     |
| Neural network                      | Many layers of weighted sums      | Dominates images and text               |

**Hand calculation** — 10 machines sorted by vibration level 1–10; failed = `0, 0, 0, 1, 0, 1, 1, 1, 1, 1`

- Root Gini = [1 − 0.6² − 0.4² = 0.48]
- Split at 3.5: left [0], right [0.245], weighted [0.171]
- Split at 4.5: left [0.375], right [0.278], weighted [0.317]
- Split at 5.5: left [0.32], right [0], weighted [**0.16**] → best split
- Gini reduction at 5.5 = [0.32]
- Prediction for vibration = 4: failure probability [1/5 = 0.2]
- `notebox`: trees do not need scaling, because only the *order* of values matters.

**Code**
1. `DecisionTreeClassifier(max_depth=1)` finds 5.5.
2. Spine: `plot_tree` at depth 3; train vs validation score by depth.
3. Random forest vs single tree.

**Exit question:** "A tree has 100% training accuracy. Is that good?"

---

#### S6 — Boosting → XGBoost

**Objectives**
- Explain boosting as "fit the next tree to the current errors".
- Compute one XGBoost leaf value and one split gain.
- Say what `learning_rate`, `max_depth`, `n_estimators`, `lambda` and `gamma` do.

**Hand calculation 1: plain boosting**

x = 1, 2, 3, 4; y = `10, 12, 20, 22`. Learning rate η = 0.5.

- Start: mean = [16]. Residuals = [−6, −4, 4, 6]. SSE = [104].
- Stump split at 2.5: leaf values = [−5, +5].
- New predictions = [13.5, 13.5, 18.5, 18.5].
- New residuals = [−3.5, −1.5, 1.5, 3.5]. SSE = [29].
- The next tree is fitted to [these new residuals].

**Hand calculation 2: XGBoost's version** (squared error, λ = 1)

- Gradient g = prediction − actual = [6, 4, −4, −6]; hessian h = 1 per row.
- Leaf value = −G/(H + λ): left [−10/3 = −3.33], right [+3.33] → shrunk compared with ±5.
- Gain = ½[G_L²/(H_L+λ) + G_R²/(H_R+λ) − G²/(H+λ)] − γ = [½(33.33 + 33.33 − 0) = 33.3] with γ = 0
- Split at 1.5 instead: gain = [½(18 + 9 − 0) = 13.5] → 2.5 is better.
- Predictions after one tree (η = 0.5): [14.33, 14.33, 17.67, 17.67].
- `resultbox`: λ shrinks leaves; γ is the minimum gain needed to keep a split.
- `warnbox`: **the library reports gain without the ½** (66.7 here, not 33.3) and compares *that* number with `gamma`. The leaf values it prints already include η (±1.667).

**Code**
1. Boosting by hand in a short loop, matching calculation 1.
2. `xgboost` with `max_depth=1, eta=0.5, reg_lambda=1` → 14.33 and 17.67; `get_dump(with_stats=True)` shows 66.7.
3. Spine: XGBoost vs random forest vs logistic regression on the same validation set.

**Exit question:** "Random forest and XGBoost both use many trees. What is the key difference?" [independent and averaged vs sequential and added]

---

#### S7 — Tuning, Importance, Newer Models *(deliberately short: about 65 min + Practice 1 briefing)*

**Objectives**
- Use early stopping.
- Read permutation importance without claiming causation.
- Know that newer tabular models exist and when to try them.

**Hand calculation**

| Trees           | 50  | 100 | 150 | 200 | 250 |
| --------------- | --- | --- | --- | --- | --- |
| Train RMSE      | 4.0 | 3.0 | 2.3 | 1.8 | 1.4 |
| Validation RMSE | 4.4 | 3.7 | 3.5 | 3.6 | 3.9 |

- Best number of trees: [150]. Overfitting starts after [150].
- Permutation importance. Validation RMSE is 3.5; after shuffling: vibration 6.0, pressure 3.6, operator_id 3.5 → importance [2.5, 0.1, 0].
- `warnbox`: important for *prediction* ≠ *causes* the failure. Proving cause needs an experiment. (This is the one trace of DOE left in the course.)

**Code**
1. Early stopping on the spine data; tune only `max_depth` and `learning_rate`.
2. Permutation importance.
3. **Test set used once**, for the final number.

**Demo by the instructor (15 min, not examined)**
- **AutoML** (e.g., FLAML or AutoGluon): tries many models automatically. It cannot detect a leaky column or a wrong split.
- **TabPFN:** a pretrained model for tables; no training loop. Local weights need an account, licence acceptance and a token, and the licence is non-commercial, so students do not run it.
- **Deep learning for tables:** mention RealMLP, TabM and the DeepTab library on one slide.
- Message: XGBoost is a strong default, not always the winner. LightGBM and CatBoost work on the same ideas.

**Practice 1 (ungraded):** Section 6.

---

### Module 2 — Clustering (S8–S9)

Module goal: find groups when there is no target, and judge whether they are *useful*.

#### S8 — K-means

**Objectives**
- Run K-means by hand until it stops.
- Explain why scaling changes the answer.
- Choose k using the elbow, the silhouette score and practical usefulness.

**Hand calculation 1** — A(1,1), B(2,1), C(4,3), D(5,4); k = 2; start at A and B.

- Round 1: groups [{A}, {B, C, D}] → centroids [(1, 1), (3.67, 2.67)]
- Round 2: B is at distance [1.00] from centroid 1 and [2.36] from centroid 2 → B moves → groups [{A, B}, {C, D}]
- Centroids [(1.5, 1), (4.5, 3.5)]. Round 3: [no change → stop].
- Within-cluster sum of squares: k = 2 [1.5]; k = 1 [16.75].
- Silhouette of A: a = [1.00], b = [(3.61 + 5.00)/2 = 4.30], s = [(4.30 − 1.00)/4.30 = 0.77]

**Hand calculation 2: scaling** — (temperature, vibration): M1 (200, 1), M2 (205, 1), M3 (200, 4).

- Raw distance from M1: M2 [5], M3 [3] → nearest is [M3].
- Divide temperature by 10 and vibration by 1: M2 [0.5], M3 [3] → nearest is [M2].
- `resultbox`: without scaling, the units choose the clusters.

**Code**
1. `KMeans` with the same start matches the toy result.
2. Spine `machine_profiles`: with and without `StandardScaler`.
3. Elbow and silhouette plots; a table of cluster means in original units. **Name each cluster in plain words.**

**Exit question:** "The silhouette says k = 2, but maintenance has 4 crews. Which k do you use?"

---

#### S9 — DBSCAN → HDBSCAN

**Objectives**
- Explain density-based clustering: core, border and noise points.
- Show why one distance setting cannot fit groups of different density.
- Explain HDBSCAN as "try all distances and keep the stable groups".

**Hand calculation** — one dimension, minimum 3 points (counting itself):

`1, 1.5, 2,   4, 4.5, 5,   12, 15, 18,   30`

DBSCAN:

| ε   | Clusters found                          | Noise              |
| --- | --------------------------------------- | ------------------ |
| 0.6 | [{1, 1.5, 2}, {4, 4.5, 5}]              | [12, 15, 18, 30]   |
| 3   | [{1, …, 5} merged, {12, 15, 18}]        | [30]               |

- Is there an ε that finds all three groups? [No: the loose group needs ε ≥ 3, but the tight groups merge at ε ≥ 2.]

HDBSCAN:
- Core distance = distance to the 3rd point, counting itself: 1.5 → [0.5], 2 → [1], 4 → [1], 15 → [3], 18 → [6].
- Mutual reachability = max(core a, core b, distance): (2, 4) → [2]; (15, 18) → [6].
- Merge heights, small to large: [1 (inside the tight groups), 2 (tight groups join), 6 (loose group forms), 7 (all join), 15 (30 joins)].
- Result with `min_cluster_size=3`: [3 clusters, and 30 is noise].
- `notebox`: noise is an *answer*. In a factory, the noise points may be the machines to inspect first.

**Which one?**

|                       | K-means        | DBSCAN      | HDBSCAN            |
| --------------------- | -------------- | ----------- | ------------------ |
| You choose            | k              | ε, minimum points | Minimum cluster size |
| Shape                 | Round          | Any         | Any                |
| Different densities   | Weak           | Weak        | Good               |
| Labels noise          | No             | Yes         | Yes                |

**Code**
1. `sklearn.cluster.DBSCAN` and `HDBSCAN(min_cluster_size=3, min_samples=3)` match the toy answers.
2. Spine: K-means vs HDBSCAN on `machine_profiles`; list the noise machines.
3. `warnbox`: the silhouette score favors round clusters, so do not use it alone to compare K-means with HDBSCAN.

**Newer methods (one `notebox`):** PLSCAN refines HDBSCAN by choosing the minimum cluster size automatically. EVōC targets text and image embeddings, not machine tables.

**Practice 2 (ungraded):** Section 6.

---

### Module 3 — Time Series Forecasting (S10–S13)

Module goal: forecast demand, evaluate the forecast the way it will be used, and know what data each type of model needs.

#### S10 — Baselines, Horizons, Rolling Evaluation

**Objectives**
- Describe trend, seasonality and noise.
- Produce naive, mean and seasonal naive forecasts.
- Set up a rolling (walk-forward) evaluation for a chosen horizon.

**Hand calculation 1** — quarterly demand:

|        | Q1  | Q2  | Q3  | Q4  |
| ------ | --- | --- | --- | --- |
| Year 1 | 100 | 120 | 140 | 90  |
| Year 2 | 110 | 130 | 150 | 100 |
| Year 3 (actual) | 120 | 141 | 158 | 111 |

Forecast Year 3, standing at the end of Year 2:

| Method         | Q1    | Q2    | Q3    | Q4    | MAE     | MASE    |
| -------------- | ----- | ----- | ----- | ----- | ------- | ------- |
| Naive          | [100] | [100] | [100] | [100] | [32.5]  | [3.25]  |
| Mean           | [117.5] | [117.5] | [117.5] | [117.5] | [18.25] | [1.825] |
| Seasonal naive | [110] | [130] | [150] | [100] | [10]    | [1.0]   |

- MASE = MAE ÷ (MAE of seasonal naive *inside* the training data) = MAE ÷ [10].
- `warnbox`: MAPE breaks when demand is zero or near zero.

**Hand calculation 2: rolling evaluation** — 24 months; first training window 12 months; horizon 3; move forward 3 each time.

- Number of folds: [4]. Students draw them: train 1–12 → test 13–15, …, train 1–21 → test 22–24.
- Expanding window (keep all history) vs sliding window (drop old data).
- Report the error **per horizon step**: step 3 is usually harder than step 1.
- `resultbox`: choose the horizon from the decision. A 2-week supplier lead time needs at least a 2-week forecast.
- `notebox`: **refit** at every step, or keep the parameters and only **update** with new data? Refitting costs more; updating is common in practice.

**Code**
1. Baselines on the toy table.
2. Spine `demand_daily`: plot, decompose, weekly seasonal naive.
3. A `rolling_eval(model, horizon, step)` function given to students and reused in S11–S13.

**Exit question:** "Why can't we use ordinary shuffled cross-validation here?" [it trains on the future]

---

#### S11 — Exponential Smoothing (ETS)

**Objectives**
- Compute simple exponential smoothing and one step of Holt's method.
- Explain what the smoothing parameter α controls.
- Connect forecast error to safety stock.

**Hand calculation 1: simple smoothing** — demand `110, 104, 120`, starting level 100, α = 0.5

- Level = α × actual + (1 − α) × old level: [105, 104.5, 112.25]
- Forecast for every future period: [112.25] → a flat line.
- α near 1 → [behaves like the naive forecast]; α near 0 → [hardly reacts].

**Hand calculation 2: Holt (level + trend)** — start level 100, trend 5, α = β = 0.5, demand `110, 112`

- Period 1: level = [0.5(110) + 0.5(105) = 107.5]; trend = [0.5(7.5) + 0.5(5) = 6.25]
- Period 2: level = [112.875]; trend = [5.8125]
- Forecast 1 and 2 steps ahead: [118.69, 124.5]
- Seasonality (idea only): from the S10 table, quarter minus year average = [−12.5, +7.5, +27.5, −22.5], the same in both years.

**IE link**
- If the forecast error over the lead time has standard deviation 10 units, safety stock for 95% service ≈ [1.645 × 10 ≈ 16.5 units]. A better forecast means less stock.

**Code**
1. `statsmodels` with fixed parameters matches both calculations.
2. Spine: Holt-Winters with weekly seasonality vs seasonal naive in `rolling_eval`.
3. Prediction intervals: they widen with the horizon.

**Exit question:** "A competitor closed last month and demand jumped. Do you want a high or low α?"

---

#### S12 — ARIMA

**Objectives**
- Explain AR, I and MA in one sentence each.
- Forecast by hand with AR(1) and with one difference.
- Read ARIMA(p, d, q) and use automatic order selection.

**Hand calculation**

- **I (difference):** `100, 104, 107, 112, 115` → [4, 3, 5, 3]: the trend is gone.
- **AR(1):** y = 20 + 0.6 × previous. Last value 60 → forecasts [56, 53.6, 52.16] → long run [20/0.4 = 50].
- **MA(1):** forecast = 50 + 0.5 × last error. Last error 4 → next forecast [52]; after that [50].
- **ARIMA(1,1,0):** last values 110, 114; the change follows 0.5 × previous change → changes [2, 1] → forecasts [116, 117].
- `notebox`: long-horizon forecasts settle to a simple pattern. The model is honest about what it does not know.

**What does ARIMA use from history?**
- The **parameters** are estimated from the full history of that one series.
- The **forecast** then depends mostly on the latest values and errors.

**Code**
1. Toy AR(1) recursion.
2. Spine: difference, ACF plot, automatic order selection with a weekly season.
3. Compare in `rolling_eval`: seasonal naive, ETS, ARIMA.

Keep this session light: stationarity tests and reading p and q from ACF/PACF plots are optional reading.

**Exit question:** "ARIMA loses to seasonal naive on one product. What do you report?" [use seasonal naive]

---

#### S13 — Windowing, XGBoost with Lags, Modern Models

**Objectives**
- Turn a series into a supervised table.
- Compare recursive and direct multi-step forecasting.
- State what data each type of model needs.

**Hand calculation 1: windowing** — `10, 12, 14, 13, 15, 17, 16, 18`; 3 lags; 1 step ahead

| Lag 3 | Lag 2 | Lag 1 | Target |
| ----- | ----- | ----- | ------ |
| 10    | 12    | 14    | [13]   |
| [12]  | [14]  | [13]  | [15]   |
| [14]  | [13]  | [15]  | [17]   |
| [13]  | [15]  | [17]  | [16]   |
| [15]  | [17]  | [16]  | [18]   |

- Rows = n − L − h + 1 = [8 − 3 − 1 + 1 = 5]. For a target 2 steps ahead: [4].

**Hand calculation 2: two ways to forecast further** — given the model ŷ = average of the last two values + 1

- **Recursive:** last values 16, 18 → step 1 [18]; step 2 uses that forecast → [19]. Errors can accumulate.
- **Direct:** train one separate model for each horizon.
- `warnbox`: a rolling-mean feature must stop at yesterday. Including today is leakage.
- `warnbox`: a tree predicts averages of training targets, so it cannot follow growth beyond the training range. Fix: predict the *change*.

**What does each model need?** (main table of the module)

| Model                     | Fitted on                        | Input when forecasting               | Amount of data            |
| ------------------------- | -------------------------------- | ------------------------------------ | ------------------------- |
| Seasonal naive            | Nothing                          | Last season                          | One season                |
| ETS, ARIMA                | Full history of **one series**   | Updated level or recent values and errors | A few seasons        |
| XGBoost with lags         | Windowed table, can pool many series | Fixed set of lags + calendar, promo  | More rows; pooling helps  |
| LSTM and other neural networks | Windows, usually many series | Usually a fixed-length window        | Large                     |
| Pretrained (e.g., Chronos-2) | Already trained elsewhere     | Recent history as context            | Little of your own        |

- `notebox`: an LSTM *can* accept variable lengths. Fixed windows are common practice because they make training in batches simple.

**Code**
1. `shift()` reproduces the window table.
2. Spine: XGBoost with lags 1, 7, 14, day of week and promo, in the same `rolling_eval`.
3. Final comparison table: seasonal naive, ETS, ARIMA, XGBoost.
4. Optional instructor demo: a pretrained model on the same series.

**Exit question:** "You have 5 products and 2 years of data. Next month you add 500 products. Does your model choice change?"

---

### S14 — Full Case + Exam Review

No new content. This session is also the buffer if earlier sessions run late.

**Objectives**
- Choose the right type of model, split and metric for a new problem.
- Find mistakes in an analysis that looks correct.

**Part A: one plant, three questions (about 35 min)** — Lanna Caps, results already computed

1. "Which machines may fail next shift?" → [classification; time split; recall and cost; XGBoost vs baseline]
2. "Which machines should share a maintenance plan?" → [clustering; scale first; name the groups; inspect the noise machines]
3. "How many caps do we make next week?" → [forecasting; horizon from the lead time; rolling evaluation; compare with seasonal naive]

For each one, students fill in: target, one row = ?, split, baseline, metric, decision.

**Part B: find the mistakes (about 15 min)** — go through Practice 1.

**Part C: exam review (about 25 min)** — formula sheet, one hand calculation per module, questions.

**Quiz 7 (last 15 min).**

**Note:** a one-page decision checklist ("which model type, which split, which metric?") that students keep.

---

## 6. Assessment

The grade comes from quizzes and an exam. There is no project for now (to be decided later).

| Component                    | Weight (proposed) | Format                                                    |
| ---------------------------- | ----------------- | --------------------------------------------------------- |
| Weekly quizzes (7)           | 40%               | Closed-book, **one problem** each, best 6 of 7 count      |
| Final exam                   | 50%               | University exam week (no class time used); closed-book, formula sheet given, covers S1–S14 |
| Attendance and participation | 10%               | Exit questions                                            |

**Weekly quiz**

- Given in the last 15 minutes of the second session each week. Students may take longer than the class time.
- One problem, designed to take about 10 minutes, on that week's material. Same style as the hand calculation in the note, with new numbers.
- Ends with one interpretation question ("what would you do?"), so the number alone is not enough.
- Best 6 of 7 count (proposed), so one absence needs no make-up quiz.

| Quiz | Given in | Covers  | Candidate problem                                                                  |
| ---- | -------- | ------- | ---------------------------------------------------------------------------------- |
| 1    | S2       | S1–S2   | Fill missing values and scale using train only; name the leaky column              |
| 2    | S4       | S3–S4   | Confusion matrix → precision, recall, cost; compare with the baseline              |
| 3    | S6       | S5–S6   | Compare two candidate splits with Gini, *or* one boosting step                     |
| 4    | S8       | S7–S8   | One full round of K-means; does scaling change the answer?                         |
| 5    | S10      | S9–S10  | Label core / border / noise points, *or* seasonal naive forecast and its MAE       |
| 6    | S12      | S11–S12 | Two steps of exponential smoothing and the forecast, *or* an AR(1) forecast        |
| 7    | S14      | S13     | Build the window table; give a recursive 2-step forecast                           |

- When there is a choice, prefer the topic from the **first** session of the week: students have had time to review it. The exam covers the other one.

**Exam structure (proposed)**

| Part | Share | Type                                                                                             |
| ---- | ----- | ------------------------------------------------------------------------------------------------ |
| A    | 40%   | Hand calculation on small tables                                                                 |
| B    | 35%   | Read printed output (metrics table, tree, cluster means, forecast comparison) and make a decision |
| C    | 25%   | Find the mistakes in a short printed analysis: leakage, wrong split, wrong metric                |

Students are not asked to write code on paper. They may be asked what a short piece of given code does.

**Practice (ungraded, prepares for Parts B and C)**
- **Practice 1 (after S7): "Find the mistakes."** A notebook that runs and reports excellent results, but contains a leaky column, preprocessing fitted on all data, and accuracy used on rare failures. Students find, explain and fix each one. Discussed in S14.
- **Practice 2 (after S9):** given K-means and HDBSCAN output, choose one, name the clusters, and recommend a maintenance action for each.

---

## 7. Production Checklist

**Per session**
- [ ] LaTeX note with `\sol{}` blanks; student and solution PDFs via `latex.ps1`
- [ ] `codes/TXX_MX_SX/<topic>.py`; first cells reproduce the toy numbers
- [ ] Data readable by URL from Colab
- [ ] 1 exit question; one quiz problem per week (even-numbered sessions)

**Shared**
- [x] `dataset/generate_lanna.py` and `dataset/check_lanna.py`
- [ ] Practice notebooks 1–2
- [ ] 7 quizzes, exam and formula sheet (private repo)
- [x] Trim T02 (note and code) to the S1 plan (now `_ml_intro.tex`, `ml_intro.py`)
- [ ] `rolling_eval` helper for S10–S13
- [ ] Add `scikit-learn`, `xgboost` and `statsmodels` to `pyproject.toml` for local testing
- [ ] Check every package on current Colab, including the AutoML and TabPFN demos

---

## 8. Design Decisions

**Why black box first, then the inside?** Evaluation mistakes do more damage than not knowing the algorithm. Once students can judge a model, opening it up has a purpose.

**Why XGBoost in depth if it is not always the best?** It is a strong standard for tabular data, it can be computed by hand, and the ideas carry over to LightGBM and CatBoost.

**Why only K-means and HDBSCAN (through DBSCAN)?** They represent the two main ideas, distance to a center and density. Newer methods mostly refine these.

**Why ETS as well as ARIMA?** ETS is easier by hand, common in inventory work, and a strong baseline.

**Why no Prophet?** Time. It can return as a third type of model (a curve fitted to time, with no lags by default).

**Why no association rules?** Alignment with the Thai section is in spirit only, and the time is better spent on forecasting.

**Why drop SPC and DOE?** Neither is in the course description, and SPC partly repeats the QC course. The cost is that students get no DOE here; S7 keeps the key warning that prediction is not causation.

---

## 9. Open Items

1. Weights (40 / 50 / 10), best 6 of 7 quizzes, and the exam structure are proposals.
2. Is the room free after class, so that students can stay longer for the quiz?
3. Project: none for now. If it returns, it stays outside class time.

**Decided:** data is hosted as GitHub raw URLs (as in the T02 code). The final exam is in the university exam week.

---

## 10. References

- TabArena benchmark: https://arxiv.org/html/2506.16791v4
- TabPFN models and access: https://docs.priorlabs.ai/models, https://docs.priorlabs.ai/models/accessing-model-weights.md
- DeepTab: https://github.com/OpenTabular/DeepTab
- PLSCAN: https://arxiv.org/html/2512.16558v2
- EVōC: https://github.com/TutteInstitute/evoc
- Chronos-2: https://arxiv.org/abs/2510.15821
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice* (free online): https://otexts.com/fpp3/
