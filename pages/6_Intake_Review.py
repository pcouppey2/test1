from auth import require_password
import streamlit as st
import pandas as pd

require_password()

st.set_page_config(page_title="Intake Review", page_icon="📋", layout="wide")

SF_BLUE = "#0070D2"; SF_DARK = "#032D60"
st.markdown(f"""<style>
  .stage-header{{background:linear-gradient(90deg,{SF_DARK},{SF_BLUE});color:white;
    padding:0.8rem 1.4rem;border-radius:8px;margin-bottom:1rem;}}
  .stage-header h3{{color:white;margin:0;}}
  .stage-header p{{color:#cce0ff;margin:0.2rem 0 0;font-size:0.85rem;}}
  .step-box{{background:#f3f7ff;border:2px solid {SF_BLUE};border-radius:10px;padding:1rem 1.2rem;color:#1a1a1a;}}
  .step-box h4{{color:{SF_DARK};margin:0 0 0.5rem;}}
  .result-approve{{background:#e8f5e9;border-left:5px solid #2e7d32;padding:1rem 1.2rem;border-radius:8px;color:#1a1a1a;}}
  .result-defer{{background:#fff8e1;border-left:5px solid #f9a825;padding:1rem 1.2rem;border-radius:8px;color:#1a1a1a;}}
  .result-reject{{background:#ffebee;border-left:5px solid #c62828;padding:1rem 1.2rem;border-radius:8px;color:#1a1a1a;}}
  .result-conditional{{background:#e3f2fd;border-left:5px solid #1565c0;padding:1rem 1.2rem;border-radius:8px;color:#1a1a1a;}}
</style>""", unsafe_allow_html=True)

st.markdown(f'<div class="stage-header"><h3>📋 Intake Review — Step-by-Step Qualification</h3>'
            f'<p>Walk through each stage of the FR FDE intake process for a new account</p></div>', unsafe_allow_html=True)

st.markdown("Use this tab to perform a structured intake review for any incoming account request. Complete each stage in order.")

# ── Stage 1 ──────────────────────────────────────────────────────────────────
with st.expander("Stage 1 — Expression of Interest", expanded=True):
    st.markdown('<div class="step-box"><h4>🔵 Stage 1 — Who: AE (Core or AFDC), RVP — SLA: 48h acknowledgement</h4></div>', unsafe_allow_html=True)
    st.markdown("")

    account_name = st.text_input("Account Name", placeholder="e.g. Malakoff Humanis")
    submitter = st.text_input("Submitted by (AE / RVP)", placeholder="e.g. Jean Dupont, RVP Grands Comptes")
    aov = st.number_input("Account AOV ($M)", min_value=0.0, step=0.1)
    aela_acv = st.number_input("AELA ACV ($M)", min_value=0.0, step=0.1)

    st.markdown("#### Minimum Entry Criteria")
    c1 = st.checkbox("Agentforce licenses provisioned (or in final signature stage)")
    c2 = st.checkbox("Executive sponsor identified (C-level or VP-level)")
    c3 = st.checkbox("At least 1 prioritized agent use case defined")
    c4 = st.checkbox("Implementation type confirmed (DIY / Partner / ProServ)")
    impl_type = st.selectbox("Implementation type", ["DIY", "Partner", "ProServ", "Hybrid"])

    criteria_met = sum([c1, c2, c3, c4])
    st.markdown(f"**Criteria met: {criteria_met}/4**")

    if criteria_met >= 3:
        st.success("Stage 1 passed — proceed to Stage 2 pre-qualification")
        s1_pass = True
    elif criteria_met == 2 and (not c2 or not c3):
        st.warning("Minor criteria not met (Sponsor / Use Case) — Reassess next Quarter")
        s1_pass = False
    else:
        st.error("3 or more criteria not met — Route to Pre-Sales POC / Builder support or Success team")
        s1_pass = False

# ── Stage 2 ──────────────────────────────────────────────────────────────────
with st.expander("Stage 2 — Readiness Scoring & PTC Assessment", expanded=False):
    st.markdown('<div class="step-box"><h4>🔵 Stage 2 — Who: PL + Qualifying DS — SLA: S+1 (1 week)</h4></div>', unsafe_allow_html=True)
    st.markdown("")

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
    st.metric("Readiness Score", f"{readiness}/8", delta=f"{'✅ Above threshold' if readiness >= 5 else '⚠️ Below threshold (need ≥5)'}")

    st.markdown("#### Propensity to Consume (PTC)")
    ptc = st.radio("PTC Level", ["🔴 Low — No consumption target, no usage trajectory", "🟡 Medium — Target defined, early sandbox usage", "🟢 High — AWU quantified (e.g. 22K/week), 2+ UCs, ROI articulated"])
    ptc_level = "Low" if "Low" in ptc else ("Medium" if "Medium" in ptc else "High")

    st.markdown("#### Use Case Details")
    uc_name = st.text_input("Primary Use Case", placeholder="e.g. Customer Service Agent")
    uc_complexity = st.select_slider("UC Complexity", options=["Low (standard AF)", "Medium", "High (multi-modal/voice/complex)"])
    customer_expertise = st.select_slider("Customer Expertise Level", options=["Low", "Medium", "High"])

    # Zone determination
    high_ready = readiness >= 5
    high_ptc = ptc_level in ["Medium", "High"]

    if high_ready and high_ptc:
        zone = "B"; zone_label = "Priority Intake"
        st.markdown('<div class="result-approve">🟩 <strong>ZONE B — Priority Intake</strong>: Assign FDE pod immediately. Fast-track to Stage 3.</div>', unsafe_allow_html=True)
    elif high_ready and not high_ptc:
        zone = "A"; zone_label = "Defer"
        st.markdown('<div class="result-defer">🟨 <strong>ZONE A — Defer</strong>: Consumption plan required first. Route to Sales / AE motion for AWU target & ROI model.</div>', unsafe_allow_html=True)
    elif not high_ready and high_ptc:
        zone = "D"; zone_label = "Conditional Intake"
        st.markdown('<div class="result-conditional">🟦 <strong>ZONE D — Conditional Intake</strong>: DS-led readiness acceleration (2–4 weeks). Do not assign FDE pod until Readiness ≥ 5/8.</div>', unsafe_allow_html=True)
    else:
        zone = "C"; zone_label = "Not Eligible"
        st.markdown('<div class="result-reject">🟥 <strong>ZONE C — Not Eligible</strong>: Redirect to SE / pre-sales motion. Re-assess next quarter.</div>', unsafe_allow_html=True)

    # Quadrant placement
    if uc_complexity == "High (multi-modal/voice/complex)" and customer_expertise in ["Low", "Medium"]:
        quadrant = "LEAD"
    elif uc_complexity == "High (multi-modal/voice/complex)" and customer_expertise == "High":
        quadrant = "CO-DELIVER"
    elif uc_complexity in ["Low (standard AF)", "Medium"] and customer_expertise == "High":
        quadrant = "MONITOR"
    else:
        quadrant = "ADVISE"
    st.info(f"**Recommended quadrant: {quadrant}**")

# ── Stage 3 ──────────────────────────────────────────────────────────────────
with st.expander("Stage 3 — OU Leader Approval & Global SOP Nomination", expanded=False):
    st.markdown('<div class="step-box"><h4>🔵 Stage 3 — Who: FR FDE OU Leader + Sales SVP — SLA: S+1 of Stage 2 output</h4></div>', unsafe_allow_html=True)
    st.markdown("")

    st.markdown("#### Stage 3.1 — Submission Checklist")
    s3_1 = st.checkbox("FR pre-qualification output attached")
    s3_2 = st.checkbox("Quadrant placement and recommended engagement model indicated")
    s3_3 = st.checkbox("Pod capacity availability confirmed")
    s3_4 = st.checkbox("DS allocated for extended qualification")

    st.markdown("#### Stage 3.2 — In-depth Qualification")
    s3_5 = st.checkbox("Deep-dive on pre-qualification completed")
    s3_6 = st.checkbox("Start date and engagement model recommended")
    s3_7 = st.checkbox("Submitted via #agentforce-fde-momentum-program-nominations")
    s3_8 = st.checkbox("Validation instance reviewed in Consumption Council")

    s3_score = sum([s3_1, s3_2, s3_3, s3_4, s3_5, s3_6, s3_7, s3_8])
    if s3_score == 8:
        st.success("Stage 3 complete — ready for FDE allocation")
    else:
        st.warning(f"Stage 3 in progress — {s3_score}/8 items complete")

# ── Stage 4 ──────────────────────────────────────────────────────────────────
with st.expander("Stage 4 — Portfolio Planning & Pod Assignment", expanded=False):
    st.markdown('<div class="step-box"><h4>🔵 Stage 4 — Who: FDE Portfolio Leader — Confirm pod, SOW, start & exit dates</h4></div>', unsafe_allow_html=True)
    st.markdown("")

    import datetime
    start_date = st.date_input("Engagement start date", value=datetime.date.today())
    engagement_model = st.selectbox("Engagement model", ["Lead", "Co-Deliver", "Advise", "Monitor"])

    duration_map = {"Lead": 12, "Co-Deliver": 12, "Advise": 6, "Monitor": 0}
    weeks = duration_map[engagement_model]
    if weeks > 0:
        exit_date = start_date + datetime.timedelta(weeks=weeks)
        st.info(f"**Target exit date:** {exit_date} ({weeks} weeks from start)")
    else:
        st.info("Monitor: ongoing light-touch — no fixed exit date")

    ds_name = st.text_input("DS assigned (Case Owner)", placeholder="e.g. Marie Martin")
    fde_names = st.text_input("FDE(s) assigned (Case Team)", placeholder="e.g. Alex B., Sophie D.")
    kpi_target = st.text_input("Consumption KPI target (AWU/week)", placeholder="e.g. 22,000 AWU/week")
    continuity = st.text_input("Post-FDE continuity plan (Partner / ProServ / CSM)", placeholder="e.g. Capgemini + CSM Jean P.")

    s4_complete = all([ds_name, kpi_target, continuity, (fde_names if engagement_model in ["Lead","Co-Deliver"] else True)])

    if s4_complete:
        st.success("Stage 4 complete — engagement ready to launch")

        st.markdown("---")
        st.markdown("### Intake Summary")
        if account_name:
            summary = {
                "Field": ["Account", "Submitter", "AOV", "AELA ACV", "Zone", "Quadrant", "Start Date", "Exit Date", "DS", "FDE(s)", "Impl. Type", "KPI Target", "Continuity"],
                "Value": [account_name, submitter, f"${aov}M", f"${aela_acv}M",
                          zone if 'zone' in dir() else "N/A",
                          quadrant if 'quadrant' in dir() else "N/A",
                          str(start_date), str(exit_date) if weeks > 0 else "Ongoing",
                          ds_name, fde_names, impl_type, kpi_target, continuity],
            }
            st.dataframe(pd.DataFrame(summary), use_container_width=True, hide_index=True)
    else:
        st.info("Complete all Stage 4 fields to finalize intake.")
