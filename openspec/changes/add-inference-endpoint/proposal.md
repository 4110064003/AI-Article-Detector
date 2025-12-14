## Why
提供一個標準化的推論 API（REST），讓邊緣裝置或其他系統能以 HTTP 向服務送入影像/感測資料並取得偵測結果。

目前專案有模型與本地推論邏輯，但缺乏一致的服務介面與規格供整合測試、CI 與外部系統使用。

## What Changes
- 新增一個 `inference` 推論服務端點（API），支援同步推論請求
- 新增 API 規格 delta（`specs/ai_inference/spec.md`）描述功能需求與情境
- 新增 `tasks.md` 供實作與測試步驟追蹤

**BREAKING:** 無（非破壞性新增）

## Impact
- 受影響能力：`ai_inference`（新增能力）
- 受影響程式：推論服務啟動/路由檔、輸入驗證、中介層（model loader）
- 測試：需新增單元與整合測試，並在 CI 中加入端到端測試
