"""Transformer-based detector using HuggingFace pipeline（示範）

注意：此示範使用公開的情感分析模型並將其結果對應為 AI/Human 機率，僅作架構示範。
實務上應使用專門微調的模型或自建資料。
"""
from transformers import pipeline
from typing import List, Dict
import os

_pipeline = None


def get_pipeline():
    global _pipeline
    if _pipeline is None:
        # 使用一個輕量並常見的文本分類模型（會在第一次載入時從網路下載）
        try:
            _pipeline = pipeline("text-classification", model="distilbert-base-uncased-finetuned-sst-2-english", return_all_scores=True)
        except Exception:
            _pipeline = None
    return _pipeline


def predict_proba(texts: List[str]) -> List[Dict[str, float]]:
    pipe = get_pipeline()
    results = []
    if pipe is None:
        # 無法建立 pipeline（例如離線），使用簡單啟發式 fallback
        for t in texts:
            score = min(0.95, 0.2 + len(t) / 2000.0)
            results.append({"ai": float(score), "human": float(1.0 - score)})
        return results

    for t in texts:
        out = pipe(t)[0]  # list of {'label': 'NEGATIVE', 'score': 0.99}, depends on model

        # 解析情感分數（支援 'POSITIVE'/'NEGATIVE' 或 LABEL_0/LABEL_1）
        pos = next((x for x in out if x["label"].lower().startswith("pos")), None)
        neg = next((x for x in out if x["label"].lower().startswith("neg")), None)

        # 若找不到文字標籤（例如 LABEL_0/LABEL_1），嘗試以索引推估
        if pos is None or neg is None:
            if len(out) >= 2:
                # 嘗試把 scores 以 index 對應
                a = out[0]
                b = out[1]
                # 以較高的 label 視為 pos（只是 fallback，實務請微調/使用適當模型）
                if a["score"] >= b["score"]:
                    pos_score = float(a.get("score", 0.0))
                    neg_score = float(b.get("score", 0.0))
                else:
                    pos_score = float(b.get("score", 0.0))
                    neg_score = float(a.get("score", 0.0))
            else:
                pos_score = 0.0
                neg_score = 0.0
        else:
            pos_score = float(pos.get("score", 0.0))
            neg_score = float(neg.get("score", 0.0))

        # 重要修正：情感分數不應直接映射為 AI 機率。
        # 這裡採用小幅偏移 (bias) 的方式：以 0.5 為中立，根據 (pos-neg) 做小幅調整。
        # 這能避免情感模型強烈偏向某一類時直接產生極端 AI 結果。
        delta = pos_score - neg_score
        ai = 0.5 + delta * 0.15
        # 閉合在合理範圍
        ai = max(0.01, min(0.99, ai))

        results.append({"ai": ai, "human": float(1.0 - ai), "meta": {"pos_score": pos_score, "neg_score": neg_score}})

    return results
