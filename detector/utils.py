"""工具函式：統一介面 detect_text(text) 等

提供三種模型選項：
- "simple" -> sklearn TF-IDF + LogisticRegression
- "transformer" -> HuggingFace pipeline
- "feature" -> rule-based feature scorer
"""
from typing import Dict
from .feature_engineer import rule_based_score
from . import model_sklearn, model_transformer


def available_models():
    return ["simple", "transformer", "feature"]


def train_model_if_needed(model_choice: str):
    if model_choice == "simple":
        model_sklearn.ensure_model()
    elif model_choice == "transformer":
        # 觸發 pipeline 預先載入（會下載模型）
        model_transformer.get_pipeline()


def detect_text(text: str, model_choice: str = "simple") -> Dict[str, float]:
    """Main detect function.

    回傳字典：{"ai_score": float, "human_score": float, "meta": {...}}
    """
    text = text or ""
    if model_choice == "simple":
        res = model_sklearn.predict_proba([text])[0]
        ai = float(res.get("ai", 0.0))
        human = float(res.get("human", 0.0))
        return {"ai_score": ai, "human_score": human, "meta": {"model": "sklearn-tfidf"}}

    elif model_choice == "transformer":
        res = model_transformer.predict_proba([text])[0]
        ai = float(res.get("ai", 0.0))
        human = float(res.get("human", 0.0))
        # 合併 transformer 回傳的 meta（如果有）
        meta = {"model": "transformer-pipeline"}
        if isinstance(res, dict) and res.get("meta"):
            # merge without overwriting model key
            for k, v in res.get("meta", {}).items():
                meta[k] = v
        return {"ai_score": ai, "human_score": human, "meta": meta}

    elif model_choice == "feature":
        s = rule_based_score(text)
        return {"ai_score": float(s), "human_score": float(1.0 - s), "meta": {"model": "rule-feature"}}

    else:
        # fallback
        s = rule_based_score(text)
        return {"ai_score": float(s), "human_score": float(1.0 - s), "meta": {"model": "unknown-fallback"}}
