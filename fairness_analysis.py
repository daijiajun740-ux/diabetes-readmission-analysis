"""Fairness / subgroup analysis for Diabetes 30-Day Readmission project.

Replicates the original Week 2 cleaning and Week 5-6 logistic regression
(8 numeric features, patient-level GroupShuffleSplit, random_state=42),
then adds subgroup readmission rates and subgroup model performance.
Run in Colab or locally:  python fairness_analysis.py diabetic_data.csv
"""
import sys, json
import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, recall_score, precision_score, confusion_matrix
from sklearn.model_selection import GroupShuffleSplit
from sklearn.preprocessing import StandardScaler

path = sys.argv[1] if len(sys.argv) > 1 else "diabetic_data.csv"
df = pd.read_csv(path)
df = df.replace("?", np.nan)
df["readmitted_30d"] = (df["readmitted"] == "<30").astype(int)
# Keep payer_code for subgroup analysis (it was dropped from the model data in Week 2)
for c in ["race", "payer_code", "gender", "age"]:
    df[c] = df[c].fillna("Unknown")

def subgroup_rates(col, min_n=200):
    g = df.groupby(col)["readmitted_30d"].agg(["count", "sum", "mean"]).reset_index()
    g.columns = [col, "n", "readmitted", "rate"]
    g = g[g["n"] >= min_n].sort_values("rate", ascending=False)
    ct = pd.crosstab(df[col], df["readmitted_30d"])
    chi2, p, dof, _ = chi2_contingency(ct)
    return g, chi2, p

results = {"n": int(len(df)), "overall_rate": float(df["readmitted_30d"].mean())}
for col in ["race", "payer_code", "gender", "age"]:
    g, chi2, p = subgroup_rates(col)
    results[col] = {"table": g.to_dict("records"), "chi2": float(chi2), "p": float(p)}
    print(f"\n== Readmission rate by {col} (chi2={chi2:.1f}, p={p:.3g}) ==")
    print(g.to_string(index=False, float_format=lambda x: f"{x:.4f}"))

# --- Model: same as Week 5-6 ---
features = ["time_in_hospital", "num_lab_procedures", "num_procedures",
            "num_medications", "number_outpatient", "number_emergency",
            "number_inpatient", "number_diagnoses"]
X, y, groups = df[features], df["readmitted_30d"], df["patient_nbr"]
gss = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
tr, te = next(gss.split(X, y, groups))
scaler = StandardScaler().fit(X.iloc[tr])
clf = LogisticRegression(max_iter=1000, class_weight="balanced")
clf.fit(scaler.transform(X.iloc[tr]), y.iloc[tr])
test = df.iloc[te].copy()
test["proba"] = clf.predict_proba(scaler.transform(X.iloc[te]))[:, 1]
test["pred"] = (test["proba"] >= 0.5).astype(int)

def perf(d):
    if d["readmitted_30d"].nunique() < 2:
        return None
    tn, fp, fn, tp = confusion_matrix(d["readmitted_30d"], d["pred"]).ravel()
    return {"n": int(len(d)), "positives": int(d["readmitted_30d"].sum()),
            "rate": float(d["readmitted_30d"].mean()),
            "auc": float(roc_auc_score(d["readmitted_30d"], d["proba"])),
            "recall": float(recall_score(d["readmitted_30d"], d["pred"], zero_division=0)),
            "precision": float(precision_score(d["readmitted_30d"], d["pred"], zero_division=0)),
            "fpr": float(fp / (fp + tn)) if fp + tn else None,
            "mean_predicted": float(d["proba"].mean())}

results["overall_test"] = perf(test)
print("\n== Overall test performance ==", json.dumps(results["overall_test"], indent=1))
for col in ["race", "payer_code", "gender"]:
    rows = {}
    for k, d in test.groupby(col):
        if len(d) >= 200:
            rows[str(k)] = perf(d)
    results[f"perf_by_{col}"] = rows
    print(f"\n== Test performance by {col} ==")
    for k, v in rows.items():
        print(k, {kk: (round(vv, 4) if isinstance(vv, float) else vv) for kk, vv in v.items()})

with open("fairness_results.json", "w") as f:
    json.dump(results, f, indent=1)
print("\nSaved fairness_results.json")
