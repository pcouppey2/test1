from auth import require_password
import streamlit as st
import pandas as pd

require_password()

st.set_page_config(page_title="5 · Rotate", page_icon="🔄", layout="wide")

SF_BLUE = "#0070D2"; SF_DARK = "#032D60"
st.markdown(f"""<style>
  .stage-header{{background:linear-gradient(90deg,{SF_DARK},{SF_BLUE});color:white;
    padding:0.8rem 1.4rem;border-radius:8px;margin-bottom:1rem;}}
  .stage-header h3{{color:white;margin:0;}}
  .success-box{{background:#e8f5e9;border-left:5px solid #2e7d32;padding:0.8rem 1.2rem;border-radius:6px;margin:4px 0;color:#1a1a1a;}}
  .exit-box{{background:#ffebee;border-left:5px solid #c62828;padding:0.8rem 1.2rem;border-radius:6px;margin:4px 0;color:#1a1a1a;}}
  .process-step{{background:#f3f7ff;border:1px solid #90caf9;border-radius:8px;padding:0.8rem 1rem;text-align:center;color:#1a1a1a;}}
</style>""", unsafe_allow_html=True)

st.markdown(f'<div class="stage-header"><h3>🔄 Step 5 — How We Rotate: Exit & Graduation Plan</h3>'
            f'<p>FDE pods rotate 3–4 times per year — graduation by design, not by attrition</p></div>', unsafe_allow_html=True)

st.markdown("""
> **The FDE is successful when it is no longer needed.**
> The measure of success is customer self-sufficiency and consumption at scale — not FDE hours delivered.

FDE pods rotate **3–4 times per year** across the portfolio. No account holds a pod indefinitely.
This is not about pulling teams away mid-delivery — it is about designing engagements that are **inherently time-boxed**.
""")

st.markdown("---")
st.markdown("### Graduation Criteria (Successful Exit)")
st.markdown("*All of the following must be met before graduation is submitted:*")

criteria = [
    ("Consumption", "Agent(s) at or approaching steady-state consumption target (AWU on track)"),
    ("Deployment", "Prioritized UC(s) fully deployed to all desired channels"),
    ("Barriers", "All High/Medium barriers resolved; Low barriers on a clear path not dependent on FDE"),
    ("Self-sufficiency", "Customer team can sustain and expand independently (or via Partner/ProServ)"),
    ("Continuity plan", "Ongoing support structure confirmed before FDE exits"),
    ("Ecosystem handoff", "AE, CSM, Consumption Lead, ProServ, Partner fully briefed"),
    ("Scale Plan", "Roadmap of Use cases formalized and validated (esp. for AELA) — geographic scale-up (Roll-out plan)"),
    ("Long-term foundations", "Health monitoring / foundation for Organization and Governance, Change Management — Agentic Transformation"),
]

col1, col2 = st.columns(2)
for i, (name, desc) in enumerate(criteria):
    target = col1 if i % 2 == 0 else col2
    with target:
        st.markdown(f'<div class="success-box">✅ <strong>{name}</strong><br>{desc}</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("### Graduation Process Flow")
steps = ["DS submits in account Momentum channel", "FDE OU Leader reviews", "Sales OU Leader approves", "Customer Readout call", "Case closure"]
cols = st.columns(len(steps))
for col, step in zip(cols, steps):
    with col:
        st.markdown(f'<div class="process-step">➡️ {step}</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("### Early Exit Criteria")
st.markdown('<div class="exit-box">An engagement should be considered for early exit if any of the following apply:</div>', unsafe_allow_html=True)
for item in [
    "Customer consistently unresponsive or unavailable",
    "Operational / organizational unreadiness impossible to resolve within engagement",
    "Technical infrastructure not compatible with Agentforce requirements",
    "Unresolvable product gaps with no acceptable workaround on current roadmap",
    "Customer has de-prioritized Agentforce investment",
]:
    st.markdown(f'<div class="exit-box">🔴 {item}</div>', unsafe_allow_html=True)

st.markdown("**Early exit process:** DS submits Early Exit Request → FDE OU Leader reviews → Sales OU Leader approves → Customer Readout with recommendations → Case closure")

st.markdown("---")
st.markdown("### Graduation Signals by Quadrant")
grad = {
    "Quadrant": ["Lead", "Co-Deliver", "Advise", "Monitor"],
    "Key Graduation Signal": [
        "Customer team operating agent independently; next UC scoped by Partner",
        "Steady-state consumption confirmed; customer architects own expansion",
        "Agent live in pilot; Partner running independently",
        "Consumption stable; no FDE touch needed for 4+ weeks",
    ],
    "Transition To": [
        "Partner-led / ProServ",
        "Partner / Customer internal + CSM",
        "Partner / light CSM",
        "CSM / Account Team only",
    ],
}
st.dataframe(pd.DataFrame(grad), use_container_width=True, hide_index=True)

st.markdown("---")
st.markdown("### Re-engagement & Paid Pod Options")
col1, col2 = st.columns(2)
with col1:
    st.info("**Re-engagement:** Post-graduation, FDE can re-engage for a new 12-week cycle for a net-new complex UC. New nomination required (exceptional conditions).")
with col2:
    st.warning("**Paid Pod:** For accounts requesting FDE capacity beyond the standard complimentary scope, a paid pod model can be considered. To be defined with OU leadership (GTM / dedicated paid offer — positioning vs. ProServ).")
