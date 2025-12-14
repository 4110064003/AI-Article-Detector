# 📦 專題繳交指南

**課程：** AIOT 碩士班課程  
**繳交期限：** 2025年12月14日  
**專題名稱：** AI / Human 文本偵測器

---

## ✅ 繳交項目檢查清單

### 1. PDF 報告 ✅
- [x] 專題報告（含執行過程）
- [x] ChatGPT 對話紀錄
- [ ] 轉換成 PDF 格式

**檔案位置：**
- 📄 `docs/PROJECT_REPORT.md` → 需轉成 `PROJECT_REPORT.pdf`
- 💬 ChatGPT 對話紀錄：請從對話介面匯出

---

### 2. GitHub Repository ✅
- [x] 完整程式碼
- [x] GitHub Actions Workflow
- [ ] PPT 簡報檔案（需製作）
- [x] README 說明文件

**檔案位置：**
- 💻 程式碼：整個專案已在 Git 版控
- 🔄 Workflow：`.github/workflows/streamlit-deploy.yml`
- 📊 PPT 大綱：`docs/presentation.pptx.md` → 需製作成 PowerPoint

---

### 3. Streamlit Demo ✅
- [x] 應用程式可正常運作
- [ ] 部署到公開網址（選用）

**目前狀態：**
- ✅ 本地運行：`http://localhost:8503`
- ⏳ 公開部署：可選擇部署到 Streamlit Cloud

---

## 📋 繳交步驟

### Step 1: 完成 PDF 報告

#### 1.1 轉換 Markdown 成 PDF
```bash
# 方法 1: 使用 Pandoc（推薦）
pandoc docs/PROJECT_REPORT.md -o docs/PROJECT_REPORT.pdf --pdf-engine=xelatex

# 方法 2: 使用線上工具
# 將 PROJECT_REPORT.md 內容複製到：
# https://www.markdowntopdf.com/
```

#### 1.2 匯出 ChatGPT 對話紀錄
1. 開啟 GitHub Copilot Chat 歷史紀錄
2. 截圖或複製關鍵對話
3. 整理成文件（可使用 `docs/CHATGPT_CONVERSATION.md`）
4. 轉換成 PDF

#### 1.3 合併成單一 PDF
```bash
# 使用 PDFtk 或 Adobe Acrobat 合併
pdftk PROJECT_REPORT.pdf CHATGPT_CONVERSATION.pdf cat output FINAL_REPORT.pdf
```

---

### Step 2: 準備 GitHub Repository

#### 2.1 檢查檔案完整性
```bash
# 確認以下檔案存在
git ls-files | grep -E "(app.py|detector/|.github/workflows|README.md)"
```

#### 2.2 製作 PPT 簡報
1. 開啟 PowerPoint 或 Google Slides
2. 參考 `docs/presentation.pptx.md` 大綱
3. 建立 20-22 頁簡報
4. 儲存為 `docs/presentation.pptx`
5. 加入 Git 追蹤

```bash
git add docs/presentation.pptx
git commit -m "docs: add final presentation"
```

#### 2.3 更新 README
確保 README.md 包含：
- 專案簡介
- 安裝步驟
- 執行方法
- Demo 連結

#### 2.4 推送到 GitHub
```bash
git add .
git commit -m "chore: prepare for submission"
git push origin main
```

---

### Step 3: Streamlit Demo 部署

#### 選項 A: 僅本地運行（已完成）✅
```bash
streamlit run app.py --server.port 8503
```
Demo URL: `http://localhost:8503`

#### 選項 B: 部署到 Streamlit Cloud（推薦）

1. **註冊 Streamlit Cloud**
   - 前往：https://streamlit.io/cloud
   - 使用 GitHub 帳號登入

2. **連接 GitHub Repo**
   - 點擊「New app」
   - 選擇你的 `AI_Detector` repository
   - 主檔案：`app.py`

3. **設定環境**
   - Requirements file: `requirements.txt`
   - Python version: 3.11（Cloud 預設）

4. **部署**
   - 點擊「Deploy」
   - 等待 5-10 分鐘
   - 取得公開 URL：`https://[你的app名稱].streamlit.app`

5. **測試**
   - 開啟公開 URL
   - 測試三個模型
   - 確認功能正常

---

## 📦 最終繳交檔案清單

### 必須繳交：

```
提交資料夾/
├── 1_PDF_報告/
│   └── FINAL_REPORT.pdf              # 報告 + ChatGPT 對話
│
├── 2_GitHub_連結.txt                  # 內含 GitHub Repo URL
│   內容：https://github.com/[你的帳號]/AI_Detector
│
└── 3_Streamlit_Demo.txt              # 內含 Demo URL
    內容：
    - 本地：http://localhost:8503
    - 雲端：https://[你的app].streamlit.app（若有部署）
```

---

## 🔍 提交前檢查

### GitHub Repository 檢查
- [ ] README.md 完整且清晰
- [ ] requirements.txt 版本正確
- [ ] .github/workflows/ 檔案存在
- [ ] docs/presentation.pptx 已上傳
- [ ] 所有程式碼已推送
- [ ] Repository 設為 Public（若有要求）

### PDF 報告檢查
- [ ] 包含專題概述
- [ ] 包含技術架構說明
- [ ] 包含實作過程
- [ ] 包含執行結果截圖
- [ ] 包含 ChatGPT 對話紀錄
- [ ] 格式整齊（標題、圖片、程式碼區塊）
- [ ] 頁碼完整

### Streamlit Demo 檢查
- [ ] 應用程式可正常啟動
- [ ] 三個模型都能運作
- [ ] UI 顯示正常
- [ ] 無明顯 Bug
- [ ] （選用）已部署到公開網址

### PPT 簡報檢查
- [ ] 至少 15 頁
- [ ] 包含封面、目錄、結語
- [ ] 包含技術架構圖
- [ ] 包含 Demo 截圖
- [ ] 包含 QR Code（GitHub + Demo）
- [ ] 字體大小適中（建議 ≥ 20pt）
- [ ] 配色統一

---

## 📤 繳交方式

### 方式 1: 實體繳交（若有要求）
1. 列印 PDF 報告
2. 準備 USB 隨身碟（含所有檔案）
3. 附上繳交清單

### 方式 2: 線上繳交（推薦）
1. 上傳 PDF 到指定平台（e.g., Moodle, Google Classroom）
2. 提交 GitHub Repo 連結
3. 提交 Streamlit Demo 連結

### 方式 3: Email 繳交
**收件人：** [教授 Email]  
**主旨：** [你的學號]_AIOT專題_AI文本偵測器

**Email 內容範例：**
```
親愛的 [教授姓名] 老師：

您好，以下是我的 AIOT 專題繳交內容：

1. PDF 報告：已附件（FINAL_REPORT.pdf）

2. GitHub Repository：
   https://github.com/[你的帳號]/AI_Detector

3. Streamlit Demo：
   - 本地運行：http://localhost:8503
   - 雲端部署：https://[你的app].streamlit.app

專題名稱：AI / Human 文本偵測器
學號：[你的學號]
姓名：[你的姓名]

敬祝
教安

[你的姓名]
2025年12月14日
```

---

## 🎯 額外加分項（選用）

1. **部署到公開網址** ⭐
   - Streamlit Cloud / Hugging Face Spaces
   - 提供可直接訪問的 URL

2. **完整的測試覆蓋** ⭐
   - 撰寫 pytest 測試案例
   - 達到 >80% 覆蓋率

3. **Docker 容器化** ⭐
   - 提供 Dockerfile
   - 可用 `docker run` 啟動

4. **API 文件** ⭐
   - Swagger / OpenAPI 規格
   - 提供 API 使用範例

5. **影片示範** ⭐
   - 錄製 3-5 分鐘操作影片
   - 上傳到 YouTube（不公開）

---

## 📞 需要協助？

### 常見問題

**Q1: Markdown 如何轉 PDF？**
- 使用 Pandoc：`pandoc input.md -o output.pdf`
- 線上工具：https://www.markdowntopdf.com/

**Q2: Streamlit Cloud 部署失敗？**
- 檢查 requirements.txt 是否正確
- 確認 Python 版本相容（建議 3.11）
- 查看部署日誌錯誤訊息

**Q3: GitHub Workflow 沒有執行？**
- 確認 `.github/workflows/` 路徑正確
- 檢查 YAML 語法是否有誤
- 到 Actions 頁面查看詳細日誌

**Q4: PPT 製作建議？**
- 使用 Slidesgo 或 Canva 模板
- 保持簡潔（每頁不超過 5 個要點）
- 加入截圖和圖表

---

## ✅ 最終確認

完成以下項目才算繳交完成：

- [ ] PDF 報告已製作並包含對話紀錄
- [ ] GitHub Repo 已包含程式碼、Workflow、PPT
- [ ] Streamlit Demo 可正常運作
- [ ] 所有檔案已上傳/提交
- [ ] 已收到教授確認回覆（若需要）

---

**祝繳交順利！🎉**

如有任何問題，請聯絡：
- 助教：[助教 Email]
- 教授：[教授 Email]
