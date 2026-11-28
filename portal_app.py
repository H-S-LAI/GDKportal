import streamlit as st

st.set_page_config(page_title="固定客管理平台", layout="centered")

st.markdown("""
<style>
.portal-title { font-size: 32px; font-weight: 500; margin-bottom: 4px; }
.portal-sub   { font-size: 13px; color: #888; margin-bottom: 2rem; }
.card-grid    { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; }
.old-links    { font-size: 13px; color: #888; }
.old-links a  { color: #888; }
.card {
    background: var(--background-color, #fff);
    border: 0.5px solid rgba(0,0,0,0.12);
    border-radius: 12px;
    padding: 1.25rem;
    text-decoration: none;
    display: block;
    transition: border-color 0.15s;
}
.card:hover { border-color: rgba(0,0,0,0.3); }
.icon-wrap {
    width: 40px; height: 40px; border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    margin-bottom: 14px;
}
.card-title { font-size: 15px; font-weight: 500; color: inherit; margin-bottom: 4px; }
.card-desc  { font-size: 12px; color: #888; line-height: 1.5; }
.card-arrow { font-size: 13px; color: #aaa; margin-top: 14px; display: block; }
hr.divider  { border: none; border-top: 0.5px solid rgba(0,0,0,0.1); margin: 2rem 0; }
.footer     { font-size: 12px; color: #aaa; }
</style>

<p class="portal-title">固定客管理平台</p>
<p class="portal-sub">內部工具入口 · Internal Tools Portal</p>

<div class="card-grid">

  <a class="card" href="日報表" target="_self">
    <div class="icon-wrap" style="background:#E6F1FB;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="#185FA5">
        <path d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-7 14H7v-2h5v2zm5-4H7v-2h10v2zm0-4H7V7h10v2z"/>
      </svg>
    </div>
    <div class="card-title">日報表</div>
    <div class="card-desc">直營店每日營收，彰化與台中區自動彙整</div>
    <span class="card-arrow">開啟 →</span>
  </a>

  <a class="card" href="日銷量表" target="_self">
    <div class="icon-wrap" style="background:#EAF3DE;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="#3B6D11">
        <path d="M16 6l2.29 2.29-4.88 4.88-4-4L2 16.59 3.41 18l6-6 4 4 6.3-6.29L22 12V6h-6z"/>
      </svg>
    </div>
    <div class="card-title">日銷量表</div>
    <div class="card-desc">各店品項粒數統計，逐日累積月報</div>
    <span class="card-arrow">開啟 →</span>
  </a>

  <a class="card" href="檳榔仔損壞表" target="_self">
    <div class="icon-wrap" style="background:#FBE9E9;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="#A32D2D">
        <path d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-2 10H7v-2h10v2z"/>
      </svg>
    </div>
    <div class="card-title">檳榔仔損壞表</div>
    <div class="card-desc">上傳百貨統計，自動填入各店使用量與損毀量</div>
    <span class="card-arrow">開啟 →</span>
  </a>

  <a class="card" href="配貨系統" target="_self">
    <div class="icon-wrap" style="background:#FAEEDA;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="#854F0B">
        <path d="M20 8h-3V4H3c-1.1 0-2 .9-2 2v11h2c0 1.66 1.34 3 3 3s3-1.34 3-3h6c0 1.66 1.34 3 3 3s3-1.34 3-3h2v-5l-3-4zm-.5 1.5L21.46 13H17V9.5h2.5zM6 18c-.55 0-1-.45-1-1s.45-1 1-1 1 .45 1 1-.45 1-1 1zm2.22-3c-.55-.61-1.33-1-2.22-1s-1.67.39-2.22 1H3V6h12v9H8.22zM18 18c-.55 0-1-.45-1-1s.45-1 1-1 1 .45 1 1-.45 1-1 1z"/>
      </svg>
    </div>
    <div class="card-title">配貨系統</div>
    <div class="card-desc">依銷量比例自動計算各店補退貨差額</div>
    <span class="card-arrow">開啟 →</span>
  </a>

</div>

<hr class="divider">
<p class="old-links">舊版入口（備用）：
<a href="https://reportgoodingk.streamlit.app/" target="_blank">舊版日報表</a> &nbsp;·&nbsp;
<a href="https://goodinksales.streamlit.app/" target="_blank">舊版日銷量表</a> &nbsp;·&nbsp;
<a href="https://gdkdistribution.streamlit.app/" target="_blank">舊版配貨系統</a></p>
<p class="footer">如需協助請聯繫管理員 &nbsp;·&nbsp; GDK © 2025</p>
""", unsafe_allow_html=True)
