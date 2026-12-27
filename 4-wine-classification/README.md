# Wine Classification Model

**Live:** https://dataproacademy.tech/projects/data-science

**Problem:** predict which of three grape cultivars a wine came from, using 13 chemical measurements.

**Approach:** stratified train/test split, scaling inside a pipeline, three models compared by 5-fold cross-validation.

| Model | Cross-validation accuracy |
|---|---|
| Logistic regression | 98.5% |
| Random forest | 97.0% |
| Decision tree | 89.5% |

Logistic regression classified all 45 unseen test wines correctly. The dataset is small, so expect lower accuracy on wines from other sources.

## Run it
```
pip install scikit-learn
python wine_classification.py
```

**Data:** Wine dataset, UCI Machine Learning Repository, CC BY 4.0.
