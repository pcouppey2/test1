import streamlit as st

st.set_page_config(
    page_title="FDE France — Engagement Model",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

pwd = st.text_input("Enter access password", type="password")
if pwd != st.secrets["APP_PASSWORD"]:
    st.stop()

# Salesforce brand colors
SF_BLUE = "#0070D2"
SF_DARK = "#032D60"
SF_LIGHT = "#F3F7FF"

st.markdown(f"""
<style>
  [data-testid="stSidebar"] {{ background-color: {SF_DARK}; }}
  [data-testid="stSidebar"] * {{ color: white !important; }}
  .sf-header {{ background: linear-gradient(135deg, {SF_DARK} 0%, {SF_BLUE} 100%);
    padding: 2rem 2.5rem; border-radius: 12px; margin-bottom: 1.5rem; color: white; }}
  .sf-header h1 {{ color: white; margin: 0; font-size: 2rem; }}
  .sf-header p {{ color: #cce0ff; margin: 0.4rem 0 0; font-size: 1rem; }}
  .kpi-card {{ background: white; border-left: 5px solid {SF_BLUE};
    padding: 1rem 1.4rem; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }}
  .kpi-card h3 {{ margin: 0; font-size: 1.8rem; color: {SF_DARK}; }}
  .kpi-card p {{ margin: 0.2rem 0 0; color: #555; font-size: 0.85rem; }}
  .imperative-card {{ background: {SF_LIGHT}; border-radius: 10px;
    padding: 1.2rem 1.5rem; border-top: 4px solid {SF_BLUE}; height: 100%; color: #1a1a1a; }}
  .principle-tag {{ display:inline-block; background:{SF_BLUE}; color:white;
    padding:3px 10px; border-radius:20px; font-size:0.78rem; margin:2px; }}
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="sf-header">
  <h1>⚡ FDE France — Engagement Model & Intake Process</h1>
  <p>Working Document · July 2026 · Version 3.0 · Prepared by Pierre Couppey</p>
</div>
""", unsafe_allow_html=True)

st.markdown("### Navigate using the sidebar to explore each section of the framework.")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown('<div class="kpi-card"><h3>2–3×</h3><p>Over capacity — France FDE team</p></div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="kpi-card"><h3>13%</h3><p>AELA accounts consistently consuming</p></div>', unsafe_allow_html=True)
with col3:
    st.markdown('<div class="kpi-card"><h3>~$25.8M</h3><p>France AELA ACV (13/109 accounts)</p></div>', unsafe_allow_html=True)
with col4:
    st.markdown('<div class="kpi-card"><h3>12 weeks</h3><p>Standard time-boxed engagement</p></div>', unsafe_allow_html=True)

st.markdown("---")

st.markdown("## The Role of FDEs — Four Imperatives")
c1, c2, c3, c4 = st.columns(4)
imperatives = [
    ("🚀", "Adoption", "Unblock customer activation — from 'SKU provisioned' to 'agent live in production.' FDEs remove technical and organisational barriers at pace."),
    ("📈", "Consumption", "Drive AELA consumption to target. Only 13% of AELA accounts consistently use Agentforce. FDE engagement is the primary lever."),
    ("⚡", "Speed", "Time is the scarcest resource. FDEs operate on **12-week, time-boxed engagements** — not open-ended projects."),
    ("✖️", "Multiplier Effect", "Every engagement must leave the ecosystem stronger — SEs, Partners, ProServ, and the customer team. FDE success = FDE no longer needed."),
]
for col, (icon, title, desc) in zip([c1, c2, c3, c4], imperatives):
    with col:
        st.markdown(f'<div class="imperative-card"><h4>{icon} {title}</h4><p>{desc}</p></div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("## Five Questions, Five Answers")

data = {
    "Question": ["How do we qualify?", "How do we prioritize?", "How do we engage?", "How do we monitor?", "How do we rotate?"],
    "Answer": [
        "Simplified Intake process with SLA — pre-qualification by DS, OU Leader approval at S+1",
        "Readiness × Propensity to Consume matrix — scored by DS, reviewed by PL",
        "4-quadrant engagement matrix — pod size and duration driven by customer expertise × UC complexity",
        "Outcome monitoring — Adoption & Consumption KPIs, blockers tracked weekly, health dashboard per account",
        "Exit / Graduation plan from Day 1 — graduation by design, not by attrition",
    ],
}
import pandas as pd
df = pd.DataFrame(data)
st.dataframe(df, use_container_width=True, hide_index=True)

st.markdown("---")
st.markdown("**Key design principles:**")
for p in ["Time-boxed", "Portfolio rotation", "Clear entry & exit gates", "No staff augmentation", "Multiplier effect over heroics"]:
    st.markdown(f'<span class="principle-tag">{p}</span>', unsafe_allow_html=True)
