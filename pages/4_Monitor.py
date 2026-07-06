from auth import require_password
import streamlit as st
import pandas as pd
from styles import inject_global_css, page_header

require_password()
st.set_page_config(page_title="4 · Monitor", page_icon="📊", layout="wide")
inject_global_css()

P = {"border": "#2E3350", "surface": "#1A1D27", "surface2": "#22263A",
     "text": "#E8ECF4", "muted": "#8B92A8"}

page_header("📊", "Step 4 — How We Monitor: Outcome Monitoring",
            "Adoption & consumption health system — not a status update cadence")

st.markdown("Monitoring is not a status update cadence — it is an **adoption & consumption health system**. Every active engagement has a live consumption target and a weekly pulse.")

# ── In-engagement KPIs ────────────────────────────────────────────────────────
st.markdown("### In-Engagement KPIs (per account)")
kpis = {
    "Signal":          ["Weekly Active Agent Usage (AWU)", "Agent(s) in Production", "Blocker count (High / Medium / Low)", "Ecosystem readiness for handoff", "Customer team capability score"],
    "Frequency":       ["Weekly", "Weekly", "Weekly", "Monthly", "End of engagement"],
    "Owner":           ["DS", "DS", "DS", "PL", "DS + PL"],
    "Alert Threshold": ["< 80% of target 2 weeks in a row", "Not in prod by Week 4 → escalate", "Any High blocker open > 2 weeks", "Not on track → extend or exit decision", "< 3/5 → graduation blocked"],
}
st.dataframe(pd.DataFrame(kpis), use_container_width=True, hide_index=True)

st.markdown("---")

# ── Portfolio health ──────────────────────────────────────────────────────────
st.markdown("### Portfolio-Level Health Dashboard")
portfolio = {
    "Signal":          ["% of accounts with defined exit date", "Average engagement duration", "% of accounts in Monitor", "Accounts without a continuity plan", "Pipeline accounts qualified but unserved"],
    "Target":          ["100%", "≤ 12 weeks", "≥ 25%", "0", "Tracked weekly"],
    "Alert Threshold": ["< 100%", "16 weeks", "< 10%", "1", "3 accounts waiting > 4 weeks"],
}
st.dataframe(pd.DataFrame(portfolio), use_container_width=True, hide_index=True)

# ── Health alert simulator ────────────────────────────────────────────────────
accounts = [
    {"Account": "Bouygues Telecom", "Risk": "Under pressure",     "Quadrant": "Q2"},
    {"Account": "Engie",            "Risk": "Just starting",      "Quadrant": "Q3"},
    {"Account": "Adecco",           "Risk": "Blocked (Voice)",    "Quadrant": "Q1"},
    {"Account": "LVMH",             "Risk": "Onboarding",         "Quadrant": "Q4"},
    {"Account": "Malakoff Humanis", "Risk": "No FDE — pipeline",  "Quadrant": "TBC"},
    {"Account": "Decathlon",        "Risk": "Specialist assigned", "Quadrant": "Q3"},
    {"Account": "Criteo",           "Risk": "Ramp-down",          "Quadrant": "Q3→Q4"},
    {"Account": "Edenred",          "Risk": "Monitor",            "Quadrant": "Q4"},
]

st.markdown("---")
st.markdown("### Health Alert Simulation")

account_sel = st.selectbox("Account", [a["Account"] for a in accounts])
acct = next(a for a in accounts if a["Account"] == account_sel)

col1, col2, col3 = st.columns(3)
with col1:
    awu_pct = st.number_input("AWU % of target", 0, 200, 75)
    if awu_pct < 80:
        st.markdown(f'<div class="alert-red">⚠️ AWU at {awu_pct}% — below 80% threshold</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="alert-green">✅ AWU at {awu_pct}% — on track</div>', unsafe_allow_html=True)

with col2:
    in_prod = st.checkbox("Agent(s) in production?", value=False)
    week    = st.number_input("Current week of engagement", 1, 16, 5)
    if not in_prod and week >= 4:
        st.markdown('<div class="alert-red">⚠️ Not in prod by Week 4 — escalate</div>', unsafe_allow_html=True)
    elif in_prod:
        st.markdown('<div class="alert-green">✅ Agent in production</div>', unsafe_allow_html=True)

with col3:
    high_blockers = st.number_input("High blockers open > 2 weeks", 0, 10, 0)
    if high_blockers > 0:
        st.markdown(f'<div class="alert-red">⚠️ {high_blockers} High blocker(s) open > 2 weeks</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="alert-green">✅ No critical blockers</div>', unsafe_allow_html=True)
