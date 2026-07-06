import streamlit as st
import pandas as pd
from auth import require_password
from styles import inject_global_css, page_header, kpi_row, badge

st.set_page_config(
    page_title="FDE France — Engagement Model",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

require_password()
inject_global_css()

page_header("⚡", "FDE France — Engagement Model",
            "Working Document · July 2026 · v3.0 · Pierre Couppey")

kpi_row([
    ("2–3×",    "Over capacity — France FDE team",        "red"),
    ("13%",     "AELA accounts consistently consuming",   "amber"),
    ("13 / 109","France AELA accounts — 3rd largest OU",  "blue"),
    ("12 wks",  "Standard time-boxed engagement",         "green"),
])

st.markdown("<br>", unsafe_allow_html=True)

# ── Four imperatives ────────────────────────────────────────────────────────
st.markdown("## The Role of FDEs — Four Imperatives")
imperatives = [
    ("🚀", "Adoption",         "#0176D3",
     "Unblock customer activation — from 'SKU provisioned' to 'agent live in production.' FDEs remove technical and organisational barriers at pace."),
    ("📈", "Consumption",      "#2E844A",
     "Drive AELA consumption to target. Only 13% of AELA accounts consistently use Agentforce. FDE engagement is the primary lever."),
    ("⚡", "Speed",            "#7526E3",
     "Time is the scarcest resource. FDEs operate on **12-week, time-boxed engagements** — not open-ended projects."),
    ("✖️", "Multiplier Effect","#0B827C",
     "Every engagement must leave the ecosystem stronger — SEs, Partners, ProServ, and the customer team. FDE success = FDE no longer needed."),
]
cols = st.columns(4)
for col, (icon, title, color, desc) in zip(cols, imperatives):
    col.markdown(f"""
<div class="card" style="border-top:3px solid {color};height:100%;">
  <div style="font-size:1.4rem;margin-bottom:0.5rem;">{icon}</div>
  <div style="font-size:1rem;font-weight:700;color:#FFFFFF;margin-bottom:0.5rem;">{title}</div>
  <div style="font-size:0.82rem;color:#8B92A8;line-height:1.6;">{desc}</div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ── Five questions ──────────────────────────────────────────────────────────
st.markdown("## Five Questions, Five Answers")

questions = [
    ("How do we qualify?",    "blue",   "Simplified Intake process with SLA — pre-qualification by DS, OU Leader approval at S+1"),
    ("How do we prioritize?", "purple", "Readiness × Propensity to Consume matrix — scored by DS, reviewed by PL"),
    ("How do we engage?",     "teal",   "4-quadrant engagement matrix — pod size and duration driven by customer expertise × UC complexity"),
    ("How do we monitor?",    "green",  "Outcome monitoring — Adoption & Consumption KPIs, blockers tracked weekly, health dashboard per account"),
    ("How do we rotate?",     "amber",  "Exit / Graduation plan from Day 1 — graduation by design, not by attrition"),
]
for q, kind, a in questions:
    st.markdown(f"""
<div class="card" style="margin-bottom:0.6rem;display:flex;align-items:flex-start;gap:1rem;">
  <div style="flex-shrink:0;margin-top:0.1rem;">{badge(q, kind)}</div>
  <div style="font-size:0.88rem;color:#E8ECF4;line-height:1.6;">{a}</div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ── Design principles ───────────────────────────────────────────────────────
st.markdown("**Key design principles:**")
principles = ["Time-boxed", "Portfolio rotation", "Clear entry & exit gates",
              "No staff augmentation", "Multiplier effect over heroics"]
pills = " ".join(badge(p, "blue") for p in principles)
st.markdown(f'<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:0.5rem;">{pills}</div>',
            unsafe_allow_html=True)
