from auth import require_password
import streamlit as st
import pandas as pd
from styles import inject_global_css, page_header, ctx_card, badge

require_password()
st.set_page_config(page_title="1 · Qualify", page_icon="🔍", layout="wide")
inject_global_css()

page_header("🔍", "Step 1 — How We Qualify",
            "Pre-qualification layer upstream of the Global Agentforce FDE SOP")

st.markdown("""
The France OU intake process is a **pre-qualification layer** sitting upstream of the Global Agentforce FDE SOP.
All accounts entering the FR funnel must still follow the Global nomination and approval process via `#agentforce-fde-momentum-program-nominations`.
""")

# ── 4-Stage Funnel table ──────────────────────────────────────────────────────
st.markdown("## The 4-Stage Funnel")

P = {"bg": "#0F1117", "surface": "#1A1D27", "surface2": "#22263A",
     "border": "#2E3350", "blue": "#0176D3", "navy": "#032D60",
     "text": "#E8ECF4", "muted": "#8B92A8"}

stages_html = ""
cols_data = [
    ("1 — Interest",      "AEs, RVP, AVP",                                          "Initiate FDE intake",              "Slackbot Skills / Qualification Bot",                   "D",      "Acknowledgement within 48h"),
    ("2 — Pre-qualif.",   "Account team + Builders<br>(Strategist /Leader) + SE",   "H-L readiness review",             "Quadrant placement<br>(Readiness vs PTC)",              "D+7",    "Readiness × PTC score within S+1"),
    ("3.1 — Submission",  "OU Leader (Sales + FDE)",                                "Confirm submission",               "Quadrant placement + Customer expertise",               "D+7",    "OU Leader decision within S+1"),
    ("3.2 — Qualification","Strategist(s)",                                         "In-depth qualification",           "Slack channel / workflow + Consumption council",        "D+14",   "DS allocated for extended qualification"),
    ("4 — FDE Allocation","Builder Leader",                                         "FDE / builder allocation confirmed","Org62 pod assignment, case team, SOW, Capacity dashboard","On start date","Clean entry AND clean exit gates"),
]

for i, (stage, who, what, how, when, sla) in enumerate(cols_data):
    bg = P["surface2"] if i % 2 == 0 else P["surface"]
    stages_html += f"""
<tr style="background:{bg};">
  <td style="padding:10px 14px;font-weight:700;color:#E8ECF4;white-space:nowrap;">{stage}</td>
  <td style="padding:10px 14px;color:{P['muted']};font-size:0.83rem;">{who}</td>
  <td style="padding:10px 14px;color:#E8ECF4;font-size:0.83rem;font-weight:600;">{what}</td>
  <td style="padding:10px 14px;color:{P['muted']};font-size:0.83rem;">{how}</td>
  <td style="padding:10px 14px;text-align:center;font-size:0.83rem;color:#1B9AF7;font-weight:600;">{when}</td>
  <td style="padding:10px 14px;font-size:0.78rem;color:{P['muted']};font-style:italic;">{sla}</td>
</tr>"""

st.markdown(f"""
<div style="overflow-x:auto;border-radius:10px;border:1px solid {P['border']};margin-bottom:1.5rem;">
<table style="width:100%;border-collapse:collapse;font-family:inherit;">
<thead>
<tr style="background:{P['navy']};">
  <th style="padding:10px 14px;text-align:left;color:#A0C8FF;font-size:0.75rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;">Stage</th>
  <th style="padding:10px 14px;text-align:left;color:#A0C8FF;font-size:0.75rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;">Who</th>
  <th style="padding:10px 14px;text-align:left;color:#A0C8FF;font-size:0.75rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;">What</th>
  <th style="padding:10px 14px;text-align:left;color:#A0C8FF;font-size:0.75rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;">How</th>
  <th style="padding:10px 14px;text-align:center;color:#A0C8FF;font-size:0.75rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;">When</th>
  <th style="padding:10px 14px;text-align:left;color:#A0C8FF;font-size:0.75rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;">SLA</th>
</tr>
</thead>
<tbody>{stages_html}</tbody>
</table>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="alert-blue" style="margin-bottom:1.5rem;">
  <strong>NB:</strong> Expedite process / fast-track for Pre-Sales engagement (SLA &lt; 1 day)<br>
  <strong>NB2:</strong> Intake and validation workflow will be embedded within current governance and existing cadence
</div>
""", unsafe_allow_html=True)

# ── Stage details tabs ────────────────────────────────────────────────────────
st.markdown("---")
tab1, tab2, tab3, tab4 = st.tabs([
    "Stage 1 — Expression of Interest",
    "Stage 2 — Pre-Qualification",
    "Stage 3 — OU Approval",
    "Stage 4 — Pod Assignment",
])

with tab1:
    col_a, col_b = st.columns([1, 1])
    with col_a:
        ctx_card([
            ("Who submits", "Core AE, AFDC AE, Sales OU Leader"),
            ("Channel", "#fr-fde-intake <em>(to be created)</em>"),
            ("SLA", "Acknowledgement within 48h by Portfolio Leader"),
        ])
    with col_b:
        st.markdown("#### Minimum Entry Criteria")
        for c in [
            "Agentforce licenses provisioned (or in final signature stage)",
            "Executive sponsor identified (C-level or VP-level)",
            "At least 1 prioritized agent use case defined",
            "Implementation type confirmed (DIY / Partner / ProServ)",
        ]:
            st.markdown(f"""
<div style="display:flex;align-items:flex-start;gap:10px;padding:8px 0;
            border-bottom:1px solid #2E3350;">
  <span style="color:#4CAF7D;font-size:1rem;flex-shrink:0;">✓</span>
  <span style="font-size:0.85rem;color:#E8ECF4;">{c}</span>
</div>""", unsafe_allow_html=True)
        st.markdown(f"""
<div class="alert-amber" style="margin-top:0.8rem;">
  3 or more criteria not met → Route to Pre-Sales POC / Builder support or Success team
</div>""", unsafe_allow_html=True)

with tab2:
    col_a, col_b = st.columns([1, 1])
    with col_a:
        ctx_card([
            ("Who", "FDE Portfolio Leader + Qualifying DS"),
            ("What", "2–3 day qualification sprint"),
            ("SLA", "Readiness × PTC score + quadrant placement within 1 week (S+1) of Stage 1"),
        ])
    with col_b:
        st.markdown("#### Assessment Dimensions")
        dims = [
            ("💰", "Business / OU Priority",     "AOV, AELA ACV, Big Bet alignment"),
            ("💡", "UC Complexity & Product Gap", "Standard vs. frontier, known blockers"),
            ("📈", "Consumption Potential",       "Targets set, consumption plan exists"),
            ("🏢", "Overall Readiness",           "Executive sponsor, internal team, data readiness"),
            ("🔄", "Ecosystem Availability",      "Partner / ProServ continuity post-FDE"),
        ]
        for icon, dim, signal in dims:
            st.markdown(f"""
<div style="padding:7px 0;border-bottom:1px solid #2E3350;display:flex;gap:10px;align-items:flex-start;">
  <span style="font-size:1rem;flex-shrink:0;">{icon}</span>
  <div>
    <div style="font-size:0.85rem;font-weight:600;color:#E8ECF4;">{dim}</div>
    <div style="font-size:0.78rem;color:#8B92A8;">{signal}</div>
  </div>
</div>""", unsafe_allow_html=True)
    st.markdown(f'<div class="alert-green" style="margin-top:1rem;">✅ <strong>Output:</strong> Readiness × PTC zone + Quadrant placement</div>', unsafe_allow_html=True)

with tab3:
    col_a, col_b = st.columns([1, 1])
    with col_a:
        ctx_card([
            ("Who", "FR FDE OU Leader + Sales SVP (or delegate)"),
            ("What", "Submit via #agentforce-fde-momentum-program-nominations per Global SOP"),
            ("SLA", "OU Leader approval decision within S+1 of Stage 2 output"),
        ])
    with col_b:
        st.markdown("#### Stage 3 Checklist")
        for item in [
            "Attach FR pre-qualification output",
            "Indicate quadrant placement and recommended engagement model",
            "Confirm pod capacity availability",
            "DS allocated for extended qualification",
            "Deep-dive on pre-qualif",
            "Recommend Start date + engagement model",
        ]:
            st.markdown(f"""
<div style="display:flex;gap:10px;padding:7px 0;border-bottom:1px solid #2E3350;">
  <span style="color:#8B92A8;font-size:0.9rem;">☐</span>
  <span style="font-size:0.85rem;color:#E8ECF4;">{item}</span>
</div>""", unsafe_allow_html=True)

with tab4:
    col_a, col_b = st.columns([1, 1])
    with col_a:
        ctx_card([
            ("Who", "FDE Portfolio Leader"),
            ("What", "Assign pod, confirm SOW, set engagement start date and target exit date"),
        ])
    with col_b:
        for item in [
            "Pod assigned in Org62 (DS as Case Owner, FDEs as Case Team)",
            "Exit date set from Day 1 — no open-ended engagements",
            "Engagement model and KPIs confirmed in account Momentum channel",
        ]:
            st.markdown(f"""
<div style="display:flex;align-items:flex-start;gap:10px;padding:8px 0;border-bottom:1px solid #2E3350;">
  <span style="color:#4CAF7D;font-size:1rem;flex-shrink:0;">✓</span>
  <span style="font-size:0.85rem;color:#E8ECF4;">{item}</span>
</div>""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("### DS Bandwidth — The Hidden Constraint")
st.markdown("The DS is the **primary qualification engine**. Protecting 15–20% of DS time for pipeline pre-qualification is a structural requirement.")

bw_cols = st.columns(3)
bw_data = [
    ("~70–80%", "Current account delivery", "#0176D3"),
    ("~15–20%", "Pipeline qualification (Stage 2 pre-screening)", "#2E844A"),
    ("~5–10%",  "Internal / CoE / ecosystem upskilling", "#7526E3"),
]
for col, (pct, label, color) in zip(bw_cols, bw_data):
    col.markdown(f"""
<div class="card" style="border-top:3px solid {color};text-align:center;">
  <div style="font-size:2rem;font-weight:800;color:#FFFFFF;">{pct}</div>
  <div style="font-size:0.82rem;color:#8B92A8;margin-top:0.3rem;">{label}</div>
</div>""", unsafe_allow_html=True)

st.markdown(f"""
<div class="alert-amber" style="margin-top:1rem;">
  ⚠️ <strong>Key implication:</strong> A DS at 100% on a Q1 (Lead) account is unavailable for intake.
  Q1 accounts must never saturate the full DS capacity simultaneously.
</div>""", unsafe_allow_html=True)
