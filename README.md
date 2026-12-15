# Diabetes 30-Day Hospital Readmission Analysis

An independent learning project by Jiajun Dai, Master of Nursing
(Pre-Registration) student at the University of Wollongong, interested in
clinical research, health informatics, and nursing/AI. The aim is to
practise the full workflow — data cleaning, statistics, modelling, and
fairness checking — on real clinical data, and to report results honestly,
including where the model is weak.

## Research Question

Which patient characteristics and healthcare utilisation factors are
associated with 30-day hospital readmission among diabetes inpatients, can
a simple model identify high-risk patients, and does it perform evenly
across patient subgroups?

## Data Source

UCI Machine Learning Repository, [*Diabetes 130-US Hospitals for Years
1999–2008*](https://doi.org/10.24432/C5230J): 101,766 encounters, 71,518
unique patients, 50 variables.
Outcome: readmission within 30 days (`<30`), 11,357 encounters (11.16%).

## Methods

- **Cleaning:** removed variables with >95% missingness (`weight`,
  `max_glu_serum`) and `payer_code` (39.6% missing) from the model data;
  categorical missing values coded as `Unknown`; missing HbA1c coded as
  `Not measured` rather than imputed, because whether the test was ordered
  is itself clinically meaningful.
- **Descriptive/statistics:** group comparisons and chi-square tests
  (association only, no causal claims).
- **Modelling:** eight numeric utilisation features (length of stay, lab
  procedures, procedures, medications, prior outpatient/emergency/inpatient
  visits, number of diagnoses). **Patient-level 80/20 train–test split**
  (GroupShuffleSplit on `patient_nbr`) so the same patient never appears in
  both sets — preventing data leakage. Compared logistic regression
  (standardised, `class_weight='balanced'`) with random forest.
- **Fairness/subgroup analysis:** crude readmission rates by race, payer
  code, gender, and age; subgroup AUC, recall, precision, and
  false-positive rate of the chosen model on the held-out test set
  (`fairness_analysis.py`).

## Key Findings

- Readmitted patients had roughly twice the prior inpatient visits
  (1.22 vs 0.56) and emergency visits (0.36 vs 0.18) of non-readmitted
  patients; prior inpatient visits were the strongest predictor
  (coefficient 0.372).
- Having an HbA1c test recorded was associated with lower readmission
  (9.7–10.0% vs 11.42% when not measured, p < 0.001) — association, not
  evidence that testing itself prevents readmission.
- Logistic regression (test AUC 0.629, recall 0.46, precision 0.16)
  outperformed random forest (AUC 0.584) and is more interpretable, so it
  was selected. Discrimination is modest, with many false positives.

## Fairness / Subgroup Findings

- Crude readmission rates were nearly identical for the two largest racial
  groups (Caucasian 11.29%, AfricanAmerican 11.22%); Hispanic 10.41%,
  Asian 10.14%, Other 9.63%, Unknown 8.27% (unadjusted; small groups have
  wide uncertainty).
- Variation was wider by payer code (7.43%–13.17%) and age (highest in
  [20–30) at 14.24%) than by race or gender (Female 11.25% vs Male 11.06%,
  p = 0.54). Payer comparisons are limited by 39.6% missing payer data.
- Model performance was similar for AfricanAmerican (AUC 0.632, recall
  0.459) and Caucasian (AUC 0.625, recall 0.456) patients, but recall was
  much lower for patients with missing race (0.238) — missingness itself
  is a fairness concern. Small-group estimates (e.g. Hispanic, Other) rest
  on <35 readmissions and are unstable.
- Similar performance across groups does not prove fairness: rates are
  unadjusted and utilisation features can encode differences in access to
  care. Full tables: `fairness-results.md`.

## Limitations

Modest prediction performance (AUC 0.629); **not suitable for clinical
use**. Data are from 1999–2008 and may not reflect current practice. Only
numeric utilisation features were modelled (no diagnoses, medications, or
social determinants; the dataset has no distance-to-hospital field).
Subgroup rates are unadjusted, payer data are 39.6% missing, and all
results show association/prediction, not causation.

## Reproducibility

1. Download `diabetic_data.csv` from the [UCI repository](https://doi.org/10.24432/C5230J).
2. Run the analysis notebook end-to-end (cleaning → statistics → models);
   the patient-level split uses `random_state=42`.
3. Run the fairness analysis: `python fairness_analysis.py diabetic_data.csv`
   (requires pandas, scikit-learn, scipy). It replicates the original model
   (test AUC 0.629) before computing subgroup tables, and writes
   `fairness_results.json`.

## Contents

- [Analysis notebook](01_Diabetes_Readmission_Data_Exploration.ipynb)
- [Full report](diabetes_readmission_report_draft.md)
- [Fairness analysis script](fairness_analysis.py)
- [Fairness results](fairness-results.md)
