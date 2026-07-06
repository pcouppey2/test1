from auth import require_password
import streamlit as st
import pandas as pd
from styles import inject_global_css, page_header

require_password()
st.set_page_config(page_title="5 · Rotate", page_icon="🔄", layout="wide")
inject_global_css()

P = {"blue": "#0176D3", "navy": "#032D60", "green": "#2E844A", "red": "#BA0517",
     "surface": "#1A1D27", "surface2": "#22263A", "border": "#2E3350",
     "text": "#E8ECF4", "muted": "#8B92A8"}

page_header("🔄", "Step 5 — How We Rotate: Exit & Graduation Plan",
            "FDE pods rotate 3–4 times per year — graduation by design, not by attrition")

st.markdown(f"""
<div class="card" style="border-left:4px solid {P['blue']};margin-bottom:1.5rem;">
  <div style="font-size:1rem;font-weight:700;color:#FFFFFF;margin-bottom:0.4rem;">
    "The FDE is successful when it is no longer needed."
  </div>
  <div style="font-size:0.85rem;color:{P['muted']};line-height:1.6;">
    The measure of success is customer self-sufficiency and consumption at scale — not FDE hours delivered.
    FDE pods rotate <strong>3–4 times per year</strong>. No account holds a pod indefinitely.
    Engagements are <strong>inherently time-boxed</strong> — this is by design.
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("### Graduation Criteria — All must be met")

criteria = [
    ("Consumption",        "Agent(s) at or approaching steady-state consumption target (AWU on track)"),
    ("Deployment",         "Prioritized UC(s) fully deployed to all desired channels"),
    ("Barriers",           "All High/Medium barriers resolved; Low barriers on a clear path not dependent on FDE"),
    ("Self-sufficiency",   "Customer team can sustain and expand independently (or via Partner/ProServ)"),
    ("Continuity plan",    "Ongoing support structure confirmed before FDE exits"),
    ("Ecosystem handoff",  "AE, CSM, Consumption Lead, ProServ, Partner fully briefed"),
    ("Scale Plan",         "Roadmap of Use cases formalized and validated (esp. for AELA) — geographic scale-up"),
    ("Long-term foundations","Health monitoring, Governance, Change Management — Agentic Transformation"),
]

col1, col2 = st.columns(2)
for i, (name, desc) in enumerate(criteria):
    target = col1 if i % 2 == 0 else col2
    with target:
        target.markdown(f"""
<div style="display:flex;gap:10px;align-items:flex-start;padding:9px 0;
            border-bottom:1px solid {P['border']};">
  <span style="color:#4CAF7D;font-size:1rem;flex-shrink:0;margin-top:1px;">✓</span>
  <div>
    <div style="font-size:0.85rem;font-weight:600;color:#FFFFFF;">{name}</div>
    <div style="font-size:0.78rem;color:{P['muted']};line-height:1.4;margin-top:2px;">{desc}</div>
  </div>
</div>""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("### Graduation Process Flow")
steps = [
    ("1", "DS submits",         "In account Momentum channel"),
    ("2", "FDE OU Leader",      "Reviews graduation request"),
    ("3", "Sales OU Leader",    "Approves graduation"),
    ("4", "Customer Readout",   "Final call with customer"),
    ("5", "Case closure",       "Org62 case closed"),
]
cols = st.columns(len(steps))
for col, (num, title, sub) in zip(cols, steps):
    col.markdown(f"""
<div style="background:{P['surface2']};border:1px solid {P['border']};border-radius:10px;
  padding:0.9rem 0.8rem;text-align:center;position:relative;">
  <div style="width:28px;height:28px;background:{P['blue']};border-radius:50%;
    display:flex;align-items:center;justify-content:center;margin:0 auto 0.5rem;
    font-size:0.85rem;font-weight:800;color:white;">{num}</div>
  <div style="font-size:0.85rem;font-weight:700;color:#FFFFFF;margin-bottom:3px;">{title}</div>
  <div style="font-size:0.72rem;color:{P['muted']};line-height:1.3;">{sub}</div>
</div>""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("### Early Exit Criteria")
st.markdown(f'<div class="alert-red" style="margin-bottom:0.8rem;">An engagement should be considered for early exit if any of the following apply:</div>', unsafe_allow_html=True)
for item in [
    "Customer consistently unresponsive or unavailable",
    "Operational / organizational unreadiness impossible to resolve within engagement",
    "Technical infrastructure not compatible with Agentforce requirements",
    "Unresolvable product gaps with no acceptable workaround on current roadmap",
    "Customer has de-prioritized Agentforce investment",
]:
    st.markdown(f"""
<div style="display:flex;gap:10px;padding:7px 0;border-bottom:1px solid {P['border']};">
  <span style="color:#FF6B6B;flex-shrink:0;">🔴</span>
  <span style="font-size:0.85rem;color:{P['text']};">{item}</span>
</div>""", unsafe_allow_html=True)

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
col1, col2 = st.columns(2)
with col1:
    st.markdown(f"""
<div class="alert-blue">
  <strong>Re-engagement:</strong> Post-graduation, FDE can re-engage for a new 12-week cycle
  for a net-new complex UC. New nomination required (exceptional conditions).
</div>""", unsafe_allow_html=True)
with col2:
    st.markdown(f"""
<div class="alert-amber">
  <strong>Paid Pod:</strong> For accounts requesting FDE capacity beyond the standard complimentary scope,
  a paid pod model can be considered. To be defined with OU leadership.
</div>""", unsafe_allow_html=True)
