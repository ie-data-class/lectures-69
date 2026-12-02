# Industrial Data Analysis — Course Design v2 (Second Half)

**Instructor:** Nirand P., CMU-NR
**Course:** 255322 Industrial Data Analysis, second half (7 weeks, independently assessed)
**Meetings:** 2 sessions × 1.5 h per week → 14 sessions
**Students:** 3rd-year IE undergraduates (have taken Intro to Python and a QC course)
**Environment:** Google Colab (primary) or Kaggle Notebooks. **No local installation.**

> v2 builds on v1 (same three modules + mini project) and adds session-level detail:
> hand-calculation numbers, fill-in blanks, code walkthrough content, and datasets.

---

## 1. What Changed from Last Year, and Why

| Last year (2568, second half)                                       | This year                                                                |
| ------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| ~1.5 h spent on local install (uv, VS Code, venv)                   | Colab / Kaggle: open a link, run                                         |
| 3+ sessions of Python syntax (slicing, loops, classes, `self`)      | **No syntax lectures.** Students already took Intro to Python            |
| pandas taught as a library (C1–C7 skill list)                       | The same pandas skills, but each comes after a data problem was solved by hand |
| Datasets: IMDb, Chipotle, adult, drinks, iris, bike sales           | One synthetic **factory** dataset across all modules + first-half data   |
| Looker Studio as the main project deliverable                       | Looker Studio as **one short segment** (SPC monitoring), optional in project |
| Final coding exam on laptops                                        | Closed-book hand-calculation quizzes + interpretation assignments         |

**What is kept from last year:**

- The Excel ↔ pandas framing (Pivot Table ↔ `groupby`, VLOOKUP ↔ `merge`).
- The L18 "real messy export" examples (Buddhist-year dates, key mismatches between files, business rules).
- The workflow of cleaning in Python and then presenting in a dashboard.

### What the students saw in the first half (Dr. Nattida, Excel only)

- **Topics:**
  - Descriptive statistics, histograms, skewness and kurtosis.
  - Pareto charts.
  - Correlation and simple/multiple regression with Excel's Analysis ToolPak, including residual checks.
  - Chart selection and storytelling: who / what / why, and Inform / Compare / Change / Relationships.
  - Solver (LP).
  - Pivot Tables (slicers, grouping, % running total).
  - Gemini in Google Sheets.
- **Gap:** p-values were used as a rule of thumb ("Significance F < 0.05 → relationship"). **Hypothesis testing was never formally taught.** This half must teach it before ANOVA (Session 9).
- **Datasets we can reuse (`_resources/first_half_last_year/`):**
  - `1.Descriptive statistics.xlsx` → sheet **Battery** (1,000 rows: Sample, Lifetime (days), Thickness (CM), Temperature (F)) and sheet **Defects** (daily defect counts for products A–E, Dec 2022, 31 days each, plus a Demand/Cost lookup).
  - Battery note: Thickness has a hard floor at 5.000 cm and is right-skewed (mean 5.101, median 5.073, max 5.709). That makes it a good *counter-example* for normal-theory capability in S8.
  - `5.PivotTable.xlsx` → sheet **FoodSales** (244 rows: Order Date, Region, Province, Product Type, Flavor, Quantity, Shipping Cost, Total Cost).
  - The 8-row coffee-shop table from the Pivot Table slides (OrderID 101–108).

---

## 2. Teaching Pattern for Every Session

Every session produces **one LaTeX note** in the existing format (`lecturenotes.sty` + `studentmode.sty`; see `_example_latex/_classification.tex`). Student copies have `\sol{}` blanks that are filled in during class.

**Folder naming:** `TXX_MX_SX` = lecture number (T01 is the intro, so S1 is T02), module, session. Notes go in `lectures/TXX_MX_SX/_<topic>.tex`; code goes in `codes/TXX_MX_SX/<topic>.py`.

**Writing style in notes:** the note is also the presentation script, so write **short bullet sentences**, not full paragraphs. One idea per bullet. Any additional detail, background or "why" goes in a `notebox`, so the main text stays easy to follow when presenting.

**A typical 90-minute session:**

| Time      | Activity                                                                                       |
| --------- | ---------------------------------------------------------------------------------------------- |
| 0–10 min  | Industrial hook: a plant-floor question the data must answer                                   |
| 10–55 min | **Hand calculation in the note.** Small toy table, `\sol{}` blanks, `resultbox` for the key formula |
| 55–80 min | **Code walkthrough.** The instructor pastes one prepared `.py` file into Colab cell by cell, runs it, and explains it. The first cells reproduce the hand calculation exactly; the remaining cells run the same algorithm on the full dataset |
| 80–90 min | Interpretation: "here is the output — what does it say, what would you do?" (exit question)    |

**Code walkthrough conventions:**

- One script per session, `codes/TXX_MX_SX/<topic>.py` (same folder name as the note), using `# %%` cell markers. These paste cleanly into Colab cells and also run in VS Code.
- Data is read directly from a public URL (the course website or a GitHub raw link) with `pd.read_csv(URL)`, so there are no uploads and no Drive mounting.
- The first code cell always types in the toy table from the note, and the output must match the hand-calculated numbers. This is the bridge from "I computed it" to "the computer computed it".
- Students are not asked to write code from scratch in class. Assignments ask them to modify and interpret it.

**Box conventions in notes:** `resultbox` for formulas to remember, `notebox` for "why", `warnbox` for common mistakes (e.g., spec limits ≠ control limits), `example` for worked problems.

---

## 3. Data Plan

### 3.1 Three tiers

| Tier         | Purpose                                         | Source                                                       |
| ------------ | ----------------------------------------------- | ------------------------------------------------------------ |
| **Toy**      | Hand calculation in notes and quizzes           | Hand-designed numbers (Section 5 lists them all)             |
| **Bridge**   | Continuity with the first half                  | Battery, Defects, FoodSales, coffee-shop table               |
| **Spine**    | Code walkthroughs, assignments                  | Synthetic plant **"Lanna Caps Co."** (generated, see below)  |
| **Project**  | Mini project                                    | Sister plant generated with the same structure but different faults |

### 3.2 Spine dataset: Lanna Caps Co. (fictional)

A plant that injection-molds plastic bottle caps.

- **Machines:** 4 machines, IM-01 to IM-04, plus IM-05, a newly installed machine that is missing from the master table.
- **Shifts:** A (06–14), B (14–22), C (22–06).
- **Period:** 14 days.
- **Generator:** `data/generate_lanna.py` with a fixed seed, so all files are reproducible.

| File                     | Grain                      | Columns                                                                                          | Rows (approx.) |
| ------------------------ | -------------------------- | ------------------------------------------------------------------------------------------------ | -------------- |
| `machines.csv`           | 1 row / machine            | machine_id, model, install_year, cavities, line                                                 | 4              |
| `shift_calendar.csv`     | 1 row / date × shift       | date, shift, start, end, supervisor                                                             | 42             |
| `production_log.csv`     | 1 row / machine × shift    | date, shift, machine_id, operator_id, shots, good_count, defect_count, main_defect_type, downtime_min | ~600      |
| `sensor_log.csv`         | 1 row / machine × minute   | timestamp, machine_id, barrel_temp_C, inj_pressure_bar, mold_temp_C, cycle_time_s               | ~80,000        |
| `sensor_log_legacy.csv`  | Same, from an old logger    | Same columns but Thai Buddhist-year dates (`dd/mm/2568 HH:MM`), different header names          | ~5,000         |
| `qc_weights.csv`         | 5 caps sampled per hour    | timestamp, machine_id, subgroup_id, cap_weight_g, wall_thickness_mm                              | ~6,700         |
| `resin_lots.csv`         | One-way experiment         | supplier (S1–S4), replicate, melt_flow_index                                                    | 24             |
| `doe_shrinkage.csv`      | 2³ factorial × 2 replicates | run, melt_temp_C (220/240), hold_pressure_bar (400/600), cooling_time_s (8/12), shrinkage_pct   | 16             |

**Specifications:** cap weight 2.50 ± 0.15 g; wall thickness 1.20 ± 0.10 mm.

**Injected problems:**

| File                | Problem injected                                                                                           | Taught in   |
| ------------------- | ----------------------------------------------------------------------------------------------------------- | ----------- |
| production_log      | machine_id written inconsistently (`IM-01`, `IM-1`, `im01`); IM-05 not in `machines.csv`                     | S2          |
| sensor_log          | ~2% missing minutes; one 3-hour outage on IM-02; `mold_temp_C = -999` sentinel; ~0.5% duplicated rows       | S3          |
| sensor_log_legacy   | Buddhist year, `dd/mm` format, different column names → must be standardized before `concat`                | S3          |
| sensor_log          | Spikes in inj_pressure_bar (sensor glitches) and one real high-pressure episode (must *not* be removed)     | S4          |
| qc_weights IM-01    | Stable, in control (the reference machine)                                                                   | S5, S8      |
| qc_weights IM-04    | One shift with a resin-lot change → several X̄ points beyond UCL (assignable cause)                          | S5, S6      |
| qc_weights IM-02    | Variance increase after maintenance on day 9 → R chart signal, X̄ chart mostly quiet                         | S5, S6      |
| qc_weights IM-03    | Small sustained +1σ mean shift from day 8 → X̄-R chart is slow to detect it, EWMA catches it within a few hours | S7      |
| qc_weights          | IM-03 is off-center → Cp good, Cpk poor                                                                      | S8          |
| resin_lots          | Supplier S3 differs, S1, S2 and S4 do not → ANOVA significant; Tukey isolates S3                             | S10         |
| doe_shrinkage       | True model: y = 16 − 0.5A − 1.5C + 1.5AC + ε (σ ≈ 0.6); B has no effect                                      | S12         |

**Sister plant for the project** ("Ping River Packaging", e.g., blow-molded bottles): same file structure, different seed, different machines and faults. Students cannot reuse class answers, but can reuse class code.

**Assignment and quiz data (private repo):** this repo is public, so the injected-problems table above is visible to students. It is safe only because it describes the *in-class* spine data. Assignment data (kept in a separate private repo) must come from a **different generator seed or different faults** (e.g., a different machine, shift or day for each fault, or a different fault type). Never hand out the class spine files as assignment data, or this table becomes the answer key.

---

## 4. Schedule Overview

| Wk | Session | Topic                                                   | LaTeX note                   | Assessment       |
| -- | ------- | ------------------------------------------------------- | ---------------------------- | ---------------- |
| 1  | S1      | Industrial data & summarizing: Pivot Table → groupby    | `lectures/T02_M1_S1/_summarizing.tex`     |                  |
| 1  | S2      | Combining tables: keys, joins, wide ↔ long              | `lectures/T03_M1_S2/_joining.tex`         |                  |
| 2  | S3      | Data quality: missing values, duplicates, timestamps    | `lectures/T04_M1_S3/_data_quality.tex`    |                  |
| 2  | S4      | Outliers and time aggregation                           | `lectures/T05_M1_S4/_outliers.tex`        | Assignment 1 out |
| 3  | S5      | Variation, batch vs real-time SPC, X̄-R chart            | `lectures/T06_M2_S5/_xbar_r.tex`          | Quiz 1 (20 min)  |
| 3  | S6      | I-MR chart, run rules, Phase I vs Phase II              | `lectures/T07_M2_S6/_imr_rules.tex`       |                  |
| 4  | S7      | EWMA: detecting small shifts in real time               | `lectures/T08_M2_S7/_ewma.tex`            |                  |
| 4  | S8      | Process capability + monitoring dashboard (Looker)      | `lectures/T09_M2_S8/_capability.tex`      | Assignment 2 out |
| 5  | S9      | Experiments & hypothesis testing primer                 | `lectures/T10_M3_S9/_hypothesis.tex`      | Quiz 2 (20 min)  |
| 5  | S10     | One-way ANOVA and Tukey HSD                             | `lectures/T11_M3_S10/_anova.tex`          |                  |
| 6  | S11     | 2² factorial: effects, interaction, ANOVA               | `lectures/T12_M3_S11/_factorial_2x2.tex`  |                  |
| 6  | S12     | 2³ factorial with regression; reading model output      | `lectures/T13_M3_S12/_factorial_2k.tex`   | Assignment 3 out |
| 7  | S13     | Putting it together: one case end-to-end + project clinic | `lectures/T14_M3_S13/_case_study.tex`   |                  |
| 7  | S14     | Project presentations                                   | —                            | Mini project     |

Optional reading (not examined): CUSUM chart (appendix to S7), fractional factorials (appendix to S12), RSM pointer.

---

## 5. Session Details

Notation in this section: `[blank]` marks a `\sol{}` fill-in in the student copy.

---

### Module 1 — From Records to Reliable Data (Weeks 1–2)

Module goal: given raw factory exports, produce one clean, correctly joined table that you can trust. Python is the tool, but the content is *data reasoning*: grain, keys, missingness and outliers.

#### S1 — Industrial Data & Summarizing (Pivot Table → `groupby`)

**Objectives**
- Name the *grain* of a table (what one row represents) and spot "tidy" vs "untidy" layouts.
- Express any Pivot Table as *group by → aggregate*.
- Know mean vs median vs count and when each summary misleads.
- Read, inspect, select and filter a table in pandas (students know numpy and matplotlib, but have **not** seen pandas).

**Hook:** "The plant manager asks: which shift has the longest average wait or the most defects?" This is the same question students answered with Pivot Tables in the first half.

**Hand calculation (coffee-shop table, 8 rows, from the first-half slides)**

| OrderID | Day | Shift | Customer | Drink | Sales | Wait (min) |
| --- | --- | --- | --- | --- | --- | --- |
| 101 | Mon | Morning | Student | Latte | 5.50 | 4.5 |
| 102 | Mon | Morning | Regular | Americano | 3.00 | 2.0 |
| 103 | Tue | Afternoon | Student | Cappuccino | 4.75 | 3.5 |
| 104 | Tue | Evening | Regular | Espresso | 2.50 | 1.0 |
| 105 | Wed | Morning | Student | Es Yen | 5.50 | 5.0 |
| 106 | Thu | Afternoon | Student | Milk Tea | 4.75 | 3.0 |
| 107 | Fri | Morning | Regular | Americano | 3.75 | 4.0 |
| 108 | Fri | Afternoon | Student | Latte | 4.00 | 4.5 |

- Step-by-step *split → apply → combine* diagram. Students fill in the groups.
- Total sales by day: Mon [8.50], Tue [7.25], Wed [5.50], Thu [4.75], Fri [7.75] → highest [Monday].
- Average wait by shift: Morning [15.5/4 = 3.875], Afternoon [11/3 ≈ 3.67], Evening [1.0].
- Count by customer type: Student [5], Regular [3].
- `warnbox`: the Evening average comes from *one* order. Always report counts next to means.
- Grain: the same data shown in a wide layout (drinks × days). Students write what one row represents in each layout [one order] vs [one drink type].
- Mean vs median (factory example): defects per shift on one machine, `3, 4, 2, 5, 40` → mean [10.8], median [4]. One bad shift drags the mean; report the median and the count as well.
- `notebox`: Pivot Table fields ↔ `groupby` arguments (Rows → `by`, Values → column, Summarize-by → `agg`, Columns → `pivot_table(columns=)`).

**pandas in 10 minutes (about 15 min, in the note as a "predict the output" section, before Pivot ↔ `groupby`)**
- DataFrame = table, Series = one column = a numpy array with labels.
- Look first: `df.shape` [(8, 7)], `df.dtypes`, `df.head()`.
- Select: `df["Sales"].sum()` [33.75], `df["Wait"].median()` [3.75], `df[["Day","Sales"]].shape` [(8, 2)].
- Filter with a boolean mask (same as numpy): `df[df["Shift"] == "Morning"]` [4 rows] → mean wait [3.875]; two conditions with `&` [orders 101, 105]. `warnbox`: `&`/`|` with brackets, not `and`/`or`.
- New column: `df["Sales_THB"] = df["Sales"] * 35` [192.5 for order 101].
- Bridge: filtering does one group at a time; `groupby` does all groups at once.

**Code walkthrough (`codes/T02_M1_S1/summarizing.py`)**
1. Type in the 8-row table → pandas basics cells that match the "predict the output" blanks.
2. `groupby("Day")["Sales"].sum()` and match the note; `.plot.bar()` to connect to matplotlib.
3. `.agg(["mean", "count"])`: means with counts; `pivot_table` two-way count.
4. Load FoodSales from the first half and re-answer 2 of Dr. Nattida's Pivot Table questions (highest-quantity province, best-selling product type). Students compare with their Excel answers.
5. Homework: Q5 "best month" (year-month vs calendar month; 2020-06 vs November).

**Exit question:** "Machine A averages 12 defects/shift, Machine B 8. What else must you know before concluding B is better?" (count of shifts, production volume, i.e., the rate vs count issue).

**Admin in S1:** course map, two-layer philosophy, how to open Colab and Kaggle (5 min), AI policy.

---

#### S2 — Combining Tables: Keys, Joins, Wide ↔ Long

**Objectives**
- Identify primary/foreign keys; predict the row count of a join *before* running it.
- Choose inner vs left join and explain what the `NaN`s produced by a left join mean.
- Convert wide ↔ long and say which layout a given analysis needs.

**Hook:** the production log has machine IDs, but cavity count and line are in a separate master file. This is a VLOOKUP in Excel.

**Hand calculation**

`production_log` (6 rows) and `machines` (3 rows):

| date | machine_id | good | defect |   | machine_id | cavities | line |
| --- | --- | --- | --- | - | --- | --- | --- |
| 1 | IM-01 | 950 | 50 |   | IM-01 | 16 | L1 |
| 1 | IM-02 | 900 | 100 |  | IM-02 | 16 | L1 |
| 1 | IM-05 | 480 | 20 |   | IM-03 | 32 | L2 |
| 2 | IM-01 | 960 | 40 |   |  |  |  |
| 2 | IM-02 | 880 | 120 |  |  |  |  |
| 2 | IM-1  | 970 | 30 |   |  |  |  |

- Fill the result table of a **left join** on machine_id: rows [6]; cavities for IM-05 [NaN]; for `IM-1` [NaN].
- Rows of an **inner join**: [4]. Rows of a **right join**: [5] (IM-03 appears with no production).
- Why `IM-1` fails: key mismatch. The fix is to standardize the key *before* joining.
- Defect rate per line after fixing `IM-1 → IM-01`: L1 = [(50+100+40+120+30)/(950+50+900+100+960+40+880+120+970+30) = 340/5000 = 6.8%]. IM-05 remains unmatched.
- `warnbox`: average the *rates* vs compute rate from *totals*: the two answers differ. (Ask for both and compare.)
- Wide ↔ long: a 2 machines × 3 days wide table of defects → students write the 6-row long table [blanks]. `notebox`: long format is what `groupby` and plots want; wide format is what humans read.

**Code walkthrough (`codes/T03_M1_S2/joining.py`)**
1. Toy tables → `merge(how="left")`, `how="inner"` and match the row counts.
2. `indicator=True` to find unmatched keys.
3. Spine: `production_log` + `machines` + `shift_calendar`. Detect the inconsistent machine IDs, standardize with `str.upper().str.replace(...)`, join again, and compute defect rate per line × shift.
4. `melt` / `pivot_table` on daily defect counts.

**Exit question:** "After a left join, your table has more rows than the left table. What happened?" (duplicate keys on the right, i.e., a many-to-many join).

---

#### S3 — Data Quality: Missing Values, Duplicates, Timestamps

**Objectives**
- Classify *why* data is missing (sensor outage, not applicable, sentinel value) and choose drop / ffill / interpolate / median accordingly.
- Detect exact and key-based duplicates.
- Parse and standardize timestamps, including Thai Buddhist-year exports.

**Hook:** barrel temperature log from IM-02 with gaps. The engineer asks, "What was the temperature at 10:03?"

**Hand calculation**

Barrel temperature, 1-minute readings:

| t | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| °C | 200 | 202 | NaN | 206 | 208 | NaN | NaN | 214 |

- Forward fill: t3 [202], t6 [208], t7 [208].
- Linear interpolation: t3 [204], t6 [210], t7 [212].
- Fill with mean of observed: mean = [1030/5 = 206] → t3, t6, t7 all [206].
- `notebox`: interpolation fits a drifting process; ffill fits a setpoint that only changes on command; mean-fill destroys time structure, so never use it for time series.
- Sentinel values: a mold temperature of −999 °C is [not a real value → replace with NaN *before* computing statistics]. Compute the mean of {60, 61, −999, 59} with and without the fix: [−204.75 vs 60].
- Duplicates: a 6-row table containing one exact duplicate and one same-timestamp-different-value row → which to drop [exact]; which needs investigation [the conflicting one].
- Buddhist year: `15/01/2568 08:30` → [2025-01-15 08:30] (year − 543; day-first).

**Code walkthrough (`codes/T04_M1_S3/data_quality.py`)**
1. Toy series → `ffill()`, `interpolate()`, `fillna(mean)` and match the note.
2. Spine `sensor_log`: `isna().sum()`, missingness by machine and hour (the 3-hour IM-02 outage becomes visible), `-999 → NaN`.
3. `duplicated()` vs `duplicated(subset=[...])`.
4. `sensor_log_legacy`: rename columns, convert the Buddhist year, `pd.to_datetime(dayfirst=True)`, `concat` with the main log.
5. A one-cell "data quality report" (rows in, rows dropped, rows imputed) as the habit to keep.

**Exit question:** "A 3-hour gap during an outage: should you interpolate it?" (no, because the machine was not running; flag it instead).

---

#### S4 — Outliers and Time Aggregation

**Objectives**
- Compute IQR fences and z-scores by hand; know which software convention for quartiles is used.
- Understand **masking**: one large outlier inflates s, so the z-score can fail to flag it.
- Distinguish a sensor glitch (remove) from a real process event (keep and investigate).
- Aggregate time series to shift/hour level (`resample`), which sets up the subgroups used in SPC.

**Hand calculation**

10 injection pressure readings (bar), already sorted:
`48, 50, 51, 52, 52, 53, 54, 55, 56, 95`

- Quartiles with the linear-interpolation method (same as numpy/pandas default; position = (n−1)p):
  Q1 position [2.25] → Q1 = [51 + 0.25(52−51) = 51.25]; Q3 position [6.75] → Q3 = [54.75]
- IQR = [3.5]; lower fence = [51.25 − 1.5(3.5) = 46.0]; upper fence = [54.75 + 5.25 = 60.0] → flagged: [95].
- Mean = [56.6]; s = [√(1688.4/9) = 13.70]; z(95) = [38.4/13.70 = 2.80] → *not* flagged by |z| > 3.
- `resultbox`: IQR is robust; z-score is not, because the outlier inflates the s used to detect it.
- `warnbox`: textbook quartile methods (e.g., the median-of-halves method) give slightly different Q1/Q3. In this course we use the pandas default so that hand calculation and code match.

Time aggregation: 6 hourly readings → shift mean and max by hand [blanks]; a 3-point rolling mean [blanks].

**Code walkthrough (`codes/T05_M1_S4/outliers.py`)**
1. Toy data → `quantile()`, fences, `scipy.stats.zscore` and match the note (including the masking result).
2. Spine `inj_pressure_bar`: boxplot by machine; IQR flags. Plot the flagged points over time. Isolated single-minute spikes = glitches; a 40-minute plateau = a real event that should be kept.
3. `resample("h")` / by shift: mean, max, count. Rolling mean overlay.
4. Export the clean, joined table (the Module 1 product).

**Assignment 1 (out):** cleaning report on a *different* machine/period of the spine data. Students receive a working notebook and must answer interpretation questions: which imputation and why, which outliers removed and why, the before/after row counts.

---

### Module 2 — Statistical Process Control (Weeks 3–4)

Module goal: decide whether a process is stable, detect when it changes (fast or slow), and judge whether it can meet specification.

The students' QC course covered SPC concepts. Here the value added is:
1. the batch vs real-time framing;
2. doing it on timestamped data at scale;
3. choosing the right chart for the signal type.

#### S5 — Variation, Batch vs Real-Time SPC, X̄-R Chart  *(Quiz 1 at start, 20 min)*

**Objectives**
- Common-cause vs assignable-cause variation; control limits ≠ specification limits.
- Batch vs real-time SPC (table kept from v1, in the note as a `notebox`).
- Rational subgrouping (connects to `resample` from S4).
- Construct and read an X̄-R chart.

**Hand calculation**

Cap weight (g), n = 5 per subgroup, 10 subgroups. Students compute subgroups 1–2 from raw data; X̄ and R for subgroups 3–10 are given.

| Subgroup | Raw values | X̄ | R |
| --- | --- | --- | --- |
| 1 | 2.48, 2.52, 2.50, 2.47, 2.53 | [2.500] | [0.06] |
| 2 | 2.51, 2.55, 2.49, 2.54, 2.56 | [2.530] | [0.07] |
| 3–10 | given | 2.490, 2.510, 2.470, 2.490, 2.480, 2.500, **2.570**, 2.460 | 0.09, 0.12, 0.08, 0.10, 0.11, 0.13, 0.09, 0.15 |

- X̄̄ = [25.00/10 = 2.500]; R̄ = [1.00/10 = 0.100]
- Constants (n = 5): A₂ = 0.577, D₃ = 0, D₄ = 2.114
- X̄ chart: UCL = [2.5577], LCL = [2.4423]; R chart: UCL = [0.2114], LCL = [0]
- Signal: subgroup [9] above UCL; R chart [in control] → interpretation [mean shift, not increased spread].
- Phase I revision: drop subgroup 9 (assignable cause found) → new X̄̄ = [22.43/9 = 2.492], R̄ = [0.91/9 = 0.101].
- `warnbox`: spec 2.50 ± 0.15 g. *Every* point is within spec, but subgroup 9 is still a signal. In control ≠ in spec.

**Code walkthrough (`codes/T06_M2_S5/xbar_r.py`)**
1. Toy table → limits match the note (constants hard-coded from a small table, no SPC library: the formula is the point).
2. Battery thickness (first half): reshape 1,000 rows into 200 subgroups of 5 → X̄-R chart. Is the battery process stable?
3. Spine `qc_weights`: `groupby(["machine_id","subgroup_id"])` → X̄-R chart per machine. IM-04 shows its resin-lot shift; IM-02 shows its R-chart signal.
4. A reusable `xbar_r_chart(df)` function given to students (read and use, not write).

---

#### S6 — I-MR Chart, Run Rules, Phase I vs Phase II

**Objectives**
- When subgroups are impossible (one measurement per batch or per hour, slow processes) → I-MR.
- Western Electric run rules: detect patterns before any point crosses a limit.
- Phase I (establish limits from historical data) vs Phase II (monitor new data against fixed limits).

**Hand calculation**

Phase I, 10 hourly mold temperatures (°C):
`50, 48, 49, 52, 50, 48, 49, 52, 50, 52`

- Moving ranges: [2, 1, 3, 2, 2, 1, 3, 2, 2] → MR̄ = [18/9 = 2.0]; x̄ = [500/10 = 50.0]
- I chart: UCL = x̄ + 2.66·MR̄ = [55.32], LCL = [44.68]; MR chart UCL = 3.267·MR̄ = [6.534]
- σ̂ = MR̄/d₂ = [2.0/1.128 = 1.773] → zone boundaries: 1σ [51.77], 2σ [53.55]

Phase II, new readings: `51, 52, 54, 55`

- Any point beyond UCL? [No]
- Rule "2 of 3 consecutive beyond 2σ on the same side": points [54, 55] → signal at reading [4].
- `notebox`: run rules trade more false alarms for faster detection.

**Code walkthrough (`codes/T07_M2_S6/imr_rules.py`)**
1. Toy data → limits and zones match the note; a small function that checks rules 1–4 on a Series.
2. Spine: hourly mean of `mold_temp_C` (from the S3 cleaned log). Phase I = days 1–5 → limits; Phase II = days 6–14 monitored against them.
3. Which rule fires first for which machine? A table of first-signal timestamps.

---

#### S7 — EWMA: Detecting Small Shifts in Real Time

**Objectives**
- Why Shewhart charts are slow for small shifts (they use only the current point).
- EWMA as a weighted memory of past points; the role of λ.
- EWMA as the natural chart for real-time monitoring (connects to the S5 framing).

**Hand calculation**

Target μ₀ = 50, σ = 2 (from S6), λ = 0.2, L = 3, z₀ = 50.
New readings: `52, 51, 53, 52, 54, 53`

- zₜ = λxₜ + (1−λ)zₜ₋₁ (`resultbox`)
- z₁ = [0.2·52 + 0.8·50 = 50.40], z₂ = [50.52], z₃ = [51.02], z₄ = [51.21], z₅ = [51.77], z₆ = [52.02]
- Steady-state limits: μ₀ ± Lσ√(λ/(2−λ)) = 50 ± 3·2·[√(0.2/1.8) = 1/3] = [48.0, 52.0]
- Signal at t = [6] (z₆ = 52.02 > 52.0), while no individual reading exceeds the I-chart UCL of 55.32.
- `notebox`: exact (time-varying) limits are narrower for small t; we use steady-state limits by hand, and the code shows both.
- Discussion: λ = 1 gives [the I chart]; small λ gives [long memory, so small shifts are detected faster but large ones more slowly].

**Code walkthrough (`codes/T08_M2_S7/ewma.py`)**
1. Toy data → z values and limits match the note.
2. Spine IM-03 cap weight (subgroup means): X̄ chart vs EWMA side by side. Measure the hours from the day-8 shift until the first signal on each chart.
3. A λ slider (`ipywidgets`, which works in Colab) to show the trade-off.

**Optional reading (appendix):** tabular CUSUM with the same data.

---

#### S8 — Process Capability + Monitoring Dashboard

**Objectives**
- Cp (potential) vs Cpk (actual, penalizes off-center processes).
- Capability is only meaningful for an in-control process (order: S5–S7 first, then S8).
- σ estimate from R̄/d₂ vs overall s (Cpk vs Ppk), briefly.
- See how Phase II monitoring looks as a shared dashboard.

**Hand calculation**

Cap weight spec: LSL = 2.35, USL = 2.65 g. A stable process with μ = 2.53, σ = 0.04.

- Cp = (USL − LSL)/6σ = [0.30/0.24 = 1.25]
- Cpk = min[(USL−μ)/3σ, (μ−LSL)/3σ] = min([0.12/0.12 = 1.00], [0.18/0.12 = 1.50]) = [1.00]
- If the process were re-centered at 2.50: Cpk = [1.25]. Lesson: [the process has enough precision; the problem is centering, so adjust the setpoint rather than buying a new machine].
- From S5: σ̂ = R̄/d₂ = [0.100/2.326 = 0.043] (d₂ = 2.326 for n = 5).
- `warnbox`: a high Cpk on an out-of-control process is meaningless.

**Code walkthrough (`codes/T09_M2_S8/capability.py`)**, about 35 min
1. Toy data → Cp and Cpk match the note.
2. Spine: Cp/Cpk per machine (IM-01 for reference; IM-03 has good Cp but poor Cpk). Histogram with spec lines.
3. Battery thickness (first half): its histogram is skewed, with a floor at 5.000 cm. Cpk computed with normal formulas is misleading here; compare it with the actual fraction outside spec. A short caution, not a full non-normal capability lesson.

**Looker Studio segment** (about 25 min, demo only, students optional)
- Python exports Phase II subgroup means + Phase I limits to a Google Sheet (`gspread` in Colab).
- Looker Studio: a time series of X̄ per machine with UCL/CL/LCL as reference lines, a machine filter, and scorecards for the latest Cpk per machine.
- The message: the *statistics* are computed in Python (Phase I, batch); the *dashboard* is how the plant floor watches Phase II. Mention alternatives (Excel + Power BI, Grafana) without recommending one. Looker Studio is used because it needs only a Google account.

**Assignment 2 (out):** SPC report on the spine data for one assigned machine. Students choose the chart type, set the Phase I limits, identify signals, classify each signal as a mean shift or a variance change, and give a capability verdict. They are given output and must write the interpretation.

---

### Module 3 — Design of Experiments (Weeks 5–6)

Module goal: move from "watching" a process to "changing it deliberately" and deciding, with statistical evidence, which factor settings matter.

#### S9 — Why Experiment? Hypothesis Testing Primer  *(Quiz 2 at start, 20 min)*

**Objectives**
- Observational data (first-half regression) vs designed experiments; correlation ≠ causation, revisited with a factory example.
- The logic of a test: H₀, test statistic, sampling distribution, p-value, α, Type I/II errors.
- Two-sample t-test as the simplest experiment.

**Hand calculation**

Melt flow index from two resin suppliers, 4 samples each:
A: `10, 12, 11, 13`, B: `14, 13, 15, 14`

- x̄_A = [11.5], x̄_B = [14.0]; SS_A = [5], SS_B = [2]
- s²_p = [(5 + 2)/6 = 1.167]; s_p = [1.080]
- t = (14.0 − 11.5)/(s_p√(1/4 + 1/4)) = [2.5/0.764 = 3.27]
- t_crit (df = 6, α = 0.05, two-sided) = 2.447 → [reject H₀]
- Interpretation in words: [the difference is much larger than the sample-to-sample noise we would expect if the suppliers were equal].
- `notebox`: a p-value is *not* the probability that H₀ is true.
- Keep t² = [10.71] for S10.

**Code walkthrough (`codes/T10_M3_S9/hypothesis.py`)**
1. Toy data → `scipy.stats.ttest_ind(equal_var=True)` matches t, and here is the p-value.
2. Simulation: draw many samples under H₀ and plot the histogram of t. Where does 3.27 fall? This makes "p-value" concrete without theory.
3. The first-half regression output again: what "Significance F" was actually testing.

---

#### S10 — One-Way ANOVA and Tukey HSD

**Objectives**
- Decompose total variation into between-group and within-group variation.
- The F ratio as signal/noise; the ANOVA table.
- Tukey HSD: which pairs differ.
- Residual checks (connects to the first-half residual plots).

**Hand calculation**

Cycle time (s) on three machines, 4 runs each:

| Machine | Runs | Mean | SS within |
| --- | --- | --- | --- |
| IM-01 | 9, 11, 10, 10 | [10] | [2] |
| IM-02 | 11, 14, 12, 11 | [12] | [6] |
| IM-03 | 13, 15, 14, 14 | [14] | [2] |

- Grand mean = [12]; SS_treatment = 4[(10−12)² + 0 + (14−12)²] = [32]; SS_error = [10]; SS_total = [42]
- ANOVA table: df [2, 9, 11]; MS [16, 1.111]; F = [14.4]; F_crit(2, 9, 0.05) = 4.26 → [reject H₀]
- Tukey: q(3, 9, 0.05) = 3.95; HSD = 3.95·√(1.111/4) = [2.08]
  - IM-02 − IM-01 = [2] → [not significant]; IM-03 − IM-02 = [2] → [not significant]; IM-03 − IM-01 = [4] → [significant]
- `notebox`: F says "something differs"; Tukey says "only IM-01 vs IM-03". Middle groups can be indistinguishable from both ends.
- Callback: with the two S9 groups, the ANOVA F = [10.71] = t². The t-test is ANOVA with two groups.

**Code walkthrough (`codes/T11_M3_S10/anova.py`)**
1. Toy data → `statsmodels` `ols("y ~ C(machine)")` + `anova_lm` matches every number in the table.
2. `pairwise_tukeyhsd` matches the HSD conclusions.
3. Spine `resin_lots` (4 suppliers × 6 replicates): ANOVA → Tukey isolates S3; residual vs fitted plot and normal Q–Q plot.

---

#### S11 — 2² Factorial: Effects, Interaction, ANOVA

**Objectives**
- Why vary factors *together* rather than one at a time (OFAT misses interactions).
- Coded levels (−1/+1), the sign table, the contrast method for effects.
- Interaction plots: parallel lines mean no interaction.
- SS from contrasts; the ANOVA table for a 2² design.

**Hand calculation**

Shrinkage (‰), A = melt temperature (220/240 °C), B = hold pressure (400/600 bar), 2 replicates:

| Run | A | B | Replicates | Total |
| --- | --- | --- | --- | --- |
| (1) | − | − | 18, 20 | [38] |
| a | + | − | 14, 16 | [30] |
| b | − | + | 15, 13 | [28] |
| ab | + | + | 16, 18 | [34] |

- AB column signs: [+, −, −, +]
- Effect A = (a + ab − b − (1))/2n = [(30+34−28−38)/4 = −0.5]
- Effect B = [−1.5]; Effect AB = [(34+38−30−28)/4 = +3.5]
- SS = contrast²/(4n): SS_A = [0.5], SS_B = [4.5], SS_AB = [24.5]; SS_T = [37.5]; SS_E = [8.0] (check: each cell's SS = 2)
- ANOVA: MS_E = [2.0]; F_A = [0.25], F_B = [2.25], F_AB = [12.25]; F_crit(1, 4, 0.05) = 7.71 → only [AB] significant
- Interaction plot sketched by hand: lines [cross].
- Decision: the lowest mean shrinkage is at [A low, B high], with mean [14]. `warnbox`: the main effects alone would have said "neither factor matters". With a strong interaction, interpret the *cells*, not the main effects.

**Code walkthrough (`codes/T12_M3_S11/factorial_2x2.py`)**
1. Toy data → effects by sign-table multiplication in pandas; `ols("y ~ A*B")` and `anova_lm` match the note.
2. Interaction plot with `statsmodels.graphics.factorplots.interaction_plot` or plain matplotlib.
3. Show OFAT on the same data: start at (−,−), change A first and then B, and see the optimum being missed.

---

#### S12 — 2³ Factorial with Regression; Reading Model Output

**Objectives**
- Extend the sign table to 3 factors (8 runs, 7 effects).
- Regression on coded factors: **coefficient = effect / 2**, intercept = grand mean.
- Read a `statsmodels` summary: coefficients, p-values, R²; pick the important effects.
- Confounding / aliasing (concept only), and why replicates matter.

**Hand calculation**

Single replicate, run means (A = melt temperature, B = hold pressure, C = cooling time):

| Run | (1) | a | b | ab | c | ac | bc | abc |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ȳ | 20 | 16 | 20 | 16 | 14 | 16 | 14 | 16 |

(B− and B+ rows are identical by design, so every effect involving B is exactly 0.)

- Fill in the AC column of the sign table: [+, −, +, −, −, +, −, +]
- Effect A = [(16+16+16+16 − 20−20−14−14)/4 = −1]; Effect C = [(14+16+14+16 − 20−16−20−16)/4 = −3]; Effect AC = [(20+20+16+16 − 16−16−14−14)/4 = +3]; Effect B = [0]
- Regression coefficients: β_A = [−0.5], β_C = [−1.5], β_AC = [+1.5]; intercept = [132/8 = 16.5]
- Predicted shrinkage at A = −1, C = +1 (B irrelevant): [16.5 + 0.5 − 1.5 − 1.5 = 14.0]
- `notebox`: with 8 runs and 7 effects there are no df for error. This is why we replicate (the spine data has 2 replicates), or use a half-normal plot.

**Code walkthrough (`codes/T13_M3_S12/factorial_2k.py`)**
1. Toy data → `ols("y ~ A*B*C")` coefficients = effects/2 (match the note).
2. Spine `doe_shrinkage` (16 runs): full model → drop insignificant terms → final model; interaction plots for A × C; main-effect plot for B (flat).
3. Build the design matrix with `itertools.product` (no extra package needed).
4. Recommend settings and predicted shrinkage, written as a one-paragraph memo to a process engineer.

**Appendix (optional):** 2³⁻¹ half fraction, the alias structure. RSM is out of scope: pointer to Montgomery Ch. 11.

**Assignment 3 (out):** given full output of a 2³ analysis on a different response (`wall_thickness_mm`), choose the significant effects, interpret the interaction plots, and recommend settings.

---

### Week 7 — Integration and Mini Project

#### S13 — Putting It Together + Project Clinic

- One continuous case on the spine data (about 45 min, instructor-led): raw exports → clean and join (M1) → control chart reveals an IM-03 shift (M2) → experiment to find robust settings (M3) → recommendation.
- Short note `_case_study.tex`: a decision checklist ("which chart?", "which test?", "which imputation?"). This is the one page students should keep.
- Project clinic (about 45 min): groups bring their sister-plant analysis so far.

#### S14 — Mini Project Presentations

**Mini project** (individual or pairs; sister-plant data "Ping River Packaging"):
1. **Data preparation:** join the logs, handle missing values, duplicates and outliers, and justify every choice (with a before/after row count table).
2. **Process monitoring:** choose and build the appropriate chart(s); identify and classify signals; capability verdict.
3. **Factorial analysis:** analyze the embedded 2³ experiment; recommend settings.
4. **Hand verification:** recompute *one* key number by hand (one control limit, one effect, or one F value) and show that it matches the code.
5. *(Optional)* A monitoring dashboard (Looker Studio or any other tool).

Deliverables: notebook + 4–6 page report with narrative + 8-minute presentation with Q&A. In the Q&A, each student must explain one cell of their own code.

---

## 6. Assessment

| Component                                     | Weight | Format                                                       |
| --------------------------------------------- | ------ | ------------------------------------------------------------ |
| Quiz 1 (S5) and Quiz 2 (S9), 20 min each      | 30%    | Closed-book hand calculation on toy-sized data (AI-proof)    |
| Assignments 1–3 (after S4, S8, S12)           | 30%    | Interpret provided notebook output; justify decisions        |
| Mini project                                  | 30%    | Report + presentation + one hand-verified result             |
| Attendance and participation (exit questions) | 10%    | —                                                            |

Quiz scope: Quiz 1 = S1–S4 (groupby by hand, join row counts, imputation, IQR/z-score). Quiz 2 = S5–S8 (X̄-R or I-MR limits, a run rule, one EWMA step, Cp/Cpk). DOE (S9–S12) is assessed through Assignment 3 and the project. *(Open item: add a short Quiz 3 in S13?)*

---

## 7. Production Checklist (per session)

For each session Sxx:
- [ ] `lectures/TXX_MX_SX/_<topic>.tex` (bullet-sentence style): note with `\sol{}` blanks; compile student + solution copies via `latex.ps1`
- [ ] `codes/TXX_MX_SX/<topic>.py`: `# %%` cells; first cells reproduce the toy table exactly
- [ ] Data used is accessible by URL from Colab (no upload)
- [ ] 1 exit question (+ 1–2 candidate quiz questions in the same style)

Shared:
- [ ] `data/generate_lanna.py` (seeded) → spine files + answer-key table (Section 3.2)
- [ ] `data/generate_pingriver.py` → project data (different seed and faults)
- [ ] Convert first-half Battery / Defects / FoodSales sheets to CSV
- [ ] Small SPC constants table (A₂, D₃, D₄, d₂ for n = 2–10) as a handout appendix

---

## 8. Design Decisions and Rationale

**Why no Python syntax lectures?** Students have taken Intro to Python, and AI assistants now write routine pandas code well. The scarce skill is knowing *what* the code should compute and whether the output makes sense. Every code walkthrough therefore starts by reproducing a hand-calculated result. Code is shown and explained, not dictated.

**Why Colab/Kaggle instead of local install?** Last year's install session cost ~1.5 h and failed on lab PCs. A browser notebook removes that cost entirely, and pandas, scipy, statsmodels and matplotlib are preinstalled.

**Why one synthetic plant?** It provides (1) industrial realism without confidentiality issues, (2) known injected faults, so the instructor knows the "right" answer, and (3) continuity: students meet the same machines in cleaning, SPC and DOE. A sister plant for the project prevents copying class answers while allowing reuse of class code.

**Why reuse first-half data?** Seeing the Battery and FoodSales data again in pandas makes the Excel → Python transition concrete and shows the two halves as one course.

**Why only a short Looker Studio segment?** The value of a dashboard for Phase II monitoring is worth showing once. The course should not depend on, or recommend, a particular vendor platform; it stays optional in the project.

**Why the hypothesis-testing primer (S9)?** The first half used p-values only as a rule of thumb. ANOVA and factorial analysis cannot be understood without the H₀ / test statistic / p-value logic, so it gets one dedicated session.

**Why drop RSM, and keep CUSUM optional?** Seven weeks cannot cover ANOVA and factorials from scratch *and* RSM with adequate depth. CUSUM and EWMA answer the same question (small shifts); EWMA is easier to compute by hand and to tune, so it is the one taught.

**Why the batch vs real-time framing?** It gives students a practical decision rule ("which mode does this process need?") and motivates the progression X̄-R → I-MR → EWMA, rather than presenting it as a list of charts.

---

## 9. Open Items

1. Quiz 3 on DOE in S13, or leave DOE to the assignment and project only?
2. Hosting the data: course website (`deploy.ps1`) or a public GitHub repo raw URL?
3. Project groups: individual vs pairs?
4. The Battery thickness spec for S8: the data has a floor at 5.000 cm with right skew (mean 5.10, s 0.098). Pick an upper spec, e.g. USL = 5.40, so that the normal-theory Cpk and the observed fraction outside spec disagree visibly.
5. Battery thickness in S5 X̄-R: subgroup means of a skewed variable are approximately normal (n = 5). This is a nice side note on why subgrouping helps.
