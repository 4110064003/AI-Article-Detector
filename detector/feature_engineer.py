"""簡單的特徵工程工具 (rule-based)"""
from typing import Dict
import re


def extract_basic_features(text: str) -> Dict[str, float]:
    """回傳一些基本文字特徵，可作為 rule-based 判斷或輸入到 ML 模型。

    Features:
    - length: 字元數
    - words: 字數
    - avg_word_len
    - punctuation_ratio
    - digits_ratio
    """
    if not text:
        return {
            "length": 0.0,
            "words": 0.0,
            "avg_word_len": 0.0,
            "punctuation_ratio": 0.0,
            "digits_ratio": 0.0,
        }

    length = len(text)
    words_list = re.findall(r"\w+", text)
    words = len(words_list)
    avg_word_len = (sum(len(w) for w in words_list) / words) if words else 0.0
    punctuation = len(re.findall(r"[^\\w\s]", text))
    digits = len(re.findall(r"\d", text))

    return {
        "length": float(length),
        "words": float(words),
        "avg_word_len": float(avg_word_len),
        "punctuation_ratio": float(punctuation) / max(1.0, length),
        "digits_ratio": float(digits) / max(1.0, length),
    }


def rule_based_score(text: str) -> float:
    """簡單規則：偵測可能是 AI 的指標（示範用）

    此函式回傳一個 0..1 的分數，數值越高表示越像 AI 撰寫。
    規則示例（可自由擴充）：
    - 過長的句子/平均單字長度高 -> 更像 AI
    - 標點使用偏少或過度規律 -> 更像 AI
    """
    f = extract_basic_features(text)
    score = 0.0
    # avg_word_len 越大，可能越像精準模型生成
    score += min(1.0, f["avg_word_len"] / 6.0) * 0.4
    # very long texts slightly bias towards AI (示範)
    score += min(1.0, f["length"] / 2000.0) * 0.2
    # punctuation ratio: too small or too large could indicate generated text
    punct = f["punctuation_ratio"]
    if punct < 0.01:
        score += 0.2
    elif punct > 0.2:
        score += 0.1

    # clamp
    return max(0.0, min(1.0, score))
