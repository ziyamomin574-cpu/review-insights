import html
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


DATA_PATH = Path(__file__).resolve().parent / "reviews_extracted.csv"

st.set_page_config(
    page_title="Review Insights",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if "theme" not in st.session_state:
    st.session_state.theme = "light"


def toggle_theme():
    st.session_state.theme = "dark" if st.session_state.theme == "light" else "light"


IS_DARK = st.session_state.theme == "dark"

CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap');
:root {{
  --bg: {"#09090b" if IS_DARK else "#ffffff"};
  --card: {"#0c0c0f" if IS_DARK else "#ffffff"};
  --bg-subtle: {"#18181b" if IS_DARK else "#f9fafb"};
  --border: {"#27272a" if IS_DARK else "#e4e4e7"};
  --border-subtle: {"#27272a" if IS_DARK else "#f0f0f2"};
  --text: {"#fafafa" if IS_DARK else "#09090b"};
  --text-muted: {"#a1a1aa" if IS_DARK else "#71717a"};
  --accent: #2563eb;
  --green: {"#22c55e" if IS_DARK else "#16a34a"};
  --red: {"#ef4444" if IS_DARK else "#dc2626"};
  --amber: {"#f59e0b" if IS_DARK else "#d97706"};
}}
header[data-testid="stHeader"], #MainMenu, footer, [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"], .stDeployButton {{
  display: none !important;
}}
html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"], .main,
.block-container, section[data-testid="stMain"] {{
  background: var(--bg) !important;
  color: var(--text) !important;
  font-family: "DM Sans", sans-serif !important;
}}
.block-container {{
  max-width: 1360px !important;
  padding: 1.75rem 2.5rem 3rem !important;
}}
.brand {{ display:flex; align-items:center; height:42px; }}
.brand-name {{ font-size:1.2rem; font-weight:700; letter-spacing:-0.02em; }}
.metric-card, .chart-wrap {{
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 10px;
  box-shadow: 0 1px 3px rgba(0,0,0,.04);
}}
.metric-card {{ padding: 1.25rem 1.4rem; }}
.metric-label {{ color: var(--text-muted); font-size:.78rem; font-weight:500; }}
.metric-value {{ color: var(--text); font-size:1.75rem; font-weight:700; letter-spacing:-.03em; margin-top:.15rem; }}
.chart-wrap {{ padding:1.2rem 1.2rem .6rem; }}
.chart-title {{ font-size:.82rem; font-weight:600; }}
.chart-subtitle {{ color:var(--text-muted); font-size:.72rem; margin-bottom:.8rem; }}
.data-table {{ width:100%; border-collapse:separate; border-spacing:0; font-size:.78rem; }}
.data-table th {{ text-align:left; padding:.6rem .8rem; color:var(--text-muted); font-weight:500; font-size:.72rem; text-transform:uppercase; border-bottom:1px solid var(--border); }}
.data-table td {{ padding:.65rem .8rem; color:var(--text); border-bottom:1px solid var(--border-subtle); }}
.badge {{ display:inline-block; padding:2px 9px; border-radius:6px; font-size:.72rem; font-weight:600; }}
.badge-blue {{ color:#2563eb; background:rgba(37,99,235,.1); }}
.badge-green {{ color:var(--green); background:rgba(34,197,94,.1); }}
.badge-red {{ color:var(--red); background:rgba(239,68,68,.1); }}
.badge-amber {{ color:var(--amber); background:rgba(245,158,11,.12); }}
.stButton button {{ width:100%; border:1px solid var(--border); background:var(--card); color:var(--text); }}
.stSelectbox div[data-baseweb="select"] > div, .stTextInput input {{
  background:var(--card) !important;
  border-color:var(--border) !important;
  color:var(--text) !important;
}}
div[data-testid="stHorizontalBlock"] {{ gap:.85rem; }}
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


df = load_data()

head_left, head_right = st.columns([8, 1])
with head_left:
    st.markdown('<div class="brand"><span class="brand-name">Review Insights</span></div>', unsafe_allow_html=True)
with head_right:
    st.button(
        "☀️ Light" if IS_DARK else "🌙 Dark",
        on_click=toggle_theme,
        use_container_width=True,
    )

tab_overview, tab_reviews = st.tabs(["Overview", "Review Explorer"])

with tab_overview:
    positive = (df["would_recommend"] == "yes").sum()
    negative = (df["would_recommend"] == "no").sum()
    service = (df["mentions_customer_service"] == "yes").sum()

    c1, c2, c3, c4 = st.columns(4)
    for col, label, value in [
        (c1, "Total reviews", f"{len(df):,}"),
        (c2, "Recommend", f"{positive:,}"),
        (c3, "Do not recommend", f"{negative:,}"),
        (c4, "Customer service", f"{service:,}"),
    ]:
        with col:
            st.markdown(
                f'<div class="metric-card"><div class="metric-label">{label}</div>'
                f'<div class="metric-value">{value}</div></div>',
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)
    left, right = st.columns(2)

    issue_counts = df["issue_type"].value_counts().rename_axis("Issue").reset_index(name="Reviews")
    with left:
        st.markdown(
            '<div class="chart-wrap"><div class="chart-title">Issue distribution</div>'
            '<div class="chart-subtitle">Extracted issue type across all reviews</div>',
            unsafe_allow_html=True,
        )
        fig = px.bar(issue_counts, x="Issue", y="Reviews", color="Issue")
        fig.update_layout(
            showlegend=False,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="DM Sans, sans-serif", color="#a1a1aa" if IS_DARK else "#71717a", size=11),
            margin=dict(l=0, r=0, t=8, b=0),
            xaxis=dict(gridcolor="rgba(0,0,0,.04)", tickangle=-25),
            yaxis=dict(gridcolor="rgba(0,0,0,.04)"),
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown("</div>", unsafe_allow_html=True)

    rec_counts = df["would_recommend"].value_counts().rename_axis("Response").reset_index(name="Reviews")
    with right:
        st.markdown(
            '<div class="chart-wrap"><div class="chart-title">Recommendation sentiment</div>'
            '<div class="chart-subtitle">Whether the review expresses a recommendation</div>',
            unsafe_allow_html=True,
        )
        fig = px.pie(rec_counts, names="Response", values="Reviews", hole=.68)
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="DM Sans, sans-serif", color="#a1a1aa" if IS_DARK else "#71717a", size=11),
            margin=dict(l=0, r=0, t=8, b=0),
            showlegend=True,
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown("</div>", unsafe_allow_html=True)

with tab_reviews:
    filter_col, search_col = st.columns([1, 2])
    with filter_col:
        issue_filter = st.selectbox("Issue type", ["All"] + sorted(df["issue_type"].dropna().unique().tolist()))
    with search_col:
        search = st.text_input("Search review text", placeholder="Type a keyword...")

    filtered = df.copy()
    if issue_filter != "All":
        filtered = filtered[filtered["issue_type"] == issue_filter]
    if search.strip():
        filtered = filtered[
            filtered["review_text"].str.contains(search.strip(), case=False, na=False)
        ]

    rows = []
    for _, row in filtered.head(100).iterrows():
        issue_badge = "badge-blue"
        rec = row["would_recommend"]
        rec_badge = "badge-green" if rec == "yes" else ("badge-red" if rec == "no" else "badge-amber")
        service_badge = "badge-green" if row["mentions_customer_service"] == "yes" else "badge-amber"
        rows.append(
            "<tr>"
            f'<td><span class="badge {issue_badge}">{html.escape(str(row["issue_type"]))}</span></td>'
            f'<td><span class="badge {rec_badge}">{html.escape(str(rec))}</span></td>'
            f'<td><span class="badge {service_badge}">{html.escape(str(row["mentions_customer_service"]))}</span></td>'
            f"<td>{html.escape(str(row['product_name']))}</td>"
            f"<td>{html.escape(str(row['review_text']))}</td>"
            "</tr>"
        )

    st.markdown(
        '<div class="chart-wrap"><div class="chart-title">Extracted reviews</div>'
        f'<div class="chart-subtitle">{len(filtered):,} matching rows</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<table class="data-table"><thead><tr><th>Issue</th><th>Recommend</th>'
        '<th>Customer service</th><th>Product</th><th>Review</th></tr></thead>'
        f"<tbody>{''.join(rows)}</tbody></table></div>",
        unsafe_allow_html=True,
    )
