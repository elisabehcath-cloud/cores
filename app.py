import streamlit as st
import pandas as pd
from datetime import datetime

# 頁面標題與基本設定
st.set_page_config(page_title="成績紀錄助手", page_icon="📝", layout="centered")
st.title("📝 學業成績紀錄助手")

# 初始化 Session State 用於儲存歷史紀錄
if "score_logs" not in st.session_state:
    st.session_state.score_logs = pd.DataFrame(
        columns=["紀錄時間日期", "國文", "英文", "數學", "社會", "自然", "總分", "平均分數"]
    )

st.subheader("📥 新增成績紀錄")

# 使用 Form 表單，優化輸入體驗
with st.form("score_form", clear_on_submit=True):
    # 自動取得當前系統日期與時間 (格式：YYYY-MM-DD HH:MM)
    current_time_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    # 顯示自動帶入的時間日期
    st.text_input("紀錄時間日期 (自動帶入)", value=current_time_str, disabled=True)
    
    st.markdown("#### 請輸入各科分數：")
    
    # 分欄輸入 5 科分數
    col1, col2, col3 = st.columns(3)
    with col1:
        chinese = st.number_input("國文", min_value=0.0, max_value=100.0, value=0.0, step=1.0)
        english = st.number_input("英文", min_value=0.0, max_value=100.0, value=0.0, step=1.0)
    with col2:
        math = st.number_input("數學", min_value=0.0, max_value=100.0, value=0.0, step=1.0)
        social = st.number_input("社會", min_value=0.0, max_value=100.0, value=0.0, step=1.0)
    with col3:
        science = st.number_input("自然", min_value=0.0, max_value=100.0, value=0.0, step=1.0)
    
    # 自動計算總分與平均
    scores = [chinese, english, math, social, science]
    total_score = round(sum(scores), 2)
    avg_score = round(total_score / len(scores), 2)
    
    # 即時顯示計算結果
    st.markdown("---")
    res_col1, res_col2 = st.columns(2)
    res_col1.markdown(f"### 📊 **總分： `{total_score}` 分**")
    res_col2.markdown(f"### 📈 **平均： `{avg_score}` 分**")
    
    # 提交按鈕
    submitted = st.form_submit_button("儲存紀錄", use_container_width=True)
    
    if submitted:
        # 建立新資料列
        new_record = pd.DataFrame([{
            "紀錄時間日期": current_time_str,
            "國文": chinese,
            "英文": english,
            "數學": math,
            "社會": social,
            "自然": science,
            "總分": total_score,
            "平均分數": avg_score
        }])
        
        # 將紀錄附加到 Session State
        st.session_state.score_logs = pd.concat([st.session_state.score_logs, new_record], ignore_index=True)
        st.success("✅ 成績紀錄已成功儲存！")
        st.rerun()

---

# 歷史紀錄區塊
st.subheader("📋 歷史成績紀錄")

if not st.session_state.score_logs.empty:
    # 顯示所有成績紀錄表格
    st.dataframe(st.session_state.score_logs, use_container_width=True)
    
    # 統計摘要卡片
    stat_col1, stat_col2 = st.columns(2)
    total_records = len(st.session_state.score_logs)
    overall_avg = round(st.session_state.score_logs["平均分數"].mean(), 2)
    
    stat_col1.metric("總紀錄次數", f"{total_records} 次")
    stat_col2.metric("歷次平均分數", f"{overall_avg} 分")
    
    # 清除資料按鈕
    if st.button("🗑️ 清空所有紀錄"):
        st.session_state.score_logs = pd.DataFrame(
            columns=["紀錄時間日期", "國文", "英文", "數學", "社會", "自然", "總分", "平均分數"]
        )
        st.rerun()
else:
    st.info("目前尚無任何成績紀錄，請在上方輸入分數並點擊「儲存紀錄」。")
