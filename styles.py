"""Shared design system — injected on every page."""
import streamlit as st

PALETTE = {
    "bg":        "#0F1117",
    "surface":   "#1A1D27",
    "surface2":  "#22263A",
    "border":    "#2E3350",
    "blue":      "#0176D3",
    "blue_lt":   "#1B9AF7",
    "navy":      "#032D60",
    "teal":      "#0B827C",
    "green":     "#2E844A",
    "amber":     "#E07400",
    "red":       "#BA0517",
    "purple":    "#7526E3",
    "text":      "#E8ECF4",
    "muted":     "#8B92A8",
    "white":     "#FFFFFF",
}

def inject_global_css():
    P = PALETTE
    st.markdown(f"""
<style>
/* ── Reset & base ── */
[data-testid="stAppViewContainer"] {{
    background: {P['bg']};
    color: {P['text']};
}}
[data-testid="stHeader"] {{ background: transparent; }}
section[data-testid="stMain"] > div {{ padding-top: 1.2rem; }}

/* ── Sidebar ── */
[data-testid="stSidebar"] {{
    background: {P['surface']};
    border-right: 1px solid {P['border']};
}}
[data-testid="stSidebar"] * {{ color: {P['text']} !important; }}
[data-testid="stSidebar"] .stRadio label {{
    padding: 0.35rem 0.5rem;
    border-radius: 6px;
    transition: background 0.15s;
}}
[data-testid="stSidebar"] .stRadio label:hover {{
    background: {P['surface2']};
}}

/* ── Typography ── */
h1, h2, h3, h4 {{ color: {P['white']} !important; font-weight: 700; }}
p, li, span {{ color: {P['text']}; }}

/* ── Streamlit elements ── */
[data-testid="stDataFrame"] {{ background: {P['surface']}; border-radius: 10px; }}
.stDataFrame th {{ background: {P['surface2']} !important; color: {P['text']} !important; }}
.stDataFrame td {{ color: {P['text']} !important; }}
div[data-testid="stSlider"] label p {{ color: {P['text']} !important; }}
div[data-testid="stSelectSlider"] label p {{ color: {P['text']} !important; }}
.stCheckbox label p {{ color: {P['text']} !important; }}
div[data-testid="stTextInput"] label p {{ color: {P['text']} !important; }}
div[data-testid="stPasswordInput"] label p {{ color: {P['text']} !important; }}
input {{ background: {P['surface2']} !important; color: {P['text']} !important;
         border: 1px solid {P['border']} !important; border-radius: 8px !important; }}
div[data-testid="stMarkdownContainer"] p {{ color: {P['text']}; }}

/* ── Tabs ── */
button[data-baseweb="tab"] p {{ color: {P['muted']} !important; font-weight: 600; }}
button[data-baseweb="tab"][aria-selected="true"] p {{ color: {P['blue_lt']} !important; }}
[data-testid="stTabsContent"] {{ background: transparent; }}

/* ── Buttons ── */
div[data-testid="stButton"] button {{
    background: {P['surface2']};
    color: {P['text']};
    border: 1px solid {P['border']};
    border-radius: 8px;
    transition: all 0.15s;
}}
div[data-testid="stButton"] button:hover {{
    border-color: {P['blue']};
    box-shadow: 0 0 0 2px {P['blue']}44;
}}
div[data-testid="stButton"] button[kind="primary"] {{
    background: {P['blue']};
    border-color: {P['blue']};
    color: white;
}}

/* ── Cards ── */
.card {{
    background: {P['surface']};
    border: 1px solid {P['border']};
    border-radius: 12px;
    padding: 1.2rem 1.4rem;
}}
.card-accent {{
    background: {P['surface']};
    border: 1px solid {P['border']};
    border-radius: 12px;
    padding: 1.2rem 1.4rem;
    border-top: 3px solid {P['blue']};
}}

/* ── KPI chips ── */
.kpi-chip {{
    background: {P['surface2']};
    border: 1px solid {P['border']};
    border-radius: 12px;
    padding: 1.1rem 1.4rem;
    text-align: center;
}}
.kpi-chip .val {{
    font-size: 2rem;
    font-weight: 800;
    color: {P['white']};
    line-height: 1.1;
}}
.kpi-chip .lbl {{
    font-size: 0.78rem;
    color: {P['muted']};
    margin-top: 0.3rem;
    line-height: 1.3;
}}

/* ── Page header ── */
.page-header {{
    background: linear-gradient(120deg, {P['navy']} 0%, {P['blue']} 100%);
    border-radius: 12px;
    padding: 1.4rem 2rem;
    margin-bottom: 1.5rem;
    border: 1px solid {P['border']};
}}
.page-header .title {{
    font-size: 1.5rem;
    font-weight: 800;
    color: {P['white']};
    margin: 0;
}}
.page-header .sub {{
    font-size: 0.85rem;
    color: #A0C8FF;
    margin-top: 0.3rem;
}}

/* ── Badge ── */
.badge {{
    display: inline-block;
    padding: 2px 10px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.03em;
}}
.badge-blue   {{ background: {P['blue']}22; color: {P['blue_lt']}; border: 1px solid {P['blue']}55; }}
.badge-green  {{ background: {P['green']}22; color: #4CAF7D; border: 1px solid {P['green']}55; }}
.badge-amber  {{ background: {P['amber']}22; color: #FFB347; border: 1px solid {P['amber']}55; }}
.badge-red    {{ background: {P['red']}22; color: #FF6B6B; border: 1px solid {P['red']}55; }}
.badge-purple {{ background: {P['purple']}22; color: #A78BFA; border: 1px solid {P['purple']}55; }}
.badge-grey   {{ background: {P['surface2']}; color: {P['muted']}; border: 1px solid {P['border']}; }}

/* ── Divider ── */
hr {{ border-color: {P['border']} !important; }}

/* ── Alert boxes ── */
.alert-red {{
    background: {P['red']}18;
    border-left: 4px solid {P['red']};
    border-radius: 0 8px 8px 0;
    padding: 0.8rem 1.1rem;
    color: {P['text']};
}}
.alert-amber {{
    background: {P['amber']}18;
    border-left: 4px solid {P['amber']};
    border-radius: 0 8px 8px 0;
    padding: 0.8rem 1.1rem;
    color: {P['text']};
}}
.alert-green {{
    background: {P['green']}18;
    border-left: 4px solid {P['green']};
    border-radius: 0 8px 8px 0;
    padding: 0.8rem 1.1rem;
    color: {P['text']};
}}
.alert-blue {{
    background: {P['blue']}18;
    border-left: 4px solid {P['blue']};
    border-radius: 0 8px 8px 0;
    padding: 0.8rem 1.1rem;
    color: {P['text']};
}}

/* ── Scrollbar ── */
::-webkit-scrollbar {{ width: 6px; height: 6px; }}
::-webkit-scrollbar-track {{ background: {P['surface']}; }}
::-webkit-scrollbar-thumb {{ background: {P['border']}; border-radius: 3px; }}
</style>
""", unsafe_allow_html=True)


def page_header(icon, title, subtitle=""):
    st.markdown(f"""
<div class="page-header">
  <div class="title">{icon} {title}</div>
  {"" if not subtitle else f'<div class="sub">{subtitle}</div>'}
</div>
""", unsafe_allow_html=True)


def kpi_row(items):
    """items: list of (value, label, badge_class) tuples"""
    cols = st.columns(len(items))
    for col, (val, lbl, badge) in zip(cols, items):
        col.markdown(f"""
<div class="kpi-chip">
  <div class="val">{val}</div>
  <div class="lbl">{lbl}</div>
</div>
""", unsafe_allow_html=True)


def ctx_card(rows):
    """rows: list of (label, value_html)"""
    inner = ""
    for lbl, val in rows:
        inner += f"""
<div style="margin-bottom:1rem;">
  <div style="font-size:0.7rem;font-weight:700;letter-spacing:0.08em;
              text-transform:uppercase;color:#8B92A8;margin-bottom:0.25rem;">{lbl}</div>
  <div style="font-size:0.88rem;color:#E8ECF4;line-height:1.5;">{val}</div>
</div>"""
    st.markdown(f'<div class="card" style="height:100%;">{inner}</div>',
                unsafe_allow_html=True)


def badge(text, kind="blue"):
    return f'<span class="badge badge-{kind}">{text}</span>'
