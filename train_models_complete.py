"""
MediSense Pro - model training
Student: R. Divya (21MIS0261) | VIT SWE1904 | Guide: Prof. Benjula Anbu Malar M B

Each saved model is a scikit-learn Pipeline, so preprocessing travels with the
model and the app can pass raw form values straight to predict().
Label 1 always means "disease present".

The best of five algorithms is picked by cross-validated balanced accuracy on
training data, because for screening a missed patient matters.
Run: python train_models_complete.py
"""
import os, pickle
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, recall_score, roc_auc_score
from sklearn.model_selection import (StratifiedGroupKFold, StratifiedKFold,
                                     cross_val_predict, cross_val_score, train_test_split)
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

BASE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    return pd.read_csv(os.path.join(BASE, "datasets", name), encoding="utf-8-sig")


def candidates():
    return {
        "Logistic Regression": LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42),
        "Decision Tree": DecisionTreeClassifier(max_depth=4, class_weight="balanced", random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=200, min_samples_leaf=5,
                                                class_weight="balanced", random_state=42),
        "SVM": SVC(probability=True, class_weight="balanced", random_state=42),
        "KNN": KNeighborsClassifier(n_neighbors=5),
    }


def pipeline(model, zero_missing=()):
    steps = []
    if zero_missing:
        # A 0 in these columns means "not measured". Fill with the training median.
        steps.append(("impute", ColumnTransformer(
            [("zeros", SimpleImputer(missing_values=0, strategy="median"), list(zero_missing))],
            remainder="passthrough")))
    return Pipeline(steps + [("scale", StandardScaler()), ("model", model)])


def pick(X, y, cv, groups=None, zero_missing=()):
    scores = {n: cross_val_score(pipeline(m, zero_missing), X, y, cv=cv, groups=groups,
                                 scoring="balanced_accuracy").mean()
              for n, m in candidates().items()}
    best = max(scores, key=scores.get)
    return best, scores[best]


def report(title, best, y, pred, prob):
    print(f"\n{title}: {best}")
    print(f"  accuracy {accuracy_score(y, pred):.1%} (always guessing the majority: "
          f"{max(np.mean(y), 1 - np.mean(y)):.1%})")
    print(f"  balanced accuracy {balanced_accuracy_score(y, pred):.1%}")
    print(f"  recall, disease {recall_score(y, pred):.1%} | recall, healthy "
          f"{recall_score(y, pred, pos_label=0):.1%} | ROC-AUC {roc_auc_score(y, prob):.3f}")


def save(model, filename):
    with open(os.path.join(BASE, "models", filename), "wb") as f:
        pickle.dump(model, f)


def holdout(title, X, y, filename, zero_missing=()):
    """80:20 stratified split; the test part is used once, for the final score."""
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    cv = StratifiedKFold(5, shuffle=True, random_state=42)
    best, _ = pick(Xtr, ytr, cv, zero_missing=zero_missing)
    model = pipeline(candidates()[best], zero_missing).fit(Xtr, ytr)
    report(f"{title} (held-out test, {len(yte)} rows)", best, yte,
           model.predict(Xte), model.predict_proba(Xte)[:, 1])
    save(model, filename)


# Diabetes: zeros in Glucose, BloodPressure, SkinThickness, Insulin, BMI are missing values
d = load("diabetes.csv")
holdout("Diabetes", d.drop(columns="Outcome").to_numpy(float), d["Outcome"].to_numpy(),
        "diabetes_model.sav", zero_missing=(1, 2, 3, 4, 5))

# Heart: in this copy of the Cleveland data, target=1 means NO disease, so flip it
h = load("heart.csv").drop_duplicates()
holdout("Heart disease", h.drop(columns="target").to_numpy(float),
        (h["target"] == 0).astype(int).to_numpy(), "heart_disease_model1.sav")

# Parkinson's: several recordings per person, so a person is never in both train and test
p = load("parkinsons.csv")
person = p["name"].str.rsplit("_", n=1).str[0]
X = p.drop(columns=["name", "status"]).to_numpy(float)
y = p["status"].to_numpy()
cv = StratifiedGroupKFold(5, shuffle=True, random_state=42)
best, _ = pick(X, y, cv, groups=person)
model = pipeline(candidates()[best])
prob = cross_val_predict(model, X, y, cv=cv, groups=person, method="predict_proba")[:, 1]
pred = cross_val_predict(model, X, y, cv=cv, groups=person)
report(f"Parkinson's (5-fold, split by person, {person.nunique()} people)", best, y, pred, prob)
save(model.fit(X, y), "parkinsons_model.sav")
