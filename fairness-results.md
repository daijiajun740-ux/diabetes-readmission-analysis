# Fairness / Subgroup Analysis — Results

Run locally on the raw `diabetic_data.csv` (101,766 encounters) with `fairness_analysis.py`.
The original model was replicated exactly first: patient-level 80/20 split
(GroupShuffleSplit, random_state=42), 8 numeric features, standardised,
logistic regression with `class_weight='balanced'` → test AUC 0.629,
recall 0.456, precision 0.162 (matches Week 6). Subgroup results below are
from that same model and test set (n=20,153). Note: this dataset has no
distance-to-hospital field, so distance could not be analysed.

## 1. Readmission rate by subgroup (full data)

### Race (chi-square p < 0.001, driven largely by the Unknown group and large n)
| Group | n | 30-day readmission |
|---|---|---|
| Caucasian | 76,099 | 11.29% |
| AfricanAmerican | 19,210 | 11.22% |
| Hispanic | 2,037 | 10.41% |
| Asian | 641 | 10.14% |
| Other | 1,506 | 9.63% |
| Unknown (missing) | 2,273 | 8.27% |

The two largest groups have nearly identical crude rates (11.29% vs 11.22%).
Smaller groups show somewhat lower crude rates, but these are unadjusted and
the small groups have wide uncertainty.

### Payer code (chi-square p < 0.001) — wider spread than race
Highest: OG 13.17% (n=1,033), MD 11.78% (n=3,532), MC 11.75% (n=32,439).
Lowest: PO 7.43% (n=592), CP 8.45% (n=2,533), BC 9.15% (n=4,655).
Caveat: payer_code is missing for 40,256 encounters (39.6%), so payer
comparisons rest on incomplete data — one reason it was dropped from the
model in Week 2. Codes are reported as recorded in the dataset.

### Gender: Female 11.25% vs Male 11.06% (p = 0.54, no significant difference)

### Age (p < 0.001): highest in [20-30) at 14.24%, then [80-90) 12.08% and
[70-80) 11.77%; lowest in [10-20) at 5.79% and [50-60) at 9.67%.
The young-adult peak is a hypothesis-generating finding only (unadjusted).

## 2. Model performance by subgroup (test set, threshold 0.5)

### By race
| Group | n | AUC | Recall | Precision | FPR |
|---|---|---|---|---|---|
| AfricanAmerican | 3,847 | 0.632 | 0.459 | 0.165 | 0.289 |
| Caucasian | 15,089 | 0.625 | 0.456 | 0.162 | 0.286 |
| Hispanic | 393 | 0.679 | 0.516 | 0.165 | 0.224 |
| Other | 289 | 0.682 | 0.483 | 0.226 | 0.185 |
| Unknown | 410 | 0.632 | 0.238 | 0.074 | 0.162 |

- For the two largest groups, performance is very similar (AUC 0.632 vs
  0.625; recall 0.459 vs 0.456) — no large disparity detected between
  AfricanAmerican and Caucasian patients in this simple model.
- Hispanic/Other estimates rest on only 31 and 29 readmissions — too small
  to conclude the model works better there.
- The Unknown-race group is where the model performs worst on recall
  (0.238) and precision (0.074): patients with missing race data are the
  ones the model would most often miss. Missingness itself is a fairness
  issue. (Asian test n < 200, not reported.)

### By payer code (test set, groups with n ≥ 200)
AUC ranges from 0.567 (CP, recall 0.306) and 0.608 (UN, recall 0.341) to
0.708 (BC) and 0.733 (OG, n=219). Recall is highest for MD (0.537) and
HM (0.527); false-positive rate is highest for MC (0.335). Performance is
less even across payer groups than across the two largest race groups, but
39.6% missing payer data limits any conclusion.

### By gender: Female AUC 0.626 / recall 0.461 vs Male AUC 0.634 / recall 0.450 — similar.

## 3. Honest interpretation
- No large crude readmission gap between the two largest racial groups, and
  model performance is similar for them; this does not prove fairness —
  rates are unadjusted, the model uses only utilisation features, and
  utilisation itself can encode access differences (the Obermeyer concern).
- The clearest signals are (a) wider variation by payer and age than by
  race/gender, and (b) worst recall in the missing-race group.
- All subgroup estimates for small groups are unstable; nothing here is
  causal or clinically actionable. Next steps if extended: adjusted
  (multivariable) subgroup rates, calibration by group, and confidence
  intervals via bootstrap.
