# 專題繳交清單 📋

## 繳交需求與現況檢查

### 1️⃣ **PDF 報告**（各題執行過程 + ChatGPT 對話紀錄）

#### 現況：
- ✅ **ChatGPT 對話紀錄**: `chat.json` 已存在（77,028 行完整紀錄）
- ❌ **PDF 報告**: 尚未建立

#### 建議執行方案：
```
1. 在根目錄新建 docs/ 資料夾
   └── docs/
       ├── REPORT.md (編寫執行過程文檔)
       ├── CHATGPT_CONVERSATIONS.md (整理 chat.json)
       └── REPORT.pdf (轉換成 PDF)
```

#### 推薦做法：
1. **用 Markdown 撰寫報告** (含執行過程、技術細節、成果)
2. **從 chat.json 提取關鍵對話** 並整理成可讀的 Markdown
3. **用 Pandoc 或 GitHub Actions 自動轉 PDF**

---

### 2️⃣ **GitHub Repo**（必須包含程式碼、workflow、PPT 檔案）

#### 現況：
- ✅ **程式碼**: app.py、detector/ 模組、requirements.txt 等已完整
- ✅ **.github/ 資料夾**: 已存在
- ❌ **Workflow 檔案**: `.github/workflows/` 尚未建立
- ❌ **PPT 檔案**: 尚未建立

#### 建議執行方案：
```
.github/
├── workflows/
│   ├── ci.yml (自動測試)
│   └── deploy.yml (自動部署 Streamlit/Docker)
│
docs/
├── REPORT.md
├── REPORT.pdf
├── presentation.pptx
├── architecture_diagram.png
└── CHATGPT_CONVERSATIONS.md

專案根目錄已有：
├── app.py
├── requirements.txt
├── README.md
├── detector/
├── data/
├── tests/
└── models/
```

#### 關鍵 Workflow 檔案：

**1. CI/CD 管道** (`ci.yml`) - 自動測試與品質檢查
**2. 部署管道** (`deploy.yml`) - 自動部署到 Streamlit Cloud

---

### 3️⃣ **Streamlit Demo**（有一個可運作的 demo）

#### 現況：
- ✅ **應用正在運行**: http://localhost:8503
- ✅ **功能完整**: 三個模型選項、文本輸入、實時偵測
- ✅ **UI 美化**: 已應用漸層、metric、卡片等設計
- ✅ **範例資料**: data/sample_texts.txt 已有示範文本

#### 驗證清單：
- ✅ 文本輸入功能
- ✅ 三個模型選項可切換 (simple/transformer/feature)
- ✅ 顯示 AI/Human 分數
- ✅ 顯示判定結論
- ✅ 呈現詳細結果 (JSON)
- ✅ 右側提示區
- ✅ 側邊欄延伸功能建議

#### 部署建議（選用）：
```
選項 A: Streamlit Cloud (推薦，快速、免費)
        - 連結 GitHub repo → 自動部署
        - URL: https://[username]-ai-detector.streamlit.app

選項 B: Docker + Heroku/Railway
        - 建立 Dockerfile
        - 用 GitHub Actions 自動構建與部署

選項 C: 本地示範
        - 提交截圖或 demo video
```

---

## 完整繳交清單

| 項目 | 檔案/路徑 | 狀態 | 優先級 |
|------|---------|------|--------|
| **PDF 報告** | docs/REPORT.pdf | ❌ 需要 | 🔴 高 |
| **ChatGPT 紀錄** | docs/CHATGPT_CONVERSATIONS.md | ⚠️ 已有 .json，需轉換 | 🔴 高 |
| **程式碼** | app.py, detector/, tests/ | ✅ 完成 | ✅ 已有 |
| **CI Workflow** | .github/workflows/ci.yml | ❌ 需要 | 🟠 中 |
| **部署 Workflow** | .github/workflows/deploy.yml | ❌ 需要 | 🟡 低 |
| **PPT 簡報** | docs/presentation.pptx | ❌ 需要 | 🔴 高 |
| **README** | README.md | ✅ 已有 | ✅ 已有 |
| **Demo 應用** | app.py (Streamlit) | ✅ 運行中 | ✅ 已有 |
| **架構圖** | docs/architecture_diagram.png | ❌ 建議加入 | 🟡 低 |

---

## 立即行動計畫

### 第 1 步：建立 docs/ 資料夾與報告
```bash
mkdir docs
# 編寫 REPORT.md (執行過程、技術細節)
# 轉換 chat.json 成 Markdown
```

### 第 2 步：建立 GitHub Workflows
```bash
mkdir -p .github/workflows
# 新增 ci.yml (自動測試)
# 新增 deploy.yml (可選)
```

### 第 3 步：準備 PPT 簡報
```
docs/presentation.pptx
- 專案背景與目標
- 技術架構
- 三個模型介紹
- 結果展示與分析
- 未來改進方向
```

### 第 4 步：確保 Demo 可運行
```bash
# 測試 Streamlit app 功能
streamlit run app.py --server.port 8503

# 或部署到 Streamlit Cloud (推薦)
```

---

## 文件範本參考

### REPORT.md 大綱
```markdown
# AI / Human 文本偵測器 - 專題報告

## 一、背景與動機
## 二、技術架構
## 三、實現細節
  - 模型選擇與訓練
  - UI 設計與實現
- 四、執行結果與分析
## 五、遇到的問題與解決方案
## 六、未來改進方向
## 七、結論
## 附錄：ChatGPT 對話紀錄摘要
```

---

## 附錄：GitHub Pages 說明

如需提供線上可讀的 README 和報告，可啟用 GitHub Pages：
```yaml
# Settings > Pages > Source: main branch /docs folder
# 自動生成: https://[username].github.io/AI_Detector
```

---

**最後提醒：** 所有檔案完成後，記得 `git push` 到 GitHub repo 確保線上可查閱！
