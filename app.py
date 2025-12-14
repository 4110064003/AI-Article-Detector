import streamlit as st
from detector.utils import detect_text, available_models, train_model_if_needed


st.set_page_config(page_title="AI / Human Detector", layout="wide")

# ============ 頁面美化主題與樣式 ============
st.markdown("""
    <style>
    /* 主題色彩定義 */
    :root {
        --ai-color: #FF6B6B;
        --human-color: #4ECDC4;
        --primary: #2C3E50;
    }
    
    /* 標題與副標題 */
    .main-title {
        text-align: center;
        font-size: 2.8em;
        font-weight: 800;
        color: #2C3E50;
        margin-bottom: 5px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .subtitle {
        text-align: center;
        font-size: 1.15em;
        color: #7F8C8D;
        margin-bottom: 25px;
        font-weight: 500;
    }
    
    /* 結果卡片 */
    .result-card {
        border-radius: 12px;
        padding: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        text-align: center;
        margin: 15px 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.15);
    }
    .result-card h2 {
        margin: 0;
        font-size: 1.4em;
    }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<div class="main-title">🔍 AI / Human 文本偵測器</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">🎯 智能分析文本，判斷由 AI 或 Human 撰寫的可能性</div>', unsafe_allow_html=True)
st.divider()

# 範例說明：橫向三欄展示各模型特點
with st.container():
    st.subheader("📋 模型選項說明")
    info1, info2, info3 = st.columns(3)
    with info1:
        st.markdown("""
        ### 📊 Simple (推薦新手)
        - **算法：** sklearn + TF-IDF
        - **特點：** 輕量、快速
        - **優點：** 無需下載大型模型
        """)
    with info2:
        st.markdown("""
        ### 🤖 Transformer (精準度高)
        - **算法：** HuggingFace Pipeline
        - **特點：** 深度學習模型
        - **備註：** 首次需網路下載模型
        """)
    with info3:
        st.markdown("""
        ### ⚙️ Feature (完全離線)
        - **算法：** 規則式特徵判斷
        - **特點：** 無需訓練、離線可用
        - **優點：** 超快速、無依賴
        """)
    
    st.markdown(
        """
        <style>
        details>summary { font-size: 15px; padding: 10px 12px; border-radius: 6px; }
        .stExpander { margin-bottom: 6px; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.divider()
with st.sidebar:
    st.markdown("## ⚙️ 設定與工具")
    st.divider()
    
    st.markdown("**選擇偵測模型**")
    model_choice = st.selectbox("模型選項", options=available_models(), index=0, label_visibility="collapsed")
    
    st.markdown("---")
    
    if st.button("🚀 預先訓練/載入模型", use_container_width=True):
        with st.spinner("⏳ 準備模型中..."):
            train_model_if_needed(model_choice)
        st.success("✅ 模型已準備完成！", icon="✓")
    
    st.divider()
    st.markdown("## 💡 延伸功能建議")
    st.markdown("""
    **下一版本改進方向：**
    
    📁 **批量偵測**
    - 上傳 CSV/TXT 檔案批量分析
    - 匯出結果 Excel 報告
    
    📈 **統計儀表板**
    - 分析歷史記錄統計
    - 視覺化分布圖表 (ROC曲線等)
    
    🎓 **模型微調**
    - 上傳自訂訓練資料
    - 模型再次訓練介面
    
    🌐 **多語言支持**
    - 中文、日文、韓文等
    - 自動語言偵測
    
    ⏱️ **性能最佳化**
    - 快取常用分析結果
    - 非同步批量處理
    
    🔐 **API 部署**
    - FastAPI REST API
    - Docker 容器化
    """)
    
    st.divider()
    st.caption("🎯 版本: 1.0 | Made with ❤️")

text = st.text_area("📝 在此輸入要判斷的文本：", height=240, placeholder="貼上或輸入一段英文或中文文字...")

# 主內容區：結果與提示欄位
col1, col2 = st.columns([3, 1])

with col1:
    if st.button("🔍 開始偵測", use_container_width=True, type="primary"):
        if not text.strip():
            st.warning("⚠️ 請先輸入文本再按偵測")
        else:
            with st.spinner("🔄 偵測中，請稍候..."):
                result = detect_text(text, model_choice=model_choice)

            ai_pct = round(result.get("ai_score", 0) * 100, 2)
            human_pct = round(result.get("human_score", 0) * 100, 2)

            # 使用 Metric 顯示結果（美觀度高）
            res_col1, res_col2 = st.columns(2)
            with res_col1:
                st.metric(
                    "🤖 AI 機率",
                    f"{ai_pct}%",
                )
            with res_col2:
                st.metric(
                    "👤 Human 機率",
                    f"{human_pct}%",
                )
            
            # 判定結論卡片
            st.markdown("")
            if ai_pct > human_pct + 15:
                st.markdown(
                    '<div class="result-card"><h2>📝 判定結果：AI 撰寫的可能性較高</h2></div>', 
                    unsafe_allow_html=True
                )
            elif human_pct > ai_pct + 15:
                st.markdown(
                    '<div class="result-card"><h2>✍️ 判定結果：Human 撰寫的可能性較高</h2></div>', 
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    '<div class="result-card"><h2>⚖️ 判定結果：難以判斷，可能為混合撰寫</h2></div>', 
                    unsafe_allow_html=True
                )

            st.divider()
            st.subheader("📊 機率分布視覺化")
            # 使用進度條呈現 AI / Human 機率
            pcol1, pcol2 = st.columns(2)
            with pcol1:
                st.markdown("**🤖 AI 得分**")
                st.progress(result.get("ai_score", 0))
                st.caption(f"{ai_pct}%")
            with pcol2:
                st.markdown("**👤 Human 得分**")
                st.progress(result.get("human_score", 0))
                st.caption(f"{human_pct}%")

            st.divider()
            st.subheader("🔬 詳細結果（原始數據）")
            st.json(result)

with col2:
    st.markdown("#### 💡 提示與說明")
    st.divider()
    st.markdown("""
    **⚡ 快速提示：**
    
    1️⃣ 首次使用 **Transformer** 需要下載模型（~110MB），建議先試試 **Simple** 模型
    
    2️⃣ 三個模型都會給出結果，可多次嘗試比較差異
    
    3️⃣ **Simple** 模型基於字詞特徵，**Transformer** 基於深度學習
    
    4️⃣ 結果只作參考，複雜文本可能需人工判斷
    """)
    
    st.divider()
    st.info("💬 選擇左側模型，點擊下方「開始偵測」按鈕即可分析文本")

# 資料範例區：放在最底部，使用可收合的 expander
st.divider()
with st.container():
    try:
        with open("data/sample_texts.txt", "r", encoding="utf-8") as f:
            sample = f.read()
    except Exception:
        sample = None

    if sample:
        with st.expander("📚 資料範例（點擊展開查看示範文本）", expanded=False):
            st.code(sample, language="text")
    else:
        st.info("(未找到 data/sample_texts.txt)")
