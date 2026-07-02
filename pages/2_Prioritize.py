from auth import require_password
import streamlit as st
import pandas as pd

require_password()

st.set_page_config(page_title="2 · Prioritize", page_icon="🎯", layout="wide")

SF_BLUE = "#0070D2"; SF_DARK = "#032D60"; SF_LIGHT = "#dce9f7"

st.markdown(f"""<style>
  .stage-header{{background:linear-gradient(90deg,{SF_DARK},{SF_BLUE});color:white;
    padding:0.8rem 1.4rem;border-radius:8px;margin-bottom:1rem;}}
  .stage-header h3{{color:white;margin:0;}}
  .hard-rule{{background:#ffebee;border-left:5px solid #c62828;padding:0.8rem 1.2rem;
    border-radius:6px;font-weight:600;color:#1a1a1a;}}
  /* context column rows */
  .ctx-row{{margin-bottom:1.1rem;}}
  .ctx-label{{font-size:1rem;font-weight:700;color:{SF_DARK};margin-bottom:0.15rem;}}
  .ctx-value{{font-size:0.85rem;color:#1a1a1a;}}
  /* matrix cells */
  .zone-a{{background:#cfe2f3;border-radius:8px;padding:1rem;text-align:center;color:{SF_DARK};min-height:120px;display:flex;flex-direction:column;justify-content:center;}}
  .zone-b{{background:{SF_BLUE};border-radius:8px;padding:1rem;text-align:center;color:white;min-height:120px;display:flex;flex-direction:column;justify-content:center;}}
  .zone-c{{background:#f0f4f8;border-radius:8px;padding:1rem;text-align:center;color:#555;min-height:120px;display:flex;flex-direction:column;justify-content:center;}}
  .zone-d{{background:{SF_DARK};border-radius:8px;padding:1rem;text-align:center;color:white;min-height:120px;display:flex;flex-direction:column;justify-content:center;}}
  .zone-letter{{font-size:1.5rem;font-weight:800;margin-bottom:0.2rem;}}
  .zone-name{{font-size:0.95rem;font-weight:600;}}
  /* outcome cards */
  .out-a{{background:#f0f7ff;border:1px solid #b0d0f0;border-radius:8px;padding:0.9rem 1rem;color:#1a1a1a;min-height:110px;}}
  .out-b{{background:{SF_BLUE};border-radius:8px;padding:0.9rem 1rem;color:white;min-height:110px;}}
  .out-c{{background:#f0f4f8;border:1px solid #ccc;border-radius:8px;padding:0.9rem 1rem;color:#1a1a1a;min-height:110px;}}
  .out-d{{background:{SF_DARK};border-radius:8px;padding:0.9rem 1rem;color:white;min-height:110px;}}
  .out-title{{font-size:1.1rem;font-weight:700;margin-bottom:0.3rem;}}
  .out-body{{font-size:0.82rem;line-height:1.4;}}
  /* axis labels */
  .x-axis{{text-align:center;font-size:0.78rem;font-weight:700;color:{SF_DARK};margin-top:6px;}}
</style>""", unsafe_allow_html=True)

st.markdown(f'<div class="stage-header"><h3>🎯 Step 2 — Prioritization Process (Readiness × PTC)</h3>'
            f'<p>Ensure FDE capacity is deployed only to accounts that are structurally ready to activate and genuinely committed to consuming</p></div>',
            unsafe_allow_html=True)

# ── Main 3-column layout ─────────────────────────────────────────────────────
ctx_col, mat_col, out_col = st.columns([2, 3.5, 2.5])

# ── LEFT: context ─────────────────────────────────────────────────────────────
with ctx_col:
    st.markdown(f"""
    <div style="background:{SF_LIGHT};border-radius:10px;padding:1.2rem 1.4rem;height:100%;">
      <div class="ctx-row">
        <div class="ctx-label">When</div>
        <div class="ctx-value">D+7</div>
      </div>
      <div class="ctx-row">
        <div class="ctx-label">Who</div>
        <div class="ctx-value">Account team + Builders<br>(Strategist / Leader) + SE</div>
      </div>
      <div class="ctx-row">
        <div class="ctx-label">What</div>
        <div class="ctx-value"><strong>Validate Priority<br>(Why now?)</strong></div>
      </div>
      <div class="ctx-row">
        <div class="ctx-label">How</div>
        <div class="ctx-value">Quadrant placement<br>(Readiness criteria vs.<br>Propensity to consume)</div>
      </div>
      <div class="ctx-row">
        <div class="ctx-label">Why</div>
        <div class="ctx-value">Ensure FDE capacity is deployed only
        to accounts that are <strong>structurally ready to activate</strong>
        and genuinely <strong>committed</strong> to consuming</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

# ── CENTER: 2×2 matrix ────────────────────────────────────────────────────────
with mat_col:
    st.markdown(f"""
    <div style="font-size:0.8rem;color:{SF_DARK};margin-bottom:0.5rem;">
      <strong>Readiness dimensions:</strong>
      <ul style="margin:0.4rem 0 0 1rem;padding:0;line-height:1.8;">
        <li>💰 <strong>Business / OU Priority</strong> — AOV, AELA ACV, Big Bet alignment, Flagship / Customer story potential</li>
        <li>💡 <strong>UC Complexity &amp; Product Gap</strong> — standard vs. frontier, known blockers</li>
        <li>📈 <strong>Consumption Potential</strong> — targets set, consumption plan exists</li>
        <li>🏢 <strong>Overall Readiness</strong> — sponsor, internal team, data readiness</li>
        <li>🔄 <strong>Ecosystem Availability</strong> — Partner / ProServ continuity post-FDE</li>
      </ul>
    </div>
    """, unsafe_allow_html=True)

    # Y-axis label + grid
    yax, grid = st.columns([0.15, 5])
    with yax:
        st.markdown(f"""
        <div style="display:flex;align-items:center;justify-content:center;height:280px;">
          <div style="writing-mode:vertical-rl;transform:rotate(180deg);
            font-size:0.78rem;font-weight:700;color:{SF_DARK};letter-spacing:0.05em;">
            Readiness (0–8) ▲
          </div>
        </div>""", unsafe_allow_html=True)

    with grid:
        # Readiness scale hint
        st.markdown(f'<div style="text-align:left;font-size:0.75rem;color:{SF_DARK};font-weight:600;margin-bottom:2px;">8</div>', unsafe_allow_html=True)

        top1, top2 = st.columns(2)
        with top1:
            st.markdown('<div class="zone-a"><div class="zone-letter">A</div><div class="zone-name">Defer</div></div>', unsafe_allow_html=True)
        with top2:
            st.markdown('<div class="zone-b"><div class="zone-letter">B</div><div class="zone-name">Priority Intake</div></div>', unsafe_allow_html=True)

        # Mid threshold marker
        st.markdown(f'<div style="font-size:0.72rem;color:#888;text-align:left;margin:3px 0;">— — — — — — — — — — — — — — — — — — — — — —</div>', unsafe_allow_html=True)

        bot1, bot2 = st.columns(2)
        with bot1:
            st.markdown('<div class="zone-c"><div class="zone-letter">C</div><div class="zone-name">Not Eligible</div></div>', unsafe_allow_html=True)
        with bot2:
            st.markdown('<div class="zone-d"><div class="zone-letter">D</div><div class="zone-name">Conditional Intake</div></div>', unsafe_allow_html=True)

        st.markdown(f'<div style="text-align:left;font-size:0.75rem;color:{SF_DARK};font-weight:600;margin-top:2px;">0</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div style="display:flex;justify-content:space-between;font-size:0.78rem;
          font-weight:700;color:{SF_DARK};margin-top:4px;">
          <span>Low</span>
          <span>Propensity to Consume ▶</span>
          <span>High &gt;50K AWU</span>
        </div>""", unsafe_allow_html=True)

# ── RIGHT: outcome cards ──────────────────────────────────────────────────────
with out_col:
    st.markdown(f"""
    <div style="display:flex;flex-direction:column;gap:10px;margin-top:1.6rem;">

      <div class="out-a">
        <div class="out-title">🕐 A</div>
        <div class="out-body"><em>Consumption plan required first</em><br><br>
        Route to <strong>Consumption Lead / Success (Signature)</strong></div>
      </div>

      <div class="out-b">
        <div class="out-title">✅ B</div>
        <div class="out-body"><strong>FDE / Builders assignment confirmed</strong></div>
      </div>

      <div class="out-c">
        <div class="out-title">🕐 C</div>
        <div class="out-body">Reassess next Quarter or Position ProServ<br>
        <strong>(Agentforce Starter Packs)</strong></div>
      </div>

      <div class="out-d">
        <div class="out-title">🟡 D</div>
        <div class="out-body"><strong>Partner with ProServ<br>to close Gap</strong></div>
      </div>

    </div>
    """, unsafe_allow_html=True)

# ── Interactive scoring section ───────────────────────────────────────────────
st.markdown("---")
st.markdown("### Interactive Scoring — Where does your account land?")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Readiness Score (0–8)")
    st.markdown("*One point per green signal — assessed by qualifying DS at Stage 2*")
    r = {
        "Criterion": ["Licensing", "Executive Sponsorship", "Primary Use Case Identified",
                      "Defined KPIs / ROI Metrics", "Organizational Readiness",
                      "Technical Readiness", "Legal & Ethical Framework", "Contractual Commitment"],
        "Green Signal": [
            "Agentforce provisioned or in final sig",
            "C-level / VP sponsor identified and active",
            "At least 1 agent UC defined and scoped",
            "Success metrics agreed by customer",
            "Tech Owner + Product Owners named",
            "Data Cloud in prod, Salesforce-native infra",
            "No AI council blockers",
            "SOW signed or $0 courtesy SOW in place",
        ],
    }
    st.dataframe(pd.DataFrame(r), use_container_width=True, hide_index=True)

with col2:
    st.markdown("#### Score your account")
    readiness_score = st.slider("Readiness Score", 0, 8, 5)
    ptc_level = st.select_slider("Propensity to Consume", options=["Low", "Medium", "High"], value="Medium")

    ptc_high = ptc_level in ["Medium", "High"]
    ready_high = readiness_score >= 5

    st.markdown("#### Result")
    if ready_high and ptc_high:
        st.markdown(f"""<div class="out-b" style="background:{SF_BLUE};border-radius:8px;
          padding:1rem 1.2rem;color:white;">
          <strong>✅ ZONE B — Priority Intake</strong><br>
          Assign FDE pod immediately. Fast-track to Stage 3.</div>""", unsafe_allow_html=True)
    elif ready_high and not ptc_high:
        st.markdown(f"""<div style="background:#cfe2f3;border-radius:8px;
          padding:1rem 1.2rem;color:{SF_DARK};">
          <strong>🕐 ZONE A — Defer</strong><br>
          Consumption plan required first. Route to Consumption Lead / Success.</div>""", unsafe_allow_html=True)
    elif not ready_high and ptc_high:
        st.markdown(f"""<div style="background:{SF_DARK};border-radius:8px;
          padding:1rem 1.2rem;color:white;">
          <strong>🟡 ZONE D — Conditional Intake</strong><br>
          DS-led readiness acceleration (2–4 weeks). Partner with ProServ to close gap. Do not assign FDE pod until Readiness ≥ 5/8.</div>""", unsafe_allow_html=True)
    else:
        st.markdown(f"""<div style="background:#f0f4f8;border:1px solid #ccc;border-radius:8px;
          padding:1rem 1.2rem;color:#555;">
          <strong>🕐 ZONE C — Not Eligible</strong><br>
          Redirect to SE / pre-sales motion. Reassess next quarter or position ProServ (Agentforce Starter Packs).</div>""", unsafe_allow_html=True)

    st.markdown(f"""
    <div class="hard-rule" style="margin-top:1rem;">
      ⛔ Hard rule: No FDE pod assigned with Readiness &lt; 5/8 or Low PTC —
      regardless of AOV or business pressure.
    </div>""", unsafe_allow_html=True)
