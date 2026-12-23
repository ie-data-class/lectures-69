"""Check that each planned lesson is really visible in the Lanna Caps data.

    uv run --no-project --with pandas,scikit-learn,xgboost,statsmodels \
        python dataset/check_lanna.py [prediction|clustering|forecast]

No argument runs all three parts. Exits with an error if a lesson is not visible.
"""

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
HERE = Path(__file__).parent
failed = []


def check(name, ok, detail):
    print(f"[{'ok' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        failed.append(name)


def prediction():
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.linear_model import LinearRegression, LogisticRegression
    from sklearn.metrics import average_precision_score as ap
    from sklearn.metrics import root_mean_squared_error as rmse
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    from xgboost import XGBClassifier

    raw = pd.read_csv(HERE / "shift_log.csv", parse_dates=["date"])
    check("S2 missing values", raw.vibration.isna().any() and (raw.barrel_temp == -999).any(),
          f"{raw.vibration.isna().sum()} NaN vibration, {(raw.barrel_temp == -999).sum()} sentinels")
    df = raw.replace({"barrel_temp": {-999: np.nan}})
    late = df.date >= df.date.min() + pd.Timedelta(days=135)
    num = ["machine_age", "barrel_temp", "inj_pressure", "vibration", "cycle_time", "energy_kwh"]
    X = pd.get_dummies(df[num + ["model", "shift"]], dtype=float)

    def split(cols, y):
        a, b = cols[~late], cols[late]
        med = a.median()
        return a.fillna(med), b.fillna(med), y[~late], y[late]

    # Regression: baseline, models, random vs time split
    y = df.scrap_kg
    a, b, ya, yb = split(X, y)
    forest = lambda: RandomForestRegressor(100, min_samples_leaf=3, n_jobs=4, random_state=0)
    base = rmse(yb, np.full(len(yb), ya.mean()))
    lin = rmse(yb, LinearRegression().fit(a, ya).predict(b))
    timed = rmse(yb, forest().fit(a, ya).predict(b))
    a2, b2, ya2, yb2 = train_test_split(X.fillna(X.median()), y, test_size=0.25, random_state=0)
    shuffled = rmse(yb2, forest().fit(a2, ya2).predict(b2))
    check("S3 models beat the baseline", max(lin, timed) < base,
          f"RMSE baseline {base:.2f}, linear {lin:.2f}, forest {timed:.2f}")
    check("S3 random split looks better", shuffled < 0.85 * timed,
          f"forest RMSE random {shuffled:.2f}, time {timed:.2f}")

    # Classification: rare failures, trees vs linear, leakage
    f = df.failure_next_shift
    check("S4 failures are rare", 0.025 < f.mean() < 0.06, f"{f.mean():.1%} positive")
    a, b, fa, fb = split(X, f)
    sc = StandardScaler().fit(a)
    logit = LogisticRegression(max_iter=1000).fit(sc.transform(a), fa)
    boost = lambda: XGBClassifier(n_estimators=150, max_depth=3, learning_rate=0.05, n_jobs=4)
    p_log = logit.predict_proba(sc.transform(b))[:, 1]
    p_xgb = boost().fit(a, fa).predict_proba(b)[:, 1]
    check("S6 XGBoost beats logistic", ap(fb, p_xgb) > 1.15 * ap(fb, p_log),
          f"average precision {ap(fb, p_xgb):.3f} vs {ap(fb, p_log):.3f} (chance {fb.mean():.3f})")
    acc_model, acc_none = ((p_xgb > 0.5) == fb).mean(), 1 - fb.mean()
    check("S4 accuracy is misleading", abs(acc_model - acc_none) < 0.01,
          f"XGBoost {acc_model:.3f} vs 'never fails' {acc_none:.3f}")
    cost = {th: 10000 * ((p_xgb < th) & (fb == 1)).sum() + 500 * ((p_xgb >= th) & (fb == 0)).sum()
            for th in (0.05, 0.1, 0.2, 0.5)}
    check("S4 0.5 is not the cheapest threshold", min(cost, key=cost.get) != 0.5,
          ", ".join(f"{k}: {v:,}" for k, v in cost.items()))
    al, bl, _, _ = split(X.assign(repair_minutes=df.repair_minutes), f)
    leak = ap(fb, boost().fit(al, fa).predict_proba(bl)[:, 1])
    check("S4 leaky column", leak > 0.97, f"average precision with repair_minutes {leak:.3f}")


def clustering():
    from sklearn.cluster import DBSCAN, HDBSCAN, KMeans
    from sklearn.metrics import adjusted_rand_score as ari
    from sklearn.metrics import silhouette_score
    from sklearn.preprocessing import StandardScaler

    df = pd.read_csv(HERE / "machine_profiles.csv")
    raw = df.drop(columns="machine_id")
    # avg_temp carries no group information, so it is left out except in the scaling lesson.
    use = raw.drop(columns="avg_temp")
    Z = StandardScaler().fit_transform(use)
    hdb = HDBSCAN(min_cluster_size=20, min_samples=5).fit_predict(Z)
    sizes = np.bincount(hdb[hdb >= 0])
    check("S9 HDBSCAN finds 4 groups + noise", len(sizes) == 4 and 5 <= (hdb == -1).sum() <= 30,
          f"sizes {sizes.tolist()}, noise {(hdb == -1).sum()}")
    best = 0
    for eps in np.arange(0.05, 2, 0.025):
        d = DBSCAN(eps=eps, min_samples=5).fit_predict(Z)
        best = max(best, ari(hdb, d))
    check("S9 no single eps matches", best < 0.93, f"best agreement of DBSCAN with HDBSCAN {best:.2f}")
    km = {k: KMeans(k, n_init=10, random_state=0).fit_predict(Z) for k in range(2, 8)}
    core = hdb >= 0
    check("S9 K-means (k=4) differs", ari(hdb[core], km[4][core]) < 0.95,
          f"agreement {ari(hdb[core], km[4][core]):.2f}; silhouette "
          + ", ".join(f"k={k}: {silhouette_score(Z, v):.2f}" for k, v in km.items()))
    Zall = StandardScaler().fit_transform(raw)
    r = ari(hdb[core], KMeans(4, n_init=10, random_state=0).fit_predict(raw)[core])
    s = ari(hdb[core], KMeans(4, n_init=10, random_state=0).fit_predict(Zall)[core])
    check("S8 scaling matters", s > r + 0.3, f"agreement with groups: raw {r:.2f}, scaled {s:.2f}")


def forecast():
    from statsmodels.tsa.holtwinters import ExponentialSmoothing
    from statsmodels.tsa.statespace.sarimax import SARIMAX
    from xgboost import XGBRegressor

    df = pd.read_csv(HERE / "demand_daily.csv", parse_dates=["date"])
    wide = df.pivot(index="date", columns="product_id", values="units").astype(float)
    h, folds = 7, 8
    n = len(wide)
    # Folds are spread over the last year.
    starts = [n - 7 * (1 + 6 * i) for i in range(folds)][::-1]

    def rolling(y, model):
        return np.mean([np.abs(y.values[s:s + h] - model(y.iloc[:s])).mean() for s in starts])

    naive = lambda y: np.repeat(y.iloc[-1], h)
    snaive = lambda y: y.values[-7:]
    ets = lambda y: ExponentialSmoothing(y.values, trend="add", damped_trend=True, seasonal="mul",
                                         seasonal_periods=7).fit().forecast(h)
    arima = lambda y: SARIMAX(y.values[-365:], order=(1, 0, 1), seasonal_order=(0, 1, 1, 7)
                              ).fit(disp=0).forecast(h)
    rows = {}
    for pid in ("P1", "P2"):
        y = wide[pid]
        rows[pid] = {k: rolling(y, m) for k, m in
                     dict(naive=naive, snaive=snaive, ets=ets, arima=arima).items()}
        r = rows[pid]
        text = ", ".join(f"{k} {v:.0f}" for k, v in r.items())
        check(f"S10 {pid} seasonal naive beats naive", r["snaive"] < r["naive"], "MAE " + text)
        check(f"S11-12 {pid} ETS and ARIMA beat seasonal naive",
              max(r["ets"], r["arima"]) < r["snaive"], "MAE " + text)

    # Direct 7-day-ahead XGBoost: lags of at least 7 days, train to end of 2024, test 2025.
    def lagged(pid, relative):
        d = df[df.product_id == pid].set_index("date")
        X = pd.DataFrame({f"lag{k}": d.units.shift(k) for k in (7, 14, 21, 28)})
        X["dow"], X["promo"], X["holiday"] = d.index.day_of_week, d.promo, d.holiday
        level = d.units.shift(7).rolling(28).mean()
        if relative:
            for k in (7, 14, 21, 28):
                X[f"lag{k}"] /= level
        ok = level.notna()
        X, y, level = X[ok], d.units[ok], level[ok]
        tr = X.index < "2025-01-01"
        m = XGBRegressor(n_estimators=300, max_depth=3, learning_rate=0.05, n_jobs=4)
        pred = m.fit(X[tr], (y / level if relative else y)[tr]).predict(X[~tr])
        pred = pred * level[~tr] if relative else pred
        return (y[~tr] - pred).abs().mean(), (y[~tr] - pred).mean(), y[tr].max(), y[~tr].max()

    x1 = lagged("P1", False)[0]
    d = df[df.product_id == "P1"].set_index("date").units
    s1 = (d - d.shift(7)).loc["2025"].abs().mean()
    check("S13 P1 XGBoost with lags beats seasonal naive", x1 < s1, f"MAE {x1:.0f} vs {s1:.0f}")
    plain, fixed = lagged("P5", False), lagged("P5", True)
    check("S13 P5 trees cannot extrapolate", plain[1] > 0 and fixed[0] < 0.85 * plain[0],
          f"MAE plain {plain[0]:.0f} (average under-forecast {plain[1]:.0f}), relative target "
          f"{fixed[0]:.0f}; max train {plain[2]}, max test {plain[3]}")


if __name__ == "__main__":
    parts = {"prediction": prediction, "clustering": clustering, "forecast": forecast}
    for name in sys.argv[1:] or parts:
        print(f"== {name}")
        parts[name]()
    sys.exit(f"Not visible: {failed}" if failed else 0)
