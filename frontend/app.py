import streamlit as st

st.set_page_config(page_title="贷前舆情分析", layout="wide")
st.title("📊 Preloan Sentiment AI")
st.write("贷前舆情智能分析平台")

# 简单输入框
text = st.text_area("请输入舆情文本")
if st.button("分析"):
    st.info("分析结果将在此显示（待后端集成）")
