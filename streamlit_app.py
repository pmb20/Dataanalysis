import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit.components.v1 as components
import io

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    layout="wide",
    page_title="FinanceIQ 2024",
    page_icon="💹",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# GLOBAL STYLE INJECTION
# ─────────────────────────────────────────────────────────────────────────────
GLOBAL_CSS = """
<style>
/* ---- Reset & Base ---- */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
    background-color: #0A0E1A !important;
    color: #E5E7EB !important;
}

/* ---- Hide Streamlit chrome ---- */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
.stDeployButton {display: none;}
div[data-testid="stToolbar"] {display: none;}

/* ---- Scrollbar ---- */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #111827; }
::-webkit-scrollbar-thumb { background: #6C63FF; border-radius: 4px; }

/* ---- Main container ---- */
.block-container {
    padding: 1.5rem 2rem 2rem 2rem !important;
    max-width: 100% !important;
}

/* ---- Sidebar ---- */
[data-testid="stSidebar"] {
    background: #0D1120 !important;
    border-right: 1px solid #1F2937 !important;
}
[data-testid="stSidebar"] .block-container {
    padding: 1.5rem 1rem !important;
}

/* ---- KPI Cards ---- */
.kpi-card {
    background: linear-gradient(145deg, #111827, #0D1523);
    border-radius: 14px;
    padding: 20px 22px;
    border: 1px solid #1F2937;
    box-shadow: 0 4px 24px rgba(0,0,0,0.4), 0 1px 0 rgba(255,255,255,0.04) inset;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
    position: relative;
    overflow: hidden;
}
.kpi-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 32px rgba(108,99,255,0.25), 0 1px 0 rgba(255,255,255,0.06) inset;
}
.kpi-card::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 3px;
    border-radius: 0 0 14px 14px;
}
.kpi-card.purple::after { background: linear-gradient(90deg, #6C63FF, #9D96FF); }
.kpi-card.cyan::after   { background: linear-gradient(90deg, #00D4FF, #00F5CC); }
.kpi-card.red::after    { background: linear-gradient(90deg, #FF6B6B, #FF9E9E); }
.kpi-card.gold::after   { background: linear-gradient(90deg, #FFD700, #FFEC6E); }
.kpi-card.green::after  { background: linear-gradient(90deg, #10B981, #6EE7B7); }
.kpi-card.indigo::after { background: linear-gradient(90deg, #818CF8, #A5B4FC); }

.kpi-icon {
    font-size: 28px;
    margin-bottom: 10px;
    display: block;
}
.kpi-value {
    font-size: 28px;
    font-weight: 800;
    line-height: 1.1;
    margin-bottom: 4px;
}
.kpi-label {
    font-size: 11px;
    font-weight: 500;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #6B7280;
    margin-bottom: 6px;
}
.kpi-delta {
    font-size: 12px;
    font-weight: 600;
}
.kpi-delta.up   { color: #10B981; }
.kpi-delta.down { color: #FF6B6B; }
.kpi-delta.neutral { color: #9CA3AF; }

/* ---- Chart Cards ---- */
.chart-card {
    background: #111827;
    border-radius: 14px;
    border: 1px solid #1F2937;
    padding: 4px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.35);
    transition: box-shadow 0.25s ease;
}
.chart-card:hover {
    box-shadow: 0 6px 28px rgba(108,99,255,0.18);
}

/* ---- Section headers ---- */
.section-header {
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #6C63FF;
    margin: 28px 0 14px 0;
    display: flex;
    align-items: center;
    gap: 8px;
}
.section-header::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, #6C63FF33, transparent);
    border-radius: 1px;
}

/* ---- Badge ---- */
.badge {
    display: inline-block;
    padding: 2px 8px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 700;
}
.badge-red   { background: rgba(255,107,107,0.15); color: #FF6B6B; border: 1px solid #FF6B6B55; }
.badge-green { background: rgba(16,185,129,0.15);  color: #10B981; border: 1px solid #10B98155; }
.badge-gold  { background: rgba(255,215,0,0.15);   color: #FFD700; border: 1px solid #FFD70055; }

/* ---- Sidebar Logo ---- */
.sidebar-logo {
    font-size: 26px;
    font-weight: 800;
    color: #6C63FF;
    letter-spacing: -0.5px;
    margin-bottom: 4px;
    text-shadow: 0 0 20px rgba(108,99,255,0.5);
}
.sidebar-subtitle {
    font-size: 11px;
    color: #4B5563;
    letter-spacing: 0.08em;
    margin-bottom: 24px;
    text-transform: uppercase;
}

/* ---- Filter labels ---- */
[data-testid="stSidebar"] label {
    font-size: 11px !important;
    font-weight: 600 !important;
    letter-spacing: 0.06em !important;
    text-transform: uppercase !important;
    color: #9CA3AF !important;
}

/* ---- Multiselect tags ---- */
.stMultiSelect [data-baseweb="tag"] {
    background-color: rgba(108,99,255,0.2) !important;
    border: 1px solid #6C63FF55 !important;
    color: #A78BFA !important;
}

/* ---- Dataframe ---- */
[data-testid="stDataFrame"] {
    border-radius: 10px;
    overflow: hidden;
}

/* ---- Expander ---- */
.streamlit-expanderHeader {
    background: #111827 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}

/* ---- Footer ---- */
.footer {
    text-align: center;
    color: #374151;
    font-size: 12px;
    margin-top: 40px;
    padding-top: 20px;
    border-top: 1px solid #1F2937;
    letter-spacing: 0.04em;
}

/* ---- Anomaly row highlight ---- */
.anomaly-row {
    background: rgba(255,107,107,0.08) !important;
    border-left: 3px solid #FF6B6B !important;
}

/* ---- Slider ---- */
.stSlider .st-bm { background: #6C63FF !important; }
.stSlider div[data-testid="stWidgetLabel"] p {
    color: #E5E7EB !important;
}
.stSlider div[data-testid="stTickBarMin"],
.stSlider div[data-testid="stTickBarMax"] {
    color: #E5E7EB !important;
    font-weight: 600 !important;
}
.stSlider div[data-presentation="true"] {
    color: #00D4FF !important;
    font-weight: 700 !important;
    font-size: 13px !important;
}
.stSlider div {
    color: #E5E7EB !important;
}

/* ---- Download button ---- */
.stDownloadButton button {
    background: linear-gradient(135deg, #6C63FF, #818CF8) !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    transition: all 0.2s ease !important;
}
.stDownloadButton button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 15px rgba(108,99,255,0.4) !important;
}
</style>
"""

st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# GSAP ANIMATION INJECTION
# ─────────────────────────────────────────────────────────────────────────────
GSAP_SCRIPT = """
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
<script>
(function() {
    function runAnimations() {
        if (typeof gsap === 'undefined') {
            setTimeout(runAnimations, 100);
            return;
        }

        var tl = gsap.timeline({ defaults: { ease: "power2.out" } });

        /* KPI cards staggered slide-up */
        var kpiCards = document.querySelectorAll('.kpi-card');
        if (kpiCards.length > 0) {
            tl.from(kpiCards, {
                y: 40,
                opacity: 0,
                duration: 0.7,
                ease: "power3.out",
                stagger: 0.15
            });
        }

        /* Chart containers fade-in */
        var chartCards = document.querySelectorAll('.chart-card');
        if (chartCards.length > 0) {
            tl.from(chartCards, {
                opacity: 0,
                y: 20,
                duration: 0.6,
                stagger: 0.2
            }, "-=0.3");
        }

        /* Section headers slide in from left */
        var sectionHeaders = document.querySelectorAll('.section-header');
        if (sectionHeaders.length > 0) {
            tl.from(sectionHeaders, {
                opacity: 0,
                x: -20,
                duration: 0.5,
                stagger: 0.1
            }, "-=0.4");
        }

        /* Sidebar pulse glow on filter label elements */
        var sidebar = document.querySelector('[data-testid="stSidebar"]');
        if (sidebar) {
            gsap.to(sidebar, {
                boxShadow: "2px 0 20px rgba(108,99,255,0.15)",
                duration: 2,
                ease: "sine.inOut",
                yoyo: true,
                repeat: -1
            });
        }
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', runAnimations);
    } else {
        runAnimations();
    }
})();
</script>
"""

components.html(GSAP_SCRIPT, height=0, scrolling=False)

# ─────────────────────────────────────────────────────────────────────────────
# DATA LOADING
# ─────────────────────────────────────────────────────────────────────────────
MONTH_ORDER = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

SHORT_MONTH = {
    "January": "Jan", "February": "Feb", "March": "Mar", "April": "Apr",
    "May": "May", "June": "Jun", "July": "Jul", "August": "Aug",
    "September": "Sep", "October": "Oct", "November": "Nov", "December": "Dec"
}

ACCENT = {
    "purple": "#6C63FF",
    "cyan":   "#00D4FF",
    "red":    "#FF6B6B",
    "gold":   "#FFD700",
    "green":  "#10B981",
    "indigo": "#818CF8",
}

CATEGORY_COLORS = [
    "#6C63FF", "#00D4FF", "#FF6B6B", "#FFD700", "#10B981",
    "#F97316", "#EC4899", "#8B5CF6", "#14B8A6", "#F59E0B",
    "#EF4444", "#3B82F6",
]

PLOTLY_LAYOUT = dict(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, sans-serif", color="#E5E7EB"),
    margin=dict(l=10, r=10, t=40, b=10),
)


@st.cache_data(show_spinner=False)
def load_data() -> pd.DataFrame:
    df = pd.read_csv("Indian_Finance_Transactions_2024.csv")

    # ── Date parsing ─────────────────────────────────────────────────────────
    df["date"] = pd.to_datetime(df["date"], dayfirst=False, errors="coerce")

    # ── Boolean normalisation ─────────────────────────────────────────────────
    for col in ["is_weekend", "is_recurring", "is_anomaly"]:
        if col in df.columns:
            if df[col].dtype == object:
                df[col] = df[col].astype(str).str.strip().str.lower().map(
                    {"true": True, "false": False, "1": True, "0": False}
                ).fillna(False)
            df[col] = df[col].astype(bool)

    # ── Month ordering ────────────────────────────────────────────────────────
    if "month_name" in df.columns:
        df["month_name"] = pd.Categorical(
            df["month_name"], categories=MONTH_ORDER, ordered=True
        )

    # ── Numeric coercion ──────────────────────────────────────────────────────
    for col in ["amount", "account_balance", "financial_health_score"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


# ─────────────────────────────────────────────────────────────────────────────
# HELPER UTILITIES
# ─────────────────────────────────────────────────────────────────────────────
def fmt_inr(val: float) -> str:
    """Format a number in Indian currency notation."""
    if val >= 1_00_00_000:
        return f"₹{val/1_00_00_000:.2f}Cr"
    elif val >= 1_00_000:
        return f"₹{val/1_00_000:.2f}L"
    elif val >= 1_000:
        return f"₹{val/1_000:.1f}K"
    else:
        return f"₹{val:,.0f}"


def kpi_card(value: str, label: str, accent: str,
             delta: str = "", delta_dir: str = "neutral") -> str:
    delta_html = ""
    if delta:
        arrow = "▲" if delta_dir == "up" else ("▼" if delta_dir == "down" else "—")
        delta_html = (
            f'<div class="kpi-delta {delta_dir}">{arrow} {delta}</div>'
        )
    return f"""
<div class="kpi-card {accent}">
    <div class="kpi-value">{value}</div>
    <div class="kpi-label">{label}</div>
    {delta_html}
</div>
"""


def section_header(title: str, icon: str = "") -> None:
    st.markdown(
        f'<div class="section-header">{title}</div>',
        unsafe_allow_html=True,
    )


def chart_wrap(fig, key: str = "") -> None:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True, key=key)
    st.markdown("</div>", unsafe_allow_html=True)


def hex_to_rgba(hex_str: str, alpha: float) -> str:
    hex_str = hex_str.lstrip('#')
    lv = len(hex_str)
    if lv == 3:
        rgb = tuple(int(hex_str[i:i+1]*2, 16) for i in (0, 1, 2))
    else:
        rgb = tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))
    return f"rgba({rgb[0]}, {rgb[1]}, {rgb[2]}, {alpha})"


def health_color(score: float) -> str:
    if score >= 80:
        return ACCENT["green"]
    elif score >= 60:
        return ACCENT["gold"]
    return ACCENT["red"]


def prior_month_val(df_full: pd.DataFrame, current_month: int,
                    col: str, agg: str = "sum",
                    tx_type: str | None = None) -> float | None:
    prev = current_month - 1
    if prev < 1:
        return None
    sub = df_full[df_full["date"].dt.month == prev]
    if tx_type:
        sub = sub[sub["transaction_type"] == tx_type]
    if sub.empty:
        return None
    return sub[col].sum() if agg == "sum" else sub[col].mean()


# ─────────────────────────────────────────────────────────────────────────────
# LOAD DATA
# ─────────────────────────────────────────────────────────────────────────────
with st.spinner(""):
    df_raw = load_data()

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sidebar-logo">FinanceIQ</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-subtitle">Personal Finance Analytics · 2024</div>', unsafe_allow_html=True)
    st.divider()

    # ── User ─────────────────────────────────────────────────────────────────
    all_users = sorted(df_raw["user_name"].dropna().unique().tolist())
    sel_users = st.multiselect(
        "User", all_users, default=all_users, key="sel_users"
    )

    # ── Month ─────────────────────────────────────────────────────────────────
    all_months = [m for m in MONTH_ORDER if m in df_raw["month_name"].cat.categories]
    sel_months = st.multiselect(
        "Month", all_months, default=all_months, key="sel_months"
    )

    # ── Category ──────────────────────────────────────────────────────────────
    all_cats = sorted(df_raw["category"].dropna().unique().tolist())
    sel_cats = st.multiselect(
        "Category", all_cats, default=all_cats, key="sel_cats"
    )

    # ── City ──────────────────────────────────────────────────────────────────
    all_cities = sorted(df_raw["city"].dropna().unique().tolist())
    sel_cities = st.multiselect(
        "City", all_cities, default=all_cities, key="sel_cities"
    )

    # ── Transaction Type ──────────────────────────────────────────────────────
    sel_tx_type = st.radio(
        "Transaction Type", ["All", "Credit", "Debit"],
        horizontal=True, key="sel_tx_type"
    )

    # ── Payment Mode ──────────────────────────────────────────────────────────
    all_modes = sorted(df_raw["payment_mode"].dropna().unique().tolist())
    sel_modes = st.multiselect(
        "Payment Mode", all_modes, default=all_modes, key="sel_modes"
    )

    # ── Amount Range ──────────────────────────────────────────────────────────
    amt_min_global = float(df_raw["amount"].min())
    amt_max_global = float(df_raw["amount"].max())
    sel_amt = st.slider(
        "Amount Range (₹)",
        min_value=amt_min_global,
        max_value=amt_max_global,
        value=(amt_min_global, amt_max_global),
        format="₹%.0f",
        key="sel_amt",
    )

    # ── Anomalies Toggle ──────────────────────────────────────────────────────
    only_anomalies = st.checkbox("Show Anomalies Only", value=False, key="only_anom")

    st.divider()
    st.caption("© 2024 FinanceIQ Analytics")

# ─────────────────────────────────────────────────────────────────────────────
# APPLY FILTERS
# ─────────────────────────────────────────────────────────────────────────────
mask = (
    df_raw["user_name"].isin(sel_users if sel_users else all_users)
    & df_raw["month_name"].isin(sel_months if sel_months else all_months)
    & df_raw["category"].isin(sel_cats if sel_cats else all_cats)
    & df_raw["city"].isin(sel_cities if sel_cities else all_cities)
    & df_raw["payment_mode"].isin(sel_modes if sel_modes else all_modes)
    & (df_raw["amount"] >= sel_amt[0])
    & (df_raw["amount"] <= sel_amt[1])
)

if sel_tx_type != "All":
    mask &= df_raw["transaction_type"] == sel_tx_type

if only_anomalies:
    mask &= df_raw["is_anomaly"] == True

df = df_raw[mask].copy()

# ─────────────────────────────────────────────────────────────────────────────
# DASHBOARD HEADER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div style="display:flex; align-items:center; gap:16px; margin-bottom:6px;">
        <div>
            <div style="font-size:28px; font-weight:800; color:#E5E7EB; line-height:1.1;">
                FinanceIQ <span style="color:#6C63FF;">2024</span>
            </div>
            <div style="font-size:13px; color:#4B5563; letter-spacing:0.06em; text-transform:uppercase;">
                Indian Personal Finance &amp; Spending Analytics
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    f'<div style="font-size:12px; color:#374151; margin-bottom:16px;">'
    f'Showing <b style="color:#6C63FF;">{len(df):,}</b> of '
    f'<b>{len(df_raw):,}</b> transactions &nbsp;·&nbsp; '
    f'Filters active: {sum([bool(sel_users and len(sel_users)<len(all_users)), bool(sel_months and len(sel_months)<len(all_months)), sel_tx_type!="All", only_anomalies])} '
    f'</div>',
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────────────────────────────────────
# KPI CALCULATIONS
# ─────────────────────────────────────────────────────────────────────────────
total_tx         = len(df)
total_spend      = df.loc[df["transaction_type"] == "Debit", "amount"].sum()
total_income     = df.loc[df["transaction_type"] == "Credit", "amount"].sum()
avg_health       = df["financial_health_score"].mean() if not df.empty else 0.0
anomaly_count    = df["is_anomaly"].sum()
avg_balance      = df["account_balance"].mean() if not df.empty else 0.0

# Delta vs prior month (use full unfiltered data as baseline)
current_m = df["date"].dt.month.mode().iloc[0] if not df.empty else 0
prior_spend  = prior_month_val(df_raw, current_m, "amount", "sum", "Debit")
prior_income = prior_month_val(df_raw, current_m, "amount", "sum", "Credit")

def delta_pct(current, prior) -> tuple[str, str]:
    if prior is None or prior == 0:
        return "", "neutral"
    pct = (current - prior) / prior * 100
    return f"{abs(pct):.1f}%", "up" if pct > 0 else "down"

spend_d, spend_dir   = delta_pct(total_spend, prior_spend)
income_d, income_dir = delta_pct(total_income, prior_income)

health_lbl = (
    '<span class="badge badge-green">Healthy</span>'   if avg_health >= 80 else
    '<span class="badge badge-gold">Moderate</span>'  if avg_health >= 60 else
    '<span class="badge badge-red">At Risk</span>'
)

# ─────────────────────────────────────────────────────────────────────────────
# KPI ROW
# ─────────────────────────────────────────────────────────────────────────────
section_header("Key Performance Indicators", "")

k1, k2, k3, k4, k5, k6 = st.columns(6)

with k1:
    st.markdown(kpi_card(f"{total_tx:,}", "Total Transactions", "purple"), unsafe_allow_html=True)
with k2:
    st.markdown(kpi_card(fmt_inr(total_spend), "Total Spend", "red",
                         spend_d, spend_dir), unsafe_allow_html=True)
with k3:
    st.markdown(kpi_card(fmt_inr(total_income), "Total Income", "green",
                         income_d, income_dir), unsafe_allow_html=True)
with k4:
    st.markdown(
        f"""
        <div class="kpi-card gold">
            <div class="kpi-value" style="color:{health_color(avg_health)};">{avg_health:.1f}</div>
            <div class="kpi-label">Avg Health Score</div>
            {health_lbl}
        </div>
        """,
        unsafe_allow_html=True,
    )
with k5:
    st.markdown(
        f"""
        <div class="kpi-card red">
            <div class="kpi-value" style="color:#FF6B6B;">{int(anomaly_count):,}</div>
            <div class="kpi-label">Anomalies Detected</div>
            <span class="badge badge-red">Flagged</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
with k6:
    st.markdown(kpi_card(fmt_inr(avg_balance), "Avg Account Balance", "cyan"), unsafe_allow_html=True)

st.write("")  # spacer

# ─────────────────────────────────────────────────────────────────────────────
# EXECUTIVE ANALYTICS SUMMARY
# ─────────────────────────────────────────────────────────────────────────────
section_header("Executive Summary", "")

sum_col1, sum_col2 = st.columns([1.5, 3.5])
with sum_col1:
    summary_tx_type = st.radio(
        "Summary Segment:",
        ["All Transactions", "Debit (Spend)", "Credit (Income)"],
        horizontal=False,
        key="summary_tx_type"
    )
    st.write("")
    gen_btn = st.button(
        "Generate Summary",
        key="gen_summary_btn",
        use_container_width=True,
        type="primary",
    )
    if gen_btn:
        # Build the summary for the selected segment and store it
        if summary_tx_type == "Debit (Spend)":
            _sum_df = df[df["transaction_type"] == "Debit"]
        elif summary_tx_type == "Credit (Income)":
            _sum_df = df[df["transaction_type"] == "Credit"]
        else:
            _sum_df = df.copy()

        if _sum_df.empty:
            st.session_state["exec_summary"] = None
            st.session_state["exec_summary_label"] = summary_tx_type
        else:
            _total = _sum_df["amount"].sum()
            _avg = _sum_df["amount"].mean()
            _count = len(_sum_df)
            _health = _sum_df["financial_health_score"].mean()
            _anomaly = (_sum_df["is_anomaly"].sum() / _count * 100) if _count > 0 else 0.0

            _cat = _sum_df.groupby("category")["amount"].sum().sort_values(ascending=False)
            _top_cat = _cat.index[0] if not _cat.empty else "N/A"
            _top_cat_val = _cat.values[0] if not _cat.empty else 0
            _top_cat_pct = (_top_cat_val / _total * 100) if _total > 0 else 0

            _merch = _sum_df.groupby("merchant_name")["amount"].sum().sort_values(ascending=False)
            _top_merch = _merch.index[0] if not _merch.empty else "N/A"

            _pm = _sum_df.groupby("payment_mode")["amount"].sum().sort_values(ascending=False)
            _top_pm = _pm.index[0] if not _pm.empty else "N/A"

            st.session_state["exec_summary"] = f"""
### Executive Summary — {summary_tx_type}

**Key Financial Indicators:**
- **Total Volume:** {_count:,} transactions processed.
- **Aggregate Value:** {fmt_inr(_total)}
- **Average Transaction Value:** {fmt_inr(_avg)}
- **Average Financial Health Score:** {_health:.1f} / 100 &nbsp;*({"Healthy" if _health >= 80 else "Moderate" if _health >= 60 else "At Risk"})*
- **Anomaly Incidence Rate:** {_anomaly:.1f}% of transactions flagged as anomalies.

**Behavioral Insights:**
- **Primary Category:** **{_top_cat}** accounts for **{fmt_inr(_top_cat_val)}** ({_top_cat_pct:.1f}% of total).
- **Top Merchant / Counterparty:** **{_top_merch}** is the leading counterparty by value in this segment.
- **Preferred Payment Channel:** **{_top_pm}** is the dominant payment mode.

*Report generated for segment: **{summary_tx_type}**. Reflects currently applied sidebar filters.*
"""
            st.session_state["exec_summary_label"] = summary_tx_type

with sum_col2:
    saved = st.session_state.get("exec_summary", None)
    if saved:
        st.markdown(
            f'<div style="background-color:#111827; padding:24px 28px; border-radius:14px; '
            f'border:1px solid #2D3748; line-height:1.8;">'
            f'{saved}'
            f'</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div style="background-color:#111827; padding:24px 28px; border-radius:14px; '
            'border:1px solid #2D3748; color:#6B7280; font-size:0.95rem; text-align:center;">'
            'Select a segment on the left and click <strong>Generate Summary</strong> to view the executive report.'
            '</div>',
            unsafe_allow_html=True,
        )

st.write("")  # spacer

# ─────────────────────────────────────────────────────────────────────────────
# ROW 1 — DONUT · GROUPED BAR
# ─────────────────────────────────────────────────────────────────────────────
section_header("Spending & Income Overview", "")

r1c1, r1c2 = st.columns([1.2, 1.8])

# ── Donut – Spending by Category ─────────────────────────────────────────────
with r1c1:
    debit_df = df[df["transaction_type"] == "Debit"]
    cat_spend = debit_df.groupby("category", as_index=False)["amount"].sum()
    cat_spend = cat_spend.sort_values("amount", ascending=False)

    fig_donut = go.Figure(
        go.Pie(
            labels=cat_spend["category"],
            values=cat_spend["amount"],
            hole=0.62,
            marker=dict(colors=CATEGORY_COLORS[:len(cat_spend)],
                        line=dict(color="#0A0E1A", width=2)),
            textinfo="percent",
            hovertemplate="<b>%{label}</b><br>₹%{value:,.0f}<br>%{percent}<extra></extra>",
        )
    )
    fig_donut.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="Spending by Category", font=dict(size=14, color="#E5E7EB"), x=0.02),
        legend=dict(orientation="h", y=-0.12, font=dict(size=10)),
        annotations=[dict(
            text=f"<b>{fmt_inr(debit_df['amount'].sum())}</b>",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=18, color="#6C63FF"),
        )],
        height=420,
    )
    chart_wrap(fig_donut, "donut_cat")

# ── Grouped Bar – Monthly Income vs Expenses ──────────────────────────────────
with r1c2:
    monthly = (
        df.groupby(["month_name", "transaction_type"], as_index=False)["amount"]
        .sum()
    )
    monthly["month_short"] = monthly["month_name"].map(SHORT_MONTH).fillna(monthly["month_name"].astype(str))

    # Keep sort order
    month_sort = {m: i for i, m in enumerate(MONTH_ORDER)}
    monthly["sort_idx"] = monthly["month_name"].map(month_sort)
    monthly = monthly.sort_values("sort_idx")

    color_map = {"Debit": ACCENT["red"], "Credit": ACCENT["green"]}
    fig_bar = px.bar(
        monthly, x="month_short", y="amount",
        color="transaction_type",
        barmode="group",
        color_discrete_map=color_map,
        labels={"amount": "Amount (₹)", "month_short": "Month", "transaction_type": "Type"},
    )
    fig_bar.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="Monthly Income vs Expenses", font=dict(size=14, color="#E5E7EB"), x=0.02),
        legend=dict(orientation="h", y=1.08, x=0, font=dict(size=10)),
        xaxis=dict(showgrid=False, tickfont=dict(size=10)),
        yaxis=dict(showgrid=True, gridcolor="#1F2937", tickformat=",.0f"),
        height=420,
        bargap=0.25,
    )
    chart_wrap(fig_bar, "monthly_bar")


# ─────────────────────────────────────────────────────────────────────────────
# ROW 2 — ACCOUNT BALANCE TREND (FULL WIDTH)
# ─────────────────────────────────────────────────────────────────────────────
section_header("Account Balance Trend", "")

if not df.empty:
    bal_df = df.copy()
    
    unique_users = sorted(bal_df["user_name"].dropna().unique().tolist())
    balance_view = st.selectbox(
        "Select Balance Trend View Mode:",
        ["Combined Portfolio Average", "All Selected Users (Separate Lines)"] + unique_users,
        key="balance_view_select"
    )
    
    bal_df["week_start"] = bal_df["date"] - pd.to_timedelta(bal_df["date"].dt.dayofweek, unit="D")
    
    fig_line = go.Figure()
    line_colors = [ACCENT["purple"], ACCENT["cyan"], ACCENT["gold"],
                   ACCENT["green"], ACCENT["red"]]
                   
    if balance_view == "Combined Portfolio Average":
        combined_trend = (
            bal_df.groupby("week_start", as_index=False)["account_balance"].mean()
        ).sort_values("week_start")
        
        fig_line.add_trace(go.Scatter(
            x=combined_trend["week_start"], y=combined_trend["account_balance"],
            mode="lines",
            name="Portfolio Average",
            line=dict(color=ACCENT["cyan"], width=4, shape="spline"),
            hovertemplate="<b>Combined Portfolio</b><br>Week of %{x|%d %b %Y}<br>₹%{y:,.0f}<extra></extra>",
        ))
        title_text = "Combined Portfolio Account Balance (Weekly Average)"
        
    elif balance_view == "All Selected Users (Separate Lines)":
        bal_trend = (
            bal_df.groupby(["week_start", "user_name"], as_index=False)["account_balance"].mean()
        ).sort_values("week_start")
        
        for i, user in enumerate(bal_trend["user_name"].unique()):
            ud = bal_trend[bal_trend["user_name"] == user]
            col_c = line_colors[i % len(line_colors)]
            fig_line.add_trace(go.Scatter(
                x=ud["week_start"], y=ud["account_balance"],
                mode="lines",
                name=user,
                line=dict(color=col_c, width=3, shape="spline"),
                hovertemplate=f"<b>{user}</b><br>Week of %{{x|%d %b %Y}}<br>₹%{{y:,.0f}}<extra></extra>",
            ))
        title_text = "Account Balance Trend by User (Weekly Average)"
        
    else:
        user_trend = (
            bal_df[bal_df["user_name"] == balance_view]
            .groupby("week_start", as_index=False)["account_balance"].mean()
        ).sort_values("week_start")
        
        fig_line.add_trace(go.Scatter(
            x=user_trend["week_start"], y=user_trend["account_balance"],
            mode="lines",
            name=balance_view,
            line=dict(color=ACCENT["purple"], width=4, shape="spline"),
            hovertemplate=f"<b>{balance_view}</b><br>Week of %{{x|%d %b %Y}}<br>₹%{{y:,.0f}}<extra></extra>",
        ))
        title_text = f"Account Balance Trend: {balance_view} (Weekly Average)"

    fig_line.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text=title_text, font=dict(size=14, color="#E5E7EB"), x=0.01),
        legend=dict(orientation="h", y=1.08, x=0, font=dict(size=10)),
        xaxis=dict(showgrid=False, tickformat="%b %d", tickfont=dict(size=9)),
        yaxis=dict(showgrid=True, gridcolor="#1F2937", tickformat=",.0f"),
        height=380,
    )
    chart_wrap(fig_line, "balance_trend")
else:
    st.info("No balance data available for the current selection.")

# ─────────────────────────────────────────────────────────────────────────────
# ROW 2 — PIE (Payment Mode) · HORIZONTAL BAR (Top Merchants)
# ─────────────────────────────────────────────────────────────────────────────
section_header("Payment & Merchant Insights", "")

r2c1, r2c2 = st.columns([1, 1.4])

# ── Pie – Payment Mode Distribution ──────────────────────────────────────────
with r2c1:
    mode_dist = df.groupby("payment_mode", as_index=False)["amount"].sum()
    mode_dist = mode_dist.sort_values("amount", ascending=False)

    pulls = [0.08] + [0] * (len(mode_dist) - 1)
    fig_pie = go.Figure(
        go.Pie(
            labels=mode_dist["payment_mode"],
            values=mode_dist["amount"],
            pull=pulls,
            marker=dict(
                colors=[ACCENT["purple"], ACCENT["cyan"], ACCENT["gold"],
                        ACCENT["green"], ACCENT["red"], "#818CF8"],
                line=dict(color="#0A0E1A", width=2),
            ),
            textinfo="label+percent",
            hovertemplate="<b>%{label}</b><br>₹%{value:,.0f}<br>%{percent}<extra></extra>",
        )
    )
    fig_pie.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="Payment Mode Distribution", font=dict(size=14, color="#E5E7EB"), x=0.02),
        legend=dict(orientation="v", x=1.02, font=dict(size=10)),
        height=380,
    )
    chart_wrap(fig_pie, "pie_mode")

# ── Horizontal Bar – Top 10 Merchants ────────────────────────────────────────
with r2c2:
    top_merch = (
        df[df["transaction_type"] == "Debit"]
        .groupby("merchant_name", as_index=False)["amount"]
        .sum()
        .nlargest(10, "amount")
        .sort_values("amount")
    )

    n = len(top_merch)
    bar_colors = [
        f"rgba(108,99,255,{0.4 + 0.06*i})" for i in range(n)
    ]

    fig_hbar = go.Figure(
        go.Bar(
            x=top_merch["amount"],
            y=top_merch["merchant_name"],
            orientation="h",
            marker=dict(
                color=bar_colors,
                line=dict(color="#6C63FF", width=0.5),
            ),
            hovertemplate="<b>%{y}</b><br>₹%{x:,.0f}<extra></extra>",
            text=[fmt_inr(v) for v in top_merch["amount"]],
            textposition="outside",
            textfont=dict(size=10, color="#9CA3AF"),
        )
    )
    fig_hbar.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="Top 10 Merchants by Spend", font=dict(size=14, color="#E5E7EB"), x=0.02),
        xaxis=dict(showgrid=True, gridcolor="#1F2937", tickformat=",.0f", tickfont=dict(size=9)),
        yaxis=dict(showgrid=False, tickfont=dict(size=10)),
        height=380,
    )
    chart_wrap(fig_hbar, "hbar_merchants")

# ─────────────────────────────────────────────────────────────────────────────
# ROW 3 — DAILY ROLLING LINE · WEEKDAY vs WEEKEND STACKED BAR
# ─────────────────────────────────────────────────────────────────────────────
section_header("Trend & Behavioural Analysis", "")

r3c1, r3c2 = st.columns([1.2, 1])

# ── Line – Daily Spending (7-day rolling avg) ─────────────────────────────────
with r3c1:
    daily = (
        df[df["transaction_type"] == "Debit"]
        .groupby("date")["amount"].sum()
        .reset_index()
        .sort_values("date")
    )
    daily["rolling_7"] = daily["amount"].rolling(7, min_periods=1).mean()

    fig_roll = go.Figure()
    fig_roll.add_trace(go.Scatter(
        x=daily["date"], y=daily["amount"],
        name="Daily Spend",
        mode="lines",
        line=dict(color=hex_to_rgba(ACCENT["purple"], 0.35), width=1),
        hovertemplate="%{x|%d %b}<br>₹%{y:,.0f}<extra>Daily</extra>",
    ))
    fig_roll.add_trace(go.Scatter(
        x=daily["date"], y=daily["rolling_7"],
        name="7-Day Avg",
        mode="lines",
        line=dict(color=ACCENT["cyan"], width=2.5, shape="spline"),
        fill="tozeroy",
        fillcolor="rgba(0,212,255,0.07)",
        hovertemplate="%{x|%d %b}<br>₹%{y:,.0f}<extra>7-Day Avg</extra>",
    ))
    fig_roll.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="Daily Spending Trend (7-Day Rolling Avg)", font=dict(size=14, color="#E5E7EB"), x=0.02),
        legend=dict(orientation="h", y=1.08, font=dict(size=10)),
        xaxis=dict(showgrid=False, tickformat="%b %d", tickfont=dict(size=9)),
        yaxis=dict(showgrid=True, gridcolor="#1F2937", tickformat=",.0f"),
        height=360,
    )
    chart_wrap(fig_roll, "rolling_daily")

# ── Stacked Bar – Weekday vs Weekend by Category ──────────────────────────────
with r3c2:
    wknd_cat = (
        df[df["transaction_type"] == "Debit"]
        .groupby(["category", "is_weekend"], as_index=False)["amount"]
        .sum()
    )
    wknd_cat["day_type"] = wknd_cat["is_weekend"].map(
        {True: "Weekend", False: "Weekday"}
    )

    # Limit to top 8 categories by total spend to avoid clutter
    top_cats = (
        wknd_cat.groupby("category")["amount"].sum()
        .nlargest(8).index.tolist()
    )
    wknd_cat = wknd_cat[wknd_cat["category"].isin(top_cats)]

    fig_wknd = px.bar(
        wknd_cat, x="category", y="amount", color="day_type",
        barmode="stack",
        color_discrete_map={"Weekend": ACCENT["purple"], "Weekday": ACCENT["cyan"]},
        labels={"amount": "Amount (₹)", "category": "Category", "day_type": "Day Type"},
    )
    fig_wknd.update_layout(
        **PLOTLY_LAYOUT,
        title=dict(text="Weekday vs Weekend Spend by Category", font=dict(size=14, color="#E5E7EB"), x=0.02),
        legend=dict(orientation="h", y=1.08, font=dict(size=10)),
        xaxis=dict(showgrid=False, tickfont=dict(size=9), tickangle=-30),
        yaxis=dict(showgrid=True, gridcolor="#1F2937", tickformat=",.0f"),
        height=360,
    )
    chart_wrap(fig_wknd, "stacked_wknd")

# ─────────────────────────────────────────────────────────────────────────────
# ROW 4 — SCATTER (Amount vs Health Score) — FULL WIDTH
# ─────────────────────────────────────────────────────────────────────────────
section_header("Correlation: Amount vs Financial Health", "")

sc_mode = st.radio(
    "Scatter Plot Display Mode:",
    ["Grouped by Category & User (Clean & Insightful)", "All Individual Transactions (Sampled & Translucent)"],
    horizontal=True,
    key="scatter_display_mode"
)

scatter_df = df.copy()

if sc_mode == "Grouped by Category & User (Clean & Insightful)":
    if not scatter_df.empty:
        agg_df = (
            scatter_df.groupby(["category", "user_name"], as_index=False)
            .agg(
                amount=("amount", "sum"),
                financial_health_score=("financial_health_score", "mean"),
                tx_count=("transaction_id", "count")
            )
        )
        
        all_scatter_cats = agg_df["category"].unique()
        cat_color_map = {c: CATEGORY_COLORS[i % len(CATEGORY_COLORS)]
                         for i, c in enumerate(all_scatter_cats)}
        
        fig_scatter = px.scatter(
            agg_df,
            x="financial_health_score",
            y="amount",
            color="category",
            size="tx_count",
            size_max=10,
            color_discrete_map=cat_color_map,
            hover_data={
                "user_name": True,
                "category": True,
                "amount": ":,.0f",
                "financial_health_score": ":.1f",
                "tx_count": True,
            },
            labels={
                "financial_health_score": "Avg Financial Health Score",
                "amount": "Total Amount (₹)",
                "category": "Category",
                "tx_count": "Transactions",
                "user_name": "User",
            },
        )
        fig_scatter.update_traces(
            marker=dict(size=7, line=dict(width=0.8, color="rgba(255,255,255,0.25)")),
            opacity=0.82,
        )
    else:
        fig_scatter = go.Figure()
else:
    # All Individual Transactions
    if not scatter_df.empty:
        sampled_df = scatter_df.sample(n=min(len(scatter_df), 1000), random_state=42)
        
        all_scatter_cats = sampled_df["category"].unique()
        cat_color_map = {c: CATEGORY_COLORS[i % len(CATEGORY_COLORS)]
                         for i, c in enumerate(all_scatter_cats)}
        
        fig_scatter = px.scatter(
            sampled_df,
            x="financial_health_score",
            y="amount",
            color="category",
            color_discrete_map=cat_color_map,
            hover_data={
                "user_name": True,
                "merchant_name": True,
                "date": "|%d %b %Y",
                "amount": ":,.0f",
                "category": True,
                "financial_health_score": ":.1f",
            },
            labels={
                "financial_health_score": "Financial Health Score",
                "amount": "Transaction Amount (₹)",
                "category": "Category",
            },
        )
        fig_scatter.update_traces(
            marker=dict(size=3, line=dict(width=0.3, color="rgba(255,255,255,0.10)")),
            opacity=0.50,
        )
    else:
        fig_scatter = go.Figure()

fig_scatter.update_layout(
    **PLOTLY_LAYOUT,
    title=dict(
        text="Transaction Amount vs Financial Health Score correlation",
        font=dict(size=14, color="#E5E7EB"), x=0.01,
    ),
    legend=dict(
        orientation="h", y=-0.18, x=0,
        font=dict(size=10),
        itemsizing="constant",
    ),
    xaxis=dict(showgrid=True, gridcolor="#1F2937", range=[0, 105]),
    yaxis=dict(showgrid=True, gridcolor="#1F2937", tickformat=",.0f"),
    height=460,
)
chart_wrap(fig_scatter, "scatter_health")

# ─────────────────────────────────────────────────────────────────────────────
# FINANCIAL HEALTH GAUGE — PER USER
# ─────────────────────────────────────────────────────────────────────────────
section_header("Financial Health Gauges — Per User", "")

user_health = (
    df.groupby("user_name")["financial_health_score"]
    .mean()
    .reset_index()
    .sort_values("financial_health_score", ascending=False)
)

gauge_cols = st.columns(min(len(user_health), 5))

for idx, row in user_health.iterrows():
    col_idx = list(user_health.index).index(idx)
    if col_idx >= len(gauge_cols):
        break
    with gauge_cols[col_idx]:
        score = row["financial_health_score"]
        g_color = health_color(score)
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=score,
            number=dict(font=dict(size=22, color=g_color), suffix=""),
            title=dict(text=f"<b>{row['user_name'].split()[0]}</b>",
                       font=dict(size=12, color="#9CA3AF")),
            gauge=dict(
                axis=dict(range=[0, 100], tickwidth=1,
                          tickcolor="#374151", tickfont=dict(size=8)),
                bar=dict(color=g_color, thickness=0.3),
                bgcolor="#1F2937",
                borderwidth=0,
                steps=[
                    dict(range=[0, 60],   color="rgba(255,107,107,0.15)"),
                    dict(range=[60, 80],  color="rgba(255,215,0,0.12)"),
                    dict(range=[80, 100], color="rgba(16,185,129,0.12)"),
                ],
                threshold=dict(
                    line=dict(color=g_color, width=3),
                    thickness=0.8,
                    value=score,
                ),
            ),
        ))
        fig_gauge.update_layout(
            **PLOTLY_LAYOUT,
            height=220,
        )
        st.plotly_chart(fig_gauge, use_container_width=True, key=f"gauge_{row['user_name']}")

# ─────────────────────────────────────────────────────────────────────────────
# ANOMALY ALERT PANEL
# ─────────────────────────────────────────────────────────────────────────────
section_header("Anomaly Intelligence", "")

anom_df = df[df["is_anomaly"] == True].copy()

with st.expander(f"Anomaly Alerts  —  {len(anom_df):,} flagged transactions", expanded=False):
    if anom_df.empty:
        st.info("No anomalies found in the current filter selection.")
    else:
        # Count badges
        reason_counts = anom_df["anomaly_reason"].value_counts()
        badge_html = " &nbsp;".join(
            f'<span class="badge badge-red">{r}: {c}</span>'
            for r, c in reason_counts.items()
        )
        st.markdown(badge_html, unsafe_allow_html=True)
        st.write("")

        # Mini bar chart of anomaly reasons
        fig_anom_bar = px.bar(
            reason_counts.reset_index(),
            x="anomaly_reason", y="count",
            color_discrete_sequence=[ACCENT["red"]],
            labels={"anomaly_reason": "Reason", "count": "Count"},
        )
        fig_anom_bar.update_layout(
            **PLOTLY_LAYOUT,
            title=dict(text="Anomaly Frequency by Reason", font=dict(size=13), x=0.01),
            xaxis=dict(showgrid=False, tickfont=dict(size=9)),
            yaxis=dict(showgrid=True, gridcolor="#1F2937"),
            height=240,
        )
        st.plotly_chart(fig_anom_bar, use_container_width=True, key="anom_bar")

        # Anomaly transactions table
        display_anom = anom_df[
            ["date", "user_name", "merchant_name", "category",
             "amount", "anomaly_reason", "financial_health_score"]
        ].copy()
        display_anom["date"] = display_anom["date"].dt.strftime("%d %b %Y")
        display_anom["amount"] = display_anom["amount"].apply(lambda x: f"₹{x:,.0f}")
        display_anom["financial_health_score"] = display_anom["financial_health_score"].round(1)
        display_anom = display_anom.rename(columns={
            "user_name": "User", "merchant_name": "Merchant",
            "category": "Category", "amount": "Amount",
            "anomaly_reason": "Reason", "financial_health_score": "Health",
        })
        st.dataframe(display_anom, use_container_width=True, hide_index=True)

# ─────────────────────────────────────────────────────────────────────────────
# DATA TABLE SECTION
# ─────────────────────────────────────────────────────────────────────────────
section_header("Transaction Explorer", "")

# Search bar
search_term = st.text_input(
    "Search merchant or category",
    placeholder="e.g. Swiggy, Healthcare…",
    key="search_bar",
)

table_df = df.copy()

if search_term:
    s = search_term.strip().lower()
    table_df = table_df[
        table_df["merchant_name"].str.lower().str.contains(s, na=False)
        | table_df["category"].str.lower().str.contains(s, na=False)
    ]

# Pagination
rows_per_page = 20
total_rows = len(table_df)
total_pages = max(1, (total_rows - 1) // rows_per_page + 1)

if total_pages > 1:
    page_num = st.slider("Page", min_value=1, max_value=total_pages,
                         value=1, key="page_slider")
else:
    page_num = 1
    st.caption(f"Showing all {total_rows} record(s) — page 1 of 1")
start_idx = (page_num - 1) * rows_per_page
end_idx   = start_idx + rows_per_page

page_df = table_df.iloc[start_idx:end_idx].copy()

# Format for display
page_display = page_df[[
    "date", "user_name", "merchant_name", "category",
    "amount", "transaction_type", "payment_mode",
    "account_balance", "is_anomaly", "financial_health_score",
]].copy()

st.dataframe(
    page_display,
    use_container_width=True,
    hide_index=True,
    column_config={
        "date":                  st.column_config.DateColumn("Date", format="DD MMM YYYY"),
        "amount":                st.column_config.NumberColumn("Amount (₹)", format="₹%.2f"),
        "account_balance":       st.column_config.NumberColumn("Balance (₹)", format="₹%.2f"),
        "financial_health_score":st.column_config.ProgressColumn(
                                     "Health Score", min_value=0, max_value=100, format="%.1f"
                                 ),
        "is_anomaly":            st.column_config.CheckboxColumn("Anomaly"),
        "user_name":             st.column_config.TextColumn("User"),
        "merchant_name":         st.column_config.TextColumn("Merchant"),
        "category":              st.column_config.TextColumn("Category"),
        "transaction_type":      st.column_config.TextColumn("Type"),
        "payment_mode":          st.column_config.TextColumn("Payment Mode"),
    },
)

st.caption(
    f"Showing rows {start_idx + 1}–{min(end_idx, total_rows)} of {total_rows:,} "
    f"({total_pages} page{'s' if total_pages > 1 else ''})"
)

# Download button
csv_bytes = table_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Filtered Data as CSV",
    data=csv_bytes,
    file_name="financeiq_filtered_transactions.csv",
    mime="text/csv",
    key="download_csv",
)

# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(
    '<div class="footer">© 2024 FinanceIQ Analytics | All Rights Reserved</div>',
    unsafe_allow_html=True,
)
