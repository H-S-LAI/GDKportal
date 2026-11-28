import streamlit as st

# 一站式入口：上方分頁列切換各工具（不用左側選單）
pg = st.navigation(
    [
        st.Page("home.py", title="首頁", default=True),
        st.Page("pages/1_日報表.py", title="日報表", url_path="日報表"),
        st.Page("pages/2_日銷量表.py", title="日銷量表", url_path="日銷量表"),
        st.Page("pages/3_檳榔仔損壞表.py", title="檳榔仔損壞表", url_path="檳榔仔損壞表"),
        st.Page("pages/4_配貨系統.py", title="配貨系統", url_path="配貨系統"),
    ],
    position="top",
)
pg.run()
