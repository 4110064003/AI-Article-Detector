"""Detector package init"""
from .utils import detect_text, available_models, train_model_if_needed

__all__ = ["detect_text", "available_models", "train_model_if_needed"]
