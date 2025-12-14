"""Sklearn-based detector: TF-IDF + LogisticRegression (簡易範例)

如果 models/sklearn_model.joblib 与 vectorizer.joblib 不存在，會用小型示例資料自動訓練一個模型並儲存。
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib
import os
from typing import Tuple, List

MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "sklearn_model.joblib")
VEC_PATH = os.path.join(MODEL_DIR, "vectorizer.joblib")


def _get_sample_dataset() -> Tuple[List[str], List[str]]:
    # 示範用的極小資料集（請在實務上使用更完整資料訓練）
    texts = [
        "This research paper presents a novel transformer-based approach to...",
        "In this study, we propose a model that leverages pretraining...",
        "I went to the store yesterday and bought some fruit.",
        "My friend told me about their trip to Kyoto and how beautiful it was.",
    ]
    labels = ["ai", "ai", "human", "human"]
    return texts, labels


def ensure_model():
    os.makedirs(MODEL_DIR, exist_ok=True)
    if os.path.exists(MODEL_PATH) and os.path.exists(VEC_PATH):
        return

    # train small sample model
    texts, labels = _get_sample_dataset()
    vec = TfidfVectorizer(ngram_range=(1, 2), max_features=2000)
    X = vec.fit_transform(texts)
    clf = LogisticRegression(max_iter=1000)
    clf.fit(X, labels)

    joblib.dump(clf, MODEL_PATH)
    joblib.dump(vec, VEC_PATH)


def load_model():
    ensure_model()
    clf = joblib.load(MODEL_PATH)
    vec = joblib.load(VEC_PATH)
    return clf, vec


def predict_proba(texts: List[str]) -> List[dict]:
    """回傳每個文本的機率字典（ai,human）"""
    clf, vec = load_model()
    X = vec.transform(texts)
    probs = clf.predict_proba(X)
    classes = list(clf.classes_)
    results = []
    for p in probs:
        # map class order to dict
        d = {classes[i]: float(p[i]) for i in range(len(classes))}
        # ensure ai/human keys exist
        ai = d.get("ai", d.get("AI", 0.0))
        human = d.get("human", d.get("Human", 0.0))
        results.append({"ai": ai, "human": human})
    return results
