# AI / Human Detector (示範)

這是一個教學用的範例專案，示範如何建立一個能判斷輸入文本由 AI 或 Human 撰寫的偵測器。

## 🌐 線上 Demo

**立即體驗：** https://7114064042-ai-article-detection.streamlit.app/

## 主要功能：

- 提供三種模型選項：
  - `simple`：sklearn (TF-IDF + LogisticRegression)
  - `transformer`：HuggingFace pipeline
  - `feature`：rule-based 簡單特徵判斷
- 使用 `Streamlit` 做為前端 UI

檔案結構（重點）:

```
AI_Detector/
 ├─ app.py                 # Streamlit 主程式
 ├─ detector/
 │   ├─ __init__.py
 │   ├─ feature_engineer.py
 │   ├─ model_sklearn.py
 │   ├─ model_transformer.py
 │   └─ utils.py
 ├─ data/
 │   └─ sample_texts.txt
 ├─ models/
 │   └─ saved_model.pkl
 ├─ requirements.txt
 └─ README.md
```

安裝方式
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

啟動 Streamlit
```
streamlit run app.py
```

如何切換模型
- 在左側選單的 `選擇模型` 下拉選單中挑選 `simple` / `transformer` / `feature`。
- 若使用 `transformer`，首次執行會從 HuggingFace 下載模型檔（需網路）。

訓練與模型儲存
- `detector/model_sklearn.py` 提供 `ensure_model()`，若 `models/sklearn_model.joblib` 與 vectorizer 不存在，會用示範小資料自動訓練並儲存。
- 在實務上應使用真實資料訓練並把模型檔放到 `models/`。

擴充建議
- 使用更多標註資料微調 transformer，或訓練專門判別 AI vs Human 的模型。
- 記錄模型版本與資料來源以利可追溯性。
