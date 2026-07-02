from auth import require_password
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

require_password()

st.set_page_config(page_title="4 · Monitor", page_icon="📊", layout="wide")

SF_BLUE = "#0070D2"; SF_DARK = "#032D60"
st.markdown(f"""<style>
  .stage-header{{background:linear-gradient(90deg,{SF_DARK},{SF_BLUE});color:white;
    padding:0.8rem 1.4rem;border-radius:8px;margin-bottom:1rem;}}
  .stage-header h3{{color:white;margin:0;}}
  .alert-red{{background:#ffebee;border-left:4px solid #c62828;padding:0.6rem 1rem;border-radius:5px;margin:4px 0;color:#1a1a1a;}}
  .alert-amber{{background:#fff8e1;border-left:4px solid #f9a825;padding:0.6rem 1rem;border-radius:5px;margin:4px 0;color:#1a1a1a;}}
</style>""", unsafe_allow_html=True)

st.markdown(f'<div class="stage-header"><h3>📊 Step 4 — How We Monitor: Outcome Monitoring</h3>'
            f'<p>Adoption & consumption health system — not a status update cadence</p></div>', unsafe_allow_html=True)

st.markdown("Monitoring is not a status update cadence — it is an **adoption & consumption health system**. Every active engagement has a live consumption target and a weekly pulse.")

st.markdown("### In-Engagement KPIs (per account)")
kpis = {
    "Signal": ["Weekly Active Agent Usage (AWU)", "Agent(s) in Production", "Blocker count (High / Medium / Low)", "Ecosystem readiness for handoff", "Customer team capability score"],
    "Frequency": ["Weekly", "Weekly", "Weekly", "Monthly", "End of engagement"],
    "Owner": ["DS", "DS", "DS", "PL", "DS + PL"],
    "Alert Threshold": ["< 80% of target 2 weeks in a row", "Not in prod by Week 4 → escalate", "Any High blocker open > 2 weeks", "Not on track → extend or exit decision", "< 3/5 → graduation blocked"],
}
st.dataframe(pd.DataFrame(kpis), use_container_width=True, hide_index=True)

st.markdown("---")
st.markdown("### Portfolio-Level Health Dashboard")
portfolio = {
    "Signal": ["% of accounts with defined exit date", "Average engagement duration", "% of accounts in (Monitor)", "Accounts without a continuity plan", "Pipeline accounts qualified but unserved"],
    "Target": ["100%", "≤ 12 weeks", "≥ 25%", "0", "Tracked weekly"],
    "Alert Threshold": ["< 100%", "16 weeks", "< 10%", "1", "3 accounts waiting > 4 weeks"],
}
st.dataframe(pd.DataFrame(portfolio), use_container_width=True, hide_index=True)

st.markdown("---")
st.markdown("### FR AELA Portfolio — Consumption Dashboard")
st.markdown("*France holds 13 of the 109 globally tracked AELA accounts (~$25.8M ACV) — the 3rd largest OU*")

accounts = [
    {"Account": "Bouygues Telecom", "AELA ACV": 5.58, "Risk": "Under pressure", "Quadrant": "Q2", "color": "#ff9800"},
    {"Account": "Engie", "AELA ACV": 4.70, "Risk": "Just starting", "Quadrant": "Q3", "color": "#ff9800"},
    {"Account": "Adecco", "AELA ACV": 4.40, "Risk": "Blocked (Voice bugs)", "Quadrant": "Q1", "color": "#f44336"},
    {"Account": "LVMH", "AELA ACV": 3.87, "Risk": "Onboarding", "Quadrant": "Q4", "color": "#9e9e9e"},
    {"Account": "Malakoff Humanis", "AELA ACV": 3.25, "Risk": "No FDE — pipeline", "Quadrant": "TBC", "color": "#f44336"},
    {"Account": "Decathlon", "AELA ACV": 2.08, "Risk": "Specialist assigned", "Quadrant": "Q3", "color": "#ffc107"},
    {"Account": "Criteo", "AELA ACV": 2.08, "Risk": "Ramp-down", "Quadrant": "Q3→Q4", "color": "#9e9e9e"},
    {"Account": "Edenred", "AELA ACV": 0.81, "Risk": "Monitor", "Quadrant": "Q4", "color": "#9e9e9e"},
]
df = pd.DataFrame(accounts)

fig = go.Figure(go.Bar(
    x=df["Account"], y=df["AELA ACV"],
    marker_color=df["color"],
    text=[f"${v}M" for v in df["AELA ACV"]],
    textposition="outside",
    hovertemplate="<b>%{x}</b><br>ACV: $%{y}M<extra></extra>",
))
fig.update_layout(
    title="AELA ACV by Account (FR Portfolio)",
    yaxis_title="AELA ACV ($M)",
    plot_bgcolor="white",
    height=380,
    margin=dict(t=50, b=40),
)
st.plotly_chart(fig, use_container_width=True)

st.dataframe(df[["Account", "AELA ACV", "Risk", "Quadrant"]], use_container_width=True, hide_index=True)

# Alert simulation
st.markdown("---")
st.markdown("### Health Alert Simulation")
st.markdown("Select an account to check its health signals:")
account_sel = st.selectbox("Account", [a["Account"] for a in accounts])
acct = next(a for a in accounts if a["Account"] == account_sel)

col1, col2, col3 = st.columns(3)
with col1:
    awu_pct = st.number_input("AWU % of target", 0, 200, 75)
    if awu_pct < 80:
        st.markdown(f'<div class="alert-red">⚠️ AWU at {awu_pct}% — below 80% threshold</div>', unsafe_allow_html=True)
    else:
        st.success(f"AWU at {awu_pct}% — on track")
with col2:
    in_prod = st.checkbox("Agent(s) in production?", value=False)
    week = st.number_input("Current week of engagement", 1, 16, 5)
    if not in_prod and week >= 4:
        st.markdown('<div class="alert-red">⚠️ Not in prod by Week 4 — escalate</div>', unsafe_allow_html=True)
    elif in_prod:
        st.success("Agent in production ✅")
with col3:
    high_blockers = st.number_input("High blockers open > 2 weeks", 0, 10, 0)
    if high_blockers > 0:
        st.markdown(f'<div class="alert-red">⚠️ {high_blockers} High blocker(s) open > 2 weeks</div>', unsafe_allow_html=True)
    else:
        st.success("No critical blockers")
