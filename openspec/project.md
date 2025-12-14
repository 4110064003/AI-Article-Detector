# Project Context

## Purpose
本專案 `AI_Detector` 為一個結合邊緣裝置與雲端推論的 AIOT 偵測系統，目標是：
- 提供一個可部署於邊緣或伺服器的即時偵測服務（影像/聲音/感測器資料為主），
- 以可測試、可驗證的規格驅動開發（OpenSpec）來管理需求與變更，
- 支援快速在開發環境模擬與在生產環境部署（Docker、容器化與 CI/CD）。

## Tech Stack
- 程式語言：Python 3.10+（推論與模型訓練）、可能的前端使用 React（若有 UI）
- 機器學習：PyTorch 或 TensorFlow（視模型而定）
- API：FastAPI 或 Flask（推薦 FastAPI 作為推論服務）
- 容器化：Docker
- CI/CD：GitHub Actions（或 GitLab CI）
- 套件管理：`requirements.txt` 或 `pyproject.toml` / Poetry
- 測試：pytest
- 其他：Redis（隊列/快取）、Postgres（若需儲存事件）、Prometheus + Grafana（觀察）

> 註：若專案中已有不同技術選擇（例如 Node.js 前端或不同 ML 框架），請告知，我會把文件調整為實際堆疊。

## Project Conventions

### Code Style
- Python：遵守 PEP8，使用 `black` 格式化與 `ruff`/`flake8` 做靜態檢查
- 型別：鼓勵在新程式碼中使用 type hints（mypy 可選）
- 檔案命名：snake_case（Python）、kebab-case（OpenSpec change-id、檔案夾）

### Architecture Patterns
- 單一服務負責推論（inference service），以清晰 API（REST/gRPC）暴露推論功能
- 將模型與推論邏輯與 I/O 分層，模型管理（載入、版本）集中處理
- 配置採用 environment variables + `config/` 範本，避免硬編碼敏感資訊

### Testing Strategy
- 單元測試：使用 `pytest`，mock 外部依賴（例如模型載入、外部 API）
- 集成測試：容器化整合測試（Docker Compose 或 GitHub Actions matrix）以驗證端到端流程
- 規格測試：使用 OpenSpec 的 spec deltas 驗證需求與情境

### Git Workflow
- Branching：
	- `main`：穩定、已部署的版本
	- `develop`：整合分支（選用）
	- feature 分支：`feature/<short-desc>` 或 `feat/<change-id>`
	- hotfix：`hotfix/<issue>`
- Commit：使用原子 commit，訊息使用 Conventional Commits（例如 `feat: add inference endpoint`）
- Pull Request：PR 必須連結 OpenSpec 提案（若為新功能或破壞性變更），並包含 `tasks.md` 完成檢查

## Domain Context
- 輸入資料型態：影像（JPEG/PNG）、音訊（WAV/PCM）或結構化感測器數值
- 延遲需求：邊緣推論應在可接受的延遲內完成（例如 < 500ms，視模型而定）
- 正確性：需定義偵測準則（precision/recall、閾值、後處理），並在 spec 中明確需求

## Important Constraints
- 模型檔案通常較大，避免將模型放入 git；使用模型倉儲或 CI artifact 管理
- 資料隱私：若處理個資或影像，請遵守相關隱私法規與去識別化流程
- 硬體限制：邊緣裝置可能無 GPU，需考量模型輕量化或使用 ONNX/TensorRT

## External Dependencies
- 可能的外部服務：
	- 模型儲存（S3/MinIO）
	- 設備通訊（MQTT broker）
	- 事件儲存（Postgres / Timescale / influxdb）
	- 監控（Prometheus）與視覺化（Grafana）

## How to Update This File
- 此文件為團隊對 AI_Detector 的「專案背景與慣例」來源；對於重大變更（技術堆疊、測試策略、架構）請建立 OpenSpec 提案並經團隊審核後更新。

---

如果你願意，我可以把上述內容微調為精準匹配你目前 repo 的實際檔案與技術選擇（例如把 FastAPI 換成 Flask、或把 PyTorch 換成 TensorFlow）。請告訴我實際偏好或我可以自動掃描 repo 來自動調整。 
