# Diabetes 30-Day Hospital Readmission Analysis

## Introduction
Hospital readmission within 30 days is a key quality indicator in diabetes care. This study used the UCI Diabetes 130-US Hospitals dataset (101,766 encounters) to examine which patient characteristics and healthcare utilization factors are associated with 30-day readmission, and whether simple prediction models can identify high-risk patients.

## Methods
We removed variables with over 95% missingness (weight, max_glu_serum) and payer_code. Categorical missing values were coded as 'Unknown'; missing HbA1c was coded as 'Not measured' to preserve its clinical meaning. The outcome was readmission within 30 days. Data were split by patient (80/20) to prevent leakage. We compared logistic regression and random forest using eight numeric utilization features, evaluating AUC, precision, and recall.

## Results
Of 101,766 encounters, 11.16% were readmitted within 30 days. Most patients were aged 60-80. Readmitted patients had more prior inpatient visits (1.22 vs 0.56) and emergency visits (0.36 vs 0.18). HbA1c testing was associated with lower readmission (9.7-10.0% vs 11.42%, p < 0.001). Logistic regression (AUC 0.629) outperformed random forest (AUC 0.584); prior inpatient visits were the strongest predictor.

## Discussion
Prior healthcare utilization was the strongest signal of readmission risk, suggesting that frequently admitted patients need targeted discharge support. However, prediction performance was modest (AUC 0.629), and this model is not suitable for clinical use. Limitations include old data (1999-2008), numeric features only, and no causal inference. Future work should add diagnosis, discharge disposition, and social factors.

## Conclusion
Simple models can identify prior utilization as a key risk marker, but richer clinical and social data are needed for useful prediction.
