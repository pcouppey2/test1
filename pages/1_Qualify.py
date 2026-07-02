from auth import require_password
import streamlit as st
import pandas as pd

require_password()

st.set_page_config(page_title="1 · Qualify", page_icon="🔍", layout="wide")

SF_BLUE = "#0070D2"; SF_DARK = "#032D60"; SF_LIGHT = "#F3F7FF"
st.markdown(f"""<style>
  .stage-header{{background:linear-gradient(90deg,{SF_DARK},{SF_BLUE});color:white;
    padding:0.8rem 1.4rem;border-radius:8px;margin-bottom:1rem;}}
  .stage-header h3{{color:white;margin:0;}}
  .stage-header p{{color:#cce0ff;margin:0.2rem 0 0;font-size:0.85rem;}}
  .green-signal{{color:#2e7d32;font-weight:600;}}
  .warn{{background:#fff8e1;border-left:4px solid #f9a825;padding:0.7rem 1rem;border-radius:6px;color:#1a1a1a;}}
</style>""", unsafe_allow_html=True)

st.markdown(f'<div class="stage-header"><h3>🔍 Step 1 — How We Qualify: Simplified Intake Process</h3>'
            f'<p>Pre-qualification layer upstream of the Global Agentforce FDE SOP</p></div>', unsafe_allow_html=True)

st.markdown("""
The France OU intake process is a **pre-qualification layer** sitting upstream of the Global Agentforce FDE SOP.
All accounts entering the FR funnel must still follow the Global nomination and approval process via `#agentforce-fde-momentum-program-nominations`.
The FR layer ensures that only qualified, ready accounts reach Stage 3.
""")

# Funnel overview
st.markdown("### The 4-Stage Funnel")
stages = [
    {"stage": "1 — Interest", "who": "(AEs), RVP, AVP", "what": "Initiate FDE intake", "how": "Slackbot Skills / Qualification Bot", "timeline": "D", "sla": "Acknowledgement within 48h"},
    {"stage": "2 — Pre-qualif.", "who": "Account team + Builders (Strategist /Leader) + SE", "what": "H-L readiness review", "how": "Quadrant placement (Readiness vs PTC)", "timeline": "D+7", "sla": "Readiness × PTC score within S+1"},
    {"stage": "3.1 — Submission", "who": "OU Leader (Sales + FDE)", "what": "Confirm submission", "how": "Quadrant placement + Customer expertise", "timeline": "D+7", "sla": "OU Leader decision within S+1"},
    {"stage": "3.2 — Qualification", "who": "Strategist(s)", "what": "In-depth qualification", "how": "Slack channel / workflow + Consumption council", "timeline": "D+14", "sla": "DS allocated for extended qualification"},
    {"stage": "4 — FDE Allocation", "who": "Builder Leader", "what": "FDE / builder allocation confirmed", "how": "Org62 pod assignment, case team, SOW tracking, Capacity dashboard", "timeline": "Depending on start date", "sla": "Secure clean entry AND clean exit gates"},
]
df = pd.DataFrame(stages)
st.dataframe(df, use_container_width=True, hide_index=True)

st.info("**NB:** Expedite process / fast-track for Pre-Sales engagement (SLA < 1 day)  \n**NB2:** Intake and validation workflow will be embedded within current governance and existing cadence")

# Stage details
st.markdown("---")
tab1, tab2, tab3, tab4 = st.tabs(["Stage 1 — Expression of Interest", "Stage 2 — Pre-Qualification", "Stage 3 — OU Approval", "Stage 4 — Pod Assignment"])

with tab1:
    st.markdown("**Who submits:** Core AE, AFDC AE, Sales OU Leader")
    st.markdown("**Channel:** `#fr-fde-intake` *(to be created)*")
    st.markdown("**SLA:** Acknowledgement within 48h by Portfolio Leader")
    st.markdown("#### Minimum Entry Criteria")
    criteria = [
        ("Agentforce licenses provisioned (or in final signature stage)", True),
        ("Executive sponsor identified (C-level or VP-level)", True),
        ("At least 1 prioritized agent use case defined", True),
        ("Implementation type confirmed (DIY / Partner / ProServ)", True),
    ]
    for c, _ in criteria:
        st.markdown(f"✅ {c}")
    st.markdown('<div class="warn">3 or more criteria not met → Route to Pre-Sales POC / Builder support or Success team (if Signature)</div>', unsafe_allow_html=True)

with tab2:
    st.markdown("**Who:** FDE Portfolio Leader + Qualifying DS")
    st.markdown("**What:** 2–3 day qualification sprint")
    st.markdown("**SLA:** Readiness × PTC score + quadrant placement delivered within 1 week (S+1) of Stage 1 submission")
    st.markdown("#### Assessment Dimensions")
    dims = {
        "Dimension": ["Business / OU Priority", "UC Complexity & Product Gap", "Consumption Potential", "Overall Readiness", "Ecosystem Availability"],
        "Signal": ["AOV, AELA ACV, Big Bet alignment", "Standard vs. frontier, known blockers", "Targets set, consumption plan exists", "Executive sponsor, internal team, data readiness", "Partner / ProServ able to continue post-FDE"],
        "Weight": ["High", "High", "High", "High", "Medium"],
    }
    st.dataframe(pd.DataFrame(dims), use_container_width=True, hide_index=True)
    st.success("**Output:** Readiness × PTC zone + Quadrant placement")

with tab3:
    st.markdown("**Who:** FR FDE OU Leader + Sales SVP (or delegate)")
    st.markdown("**What:** Submit via `#agentforce-fde-momentum-program-nominations` per Global SOP")
    st.markdown("**SLA:** OU Leader approval decision within S+1 of Stage 2 output")
    st.markdown("#### Stage 3 Checklist")
    for item in ["Attach FR pre-qualification output", "Indicate quadrant placement and recommended engagement model", "Confirm pod capacity availability", "DS allocated for extended qualification", "Deep-dive on pre-qualif", "Recommend Start date + engagement model"]:
        st.markdown(f"☐ {item}")

with tab4:
    st.markdown("**Who:** FDE Portfolio Leader")
    st.markdown("**What:** Assign pod, confirm SOW, set engagement start date and **target exit date**")
    for item in ["Pod assigned in Org62 (DS as Case Owner, FDEs as Case Team)", "Exit date set from Day 1 — no open-ended engagements", "Engagement model and KPIs confirmed in account Momentum channel"]:
        st.markdown(f"✅ {item}")

st.markdown("---")
st.markdown("### DS Bandwidth — The Hidden Constraint")
st.markdown("The DS is the **primary qualification engine**. Protecting 15–20% of DS time for pipeline pre-qualification is a structural requirement.")
bw = {"DS Activity": ["Current account delivery (Q1/Q2 pod)", "Pipeline qualification (Stage 2 pre-screening)", "Internal / CoE / ecosystem upskilling"],
      "Target Allocation": ["~70–80%", "~15–20%", "~5–10%"]}
st.dataframe(pd.DataFrame(bw), use_container_width=True, hide_index=True)
st.warning("**Key implication:** A DS at 100% on a Q1 (Lead) account is unavailable for intake. Q1 accounts must never saturate the full DS capacity simultaneously.")
