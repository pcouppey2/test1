from auth import require_password
import streamlit as st
import pandas as pd
import datetime
from styles import inject_global_css, page_header, ctx_card

require_password()
st.set_page_config(page_title="6 · Intake Review", page_icon="📋", layout="wide")
inject_global_css()

P = {"blue": "#0176D3", "navy": "#032D60", "surface": "#1A1D27",
     "surface2": "#22263A", "border": "#2E3350", "text": "#E8ECF4", "muted": "#8B92A8"}

page_header("📋", "Step 6 — Intake Review",
            "Walk through each stage of the FR FDE intake process for a new account")

st.markdown("Use this tab to perform a structured intake review for any incoming account request. Complete each stage in order.")

# ── Stage 1 ──────────────────────────────────────────────────────────────────
with st.expander("Stage 1 — Expression of Interest", expanded=True):
    ctx_card([
        ("Who",  "AE (Core or AFDC), RVP"),
        ("SLA",  "Acknowledgement within 48h"),
    ])
    st.markdown("")

    col1, col2 = st.columns(2)
    with col1:
        account_name = st.text_input("Account Name", placeholder="e.g. Malakoff Humanis")
        submitter    = st.text_input("Submitted by (AE / RVP)", placeholder="e.g. Jean Dupont, RVP Grands Comptes")
    with col2:
        aov      = st.number_input("Account AOV ($M)", min_value=0.0, step=0.1)
        impl_type = st.selectbox("Implementation type", ["DIY", "Partner", "ProServ", "Hybrid"])

    st.markdown("#### Minimum Entry Criteria")
    c1 = st.checkbox("Agentforce licenses provisioned (or in final signature stage)")
    c2 = st.checkbox("Executive sponsor identified (C-level or VP-level)")
    c3 = st.checkbox("At least 1 prioritized agent use case defined")
    c4 = st.checkbox("Implementation type confirmed (DIY / Partner / ProServ)")

    criteria_met = sum([c1, c2, c3, c4])
    st.markdown(f"**Criteria met: {criteria_met}/4**")

    if criteria_met >= 3:
        st.markdown(f'<div class="alert-green">✅ Stage 1 passed — proceed to Stage 2 pre-qualification</div>', unsafe_allow_html=True)
        s1_pass = True
    else:
        st.markdown(f'<div class="alert-red">⛔ {4 - criteria_met} criterion/criteria not met — Route to Pre-Sales POC / Builder support or Success team</div>', unsafe_allow_html=True)
        s1_pass = False

# ── Stage 2 ──────────────────────────────────────────────────────────────────
with st.expander("Stage 2 — Readiness Scoring & PTC Assessment", expanded=False):
    ctx_card([
        ("Who", "FDE Portfolio Leader + Qualifying DS"),
        ("SLA", "Readiness × PTC score + quadrant placement within S+1 of Stage 1"),
    ])
    st.markdown("")

    col1, col2 = st.columns([3, 2])
    with col1:
        st.markdown("#### Readiness Score (0–8) — one point per green signal")
        r1 = st.checkbox("Licensing: Agentforce provisioned or in final sig", key="r1")
        r2 = st.checkbox("Executive Sponsorship: C-level / VP sponsor identified and active", key="r2")
        r3 = st.checkbox("Primary Use Case: At least 1 agent UC defined and scoped", key="r3")
        r4 = st.checkbox("Defined KPIs / ROI: Success metrics agreed by customer", key="r4")
        r5 = st.checkbox("Organizational Readiness: Tech Owner + Product Owners named", key="r5")
        r6 = st.checkbox("Technical Readiness: Data Cloud in prod, Salesforce-native infra", key="r6")
        r7 = st.checkbox("Legal & Ethical Framework: No AI council blockers", key="r7")
        r8 = st.checkbox("Contractual Commitment: SOW signed or $0 courtesy SOW in place", key="r8")

    readiness = sum([r1, r2, r3, r4, r5, r6, r7, r8])
    threshold_delta = "✅ Above threshold" if readiness >= 5 else "⚠️ Below threshold (need ≥5)"

    with col2:
        st.metric("Readiness Score", f"{readiness}/8", delta=threshold_delta)
        st.markdown("#### Propensity to Consume (PTC)")
        ptc = st.radio("PTC Level", [
            "🔴 Low — No consumption target",
            "🟡 Medium — Target defined, early sandbox usage",
            "🟢 High — AWU quantified, 2+ UCs, ROI articulated",
        ])
        ptc_level = "Low" if "Low" in ptc else ("Medium" if "Medium" in ptc else "High")

        st.markdown("#### Use Case Details")
        uc_name       = st.text_input("Primary Use Case", placeholder="e.g. Customer Service Agent")
        uc_complexity = st.select_slider("UC Complexity", options=["Low (standard AF)", "Medium", "High (multi-modal/voice/complex)"])
        cust_expertise = st.select_slider("Customer Expertise Level", options=["Low", "Medium", "High"])

    high_ready = readiness >= 5
    high_ptc   = ptc_level in ["Medium", "High"]

    if high_ready and high_ptc:
        zone = "B"; zone_label = "Priority Intake"
        st.markdown('<div class="alert-green">🟩 <strong>ZONE B — Priority Intake:</strong> Assign FDE pod immediately. Fast-track to Stage 3.</div>', unsafe_allow_html=True)
    elif high_ready and not high_ptc:
        zone = "A"; zone_label = "Defer"
        st.markdown('<div class="alert-amber">🟨 <strong>ZONE A — Defer:</strong> Consumption plan required first. Route to Sales / AE motion for AWU target &amp; ROI model.</div>', unsafe_allow_html=True)
    elif not high_ready and high_ptc:
        zone = "D"; zone_label = "Conditional Intake"
        st.markdown('<div class="alert-blue">🟦 <strong>ZONE D — Conditional Intake:</strong> DS-led readiness acceleration (2–4 weeks). No FDE pod until Readiness ≥ 5/8.</div>', unsafe_allow_html=True)
    else:
        zone = "C"; zone_label = "Not Eligible"
        st.markdown('<div class="alert-red">🟥 <strong>ZONE C — Not Eligible:</strong> Redirect to SE / pre-sales motion. Re-assess next quarter.</div>', unsafe_allow_html=True)

    if uc_complexity == "High (multi-modal/voice/complex)" and cust_expertise in ["Low", "Medium"]:
        quadrant = "LEAD"
    elif uc_complexity == "High (multi-modal/voice/complex)" and cust_expertise == "High":
        quadrant = "CO-DELIVER"
    elif uc_complexity in ["Low (standard AF)", "Medium"] and cust_expertise == "High":
        quadrant = "MONITOR"
    else:
        quadrant = "ADVISE"

    st.markdown(f"""
<div style="background:{P['surface2']};border:1px solid {P['border']};border-radius:8px;
  padding:0.9rem 1.2rem;margin-top:0.8rem;">
  <span style="font-size:0.82rem;color:{P['muted']};font-weight:600;text-transform:uppercase;letter-spacing:0.06em;">Recommended Quadrant</span>
  <span style="font-size:1.1rem;font-weight:800;color:#FFFFFF;margin-left:0.8rem;">{quadrant}</span>
</div>""", unsafe_allow_html=True)

# ── Stage 3 ──────────────────────────────────────────────────────────────────
with st.expander("Stage 3 — OU Leader Approval & Global SOP Nomination", expanded=False):
    ctx_card([
        ("Who", "FR FDE OU Leader + Sales SVP (or delegate)"),
        ("SLA", "OU Leader decision within S+1 of Stage 2 output"),
        ("Channel", "#agentforce-fde-momentum-program-nominations"),
    ])
    st.markdown("")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### Stage 3.1 — Submission Checklist")
        s3_1 = st.checkbox("FR pre-qualification output attached")
        s3_2 = st.checkbox("Quadrant placement and recommended engagement model indicated")
        s3_3 = st.checkbox("Pod capacity availability confirmed")
        s3_4 = st.checkbox("DS allocated for extended qualification")

    with col2:
        st.markdown("#### Stage 3.2 — In-depth Qualification")
        s3_5 = st.checkbox("Deep-dive on pre-qualification completed")
        s3_6 = st.checkbox("Start date and engagement model recommended")
        s3_7 = st.checkbox("Submitted via #agentforce-fde-momentum-program-nominations")
        s3_8 = st.checkbox("Validation instance reviewed in Consumption Council")

    s3_score = sum([s3_1, s3_2, s3_3, s3_4, s3_5, s3_6, s3_7, s3_8])
    if s3_score == 8:
        st.markdown('<div class="alert-green">✅ Stage 3 complete — ready for FDE allocation</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="alert-amber">⏳ Stage 3 in progress — {s3_score}/8 items complete</div>', unsafe_allow_html=True)

# ── Stage 4 ──────────────────────────────────────────────────────────────────
with st.expander("Stage 4 — Portfolio Planning & Pod Assignment", expanded=False):
    ctx_card([
        ("Who",  "FDE Portfolio Leader"),
        ("What", "Assign pod, confirm SOW, set engagement start date and target exit date"),
    ])
    st.markdown("")

    col1, col2 = st.columns(2)
    with col1:
        start_date       = st.date_input("Engagement start date", value=datetime.date.today())
        engagement_model = st.selectbox("Engagement model", ["Lead", "Co-Deliver", "Advise", "Monitor"])
        ds_name          = st.text_input("DS assigned (Case Owner)", placeholder="e.g. Marie Martin")
        fde_names        = st.text_input("FDE(s) assigned (Case Team)", placeholder="e.g. Alex B., Sophie D.")

    with col2:
        kpi_target  = st.text_input("Consumption KPI target (AWU/week)", placeholder="e.g. 22,000 AWU/week")
        continuity  = st.text_input("Post-FDE continuity plan (Partner / ProServ / CSM)", placeholder="e.g. Capgemini + CSM Jean P.")

        duration_map = {"Lead": 12, "Co-Deliver": 12, "Advise": 6, "Monitor": 0}
        weeks = duration_map[engagement_model]
        if weeks > 0:
            exit_date = start_date + datetime.timedelta(weeks=weeks)
            st.markdown(f"""
<div style="background:{P['surface2']};border:1px solid {P['border']};border-radius:8px;padding:0.9rem 1.2rem;margin-top:0.5rem;">
  <div style="font-size:0.75rem;color:{P['muted']};font-weight:600;text-transform:uppercase;letter-spacing:0.06em;">Target Exit Date</div>
  <div style="font-size:1rem;font-weight:700;color:#FFFFFF;margin-top:2px;">{exit_date} <span style="color:{P['muted']};font-size:0.82rem;">({weeks} weeks from start)</span></div>
</div>""", unsafe_allow_html=True)
        else:
            exit_date = None
            st.markdown(f'<div class="alert-blue" style="margin-top:0.5rem;">Monitor: ongoing light-touch — no fixed exit date</div>', unsafe_allow_html=True)

    s4_complete = all([ds_name, kpi_target, continuity,
                       (fde_names if engagement_model in ["Lead", "Co-Deliver"] else True)])

    if s4_complete:
        st.markdown('<div class="alert-green" style="margin-top:1rem;">✅ Stage 4 complete — engagement ready to launch</div>', unsafe_allow_html=True)
        st.markdown("---")
        st.markdown("### Intake Summary")
        if account_name:
            summary = {
                "Field": ["Account", "Submitter", "AOV", "Zone", "Quadrant",
                          "Start Date", "Exit Date", "DS", "FDE(s)", "Impl. Type", "KPI Target", "Continuity"],
                "Value": [account_name, submitter, f"${aov}M",
                          f"{zone} — {zone_label}" if 'zone' in dir() else "N/A",
                          quadrant if 'quadrant' in dir() else "N/A",
                          str(start_date),
                          str(exit_date) if exit_date else "Ongoing",
                          ds_name, fde_names, impl_type, kpi_target, continuity],
            }
            st.dataframe(pd.DataFrame(summary), use_container_width=True, hide_index=True)
    else:
        st.markdown(f'<div style="color:{P["muted"]};font-size:0.85rem;margin-top:0.8rem;">Complete all Stage 4 fields to finalize intake.</div>', unsafe_allow_html=True)
