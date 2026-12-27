"""Data science project: predict a wine's cultivar from 13 chemical measurements.

Data: the Wine dataset from the UCI Machine Learning Repository (CC BY 4.0), shipped with scikit-learn.
Run:  pip install scikit-learn
      python wine_classification.py [model.json]
"""
import json
import sys

from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

data = load_wine()
X, y = data.data, data.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)

# Compare three models with 5-fold cross-validation on the training data only
candidates = {
    "Logistic regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    "Decision tree": DecisionTreeClassifier(random_state=42),
    "Random forest": RandomForestClassifier(n_estimators=200, random_state=42),
}
scores = {name: cross_val_score(model, X_train, y_train, cv=5).mean() for name, model in candidates.items()}
for name, score in scores.items():
    print(f"{name:20s} cross-validation accuracy {score:.3f}")

# Logistic regression: accurate, and simple enough to run in a web browser
model = candidates["Logistic regression"].fit(X_train, y_train)
predicted = model.predict(X_test)
accuracy = accuracy_score(y_test, predicted)
matrix = confusion_matrix(y_test, predicted)
print(f"Test accuracy {accuracy:.3f} on {len(y_test)} unseen wines\n{matrix}")

if len(sys.argv) > 1:
    scaler, clf = model.steps[0][1], model.steps[1][1]
    example = [list(X_test[y_test == k][0]) for k in range(3)]
    json.dump({
        "features": data.feature_names,
        "min": X.min(axis=0).tolist(), "max": X.max(axis=0).tolist(),
        "mean": scaler.mean_.tolist(), "scale": scaler.scale_.tolist(),
        "coef": clf.coef_.tolist(), "intercept": clf.intercept_.tolist(),
        "scores": [[k, round(float(v), 3)] for k, v in scores.items()],
        "accuracy": round(float(accuracy), 3), "train": len(y_train), "test": len(y_test),
        "matrix": matrix.tolist(), "examples": example,
        "check": model.predict_proba(example).tolist(),
    }, open(sys.argv[1], "w"), indent=1)
