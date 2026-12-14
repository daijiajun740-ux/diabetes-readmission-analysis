# Diabetes 30-Day Hospital Readmission Analysis

## Research Question
Which patient characteristics and healthcare utilization factors are associated with 30-day hospital readmission among diabetes patients, and can simple models identify high-risk patients?

## Data
UCI Diabetes 130-US Hospitals dataset: 101,766 encounters, 71,518 patients, 50 variables. Outcome: readmission within 30 days (11.16%).

## Methods
- Removed variables with >95% missingness (weight, max_glu_serum) and payer_code
- Categorical missing coded as 'Unknown'; missing HbA1c coded as 'Not measured'
- Patient-level 80/20 train-test split to prevent leakage
- Compared logistic regression and random forest on eight numeric utilization features

## Key Findings
- Readmitted patients had ~2x prior inpatient visits (1.22 vs 0.56) and emergency visits (0.36 vs 0.18)
- HbA1c testing associated with lower readmission (9.7-10.0% vs 11.42%, p < 0.001)
- Logistic regression AUC 0.629 outperformed random forest AUC 0.584
- Prior inpatient visits were the strongest predictor

## Limitations
Modest prediction performance; not suitable for clinical use. Data from 1999-2008, numeric features only, association not causation.

## Author
Jiajun Dai, Master of Nursing student, University of Wollongong. Interested in clinical research, health informatics, and nursing/AI.
