from auth import require_password
import streamlit as st
import pandas as pd
from styles import inject_global_css, page_header, ctx_card

require_password()
st.set_page_config(page_title="2 · Prioritize", page_icon="🎯", layout="wide")
inject_global_css()

P = {"blue": "#0176D3", "blue_lt": "#1B9AF7", "navy": "#032D60",
     "surface": "#1A1D27", "surface2": "#22263A", "border": "#2E3350",
     "text": "#E8ECF4", "muted": "#8B92A8"}

page_header("🎯", "Step 2 — Prioritization Process (Readiness × PTC)",
            "Ensure FDE capacity is deployed only to accounts structurally ready to activate and genuinely committed to consuming")

# ── Main 3-column layout ──────────────────────────────────────────────────────
ctx_col, mat_col, out_col = st.columns([2, 3.5, 2.5])

with ctx_col:
    ctx_card([
        ("When", "D+7"),
        ("Who",  "Account team + Builders<br>(Strategist / Leader) + SE"),
        ("What", "<strong>Validate Priority (Why now?)</strong>"),
        ("How",  "Quadrant placement<br>(Readiness criteria vs. Propensity to consume)"),
        ("Why",  "Ensure FDE capacity is deployed only to accounts that are <strong>structurally ready</strong> and genuinely <strong>committed</strong> to consuming"),
    ])

with mat_col:
    st.markdown(f"""
<div style="font-size:0.82rem;color:{P['text']};margin-bottom:0.8rem;
            background:{P['surface2']};border:1px solid {P['border']};
            border-radius:10px;padding:0.9rem 1.1rem;">
  <div style="font-weight:700;color:#FFFFFF;margin-bottom:0.5rem;">Readiness dimensions</div>
  <ul style="margin:0;padding-left:1.2rem;line-height:2;">
    <li>💰 <strong>Business / OU Priority</strong> — AOV, AELA ACV, Big Bet alignment, Flagship / Customer story potential</li>
    <li>💡 <strong>UC Complexity &amp; Product Gap</strong> — standard vs. frontier, known blockers</li>
    <li>📈 <strong>Consumption Potential</strong> — targets set, consumption plan exists</li>
    <li>🏢 <strong>Overall Readiness</strong> — sponsor, internal team, data readiness</li>
    <li>🔄 <strong>Ecosystem Availability</strong> — Partner / ProServ continuity post-FDE</li>
  </ul>
</div>
""", unsafe_allow_html=True)

    yax, grid = st.columns([0.12, 5])
    with yax:
        st.markdown(f"""
<div style="display:flex;align-items:center;justify-content:center;height:280px;">
  <div style="writing-mode:vertical-rl;transform:rotate(180deg);
    font-size:0.75rem;font-weight:700;color:{P['muted']};letter-spacing:0.05em;">
    Readiness (0–8) ▲
  </div>
</div>""", unsafe_allow_html=True)

    with grid:
        st.markdown(f'<div style="font-size:0.72rem;color:{P["muted"]};font-weight:600;margin-bottom:4px;">8</div>', unsafe_allow_html=True)
        top1, top2 = st.columns(2)
        bot1, bot2 = st.columns(2)

        zones = [
            (top1, "A", "Defer",            f"{P['surface2']}",  P['text'],   P['border'],    "#8B92A8"),
            (top2, "B", "Priority Intake",  P['blue'],           "#FFFFFF",   P['blue'],      "#FFFFFF"),
            (bot1, "C", "Not Eligible",     f"{P['surface']}",   P['muted'],  P['border'],    "#8B92A8"),
            (bot2, "D", "Conditional Intake",P['navy'],          "#FFFFFF",   P['navy'],      "#FFFFFF"),
        ]
        for col, letter, name, bg, fg, border, lc in zones:
            col.markdown(f"""
<div style="background:{bg};border:1px solid {border};border-radius:8px;
  padding:1rem;text-align:center;min-height:110px;
  display:flex;flex-direction:column;justify-content:center;margin-bottom:4px;">
  <div style="font-size:1.6rem;font-weight:800;color:{fg};line-height:1;">{letter}</div>
  <div style="font-size:0.85rem;font-weight:600;color:{lc};margin-top:0.3rem;">{name}</div>
</div>""", unsafe_allow_html=True)

        st.markdown(f'<div style="font-size:0.72rem;color:{P["muted"]};font-weight:600;margin-top:2px;">0</div>', unsafe_allow_html=True)
        st.markdown(f"""
<div style="display:flex;justify-content:space-between;font-size:0.75rem;
  font-weight:700;color:{P['muted']};margin-top:4px;">
  <span>Low</span><span>Propensity to Consume ▶</span><span>High &gt;50K AWU</span>
</div>""", unsafe_allow_html=True)

with out_col:
    outcomes = [
        ("A", "🕐 Defer",            f"{P['surface2']}", P['muted'],  P['border'],
         "Consumption plan required first<br>Route to <strong>Consumption Lead / Success (Signature)</strong>"),
        ("B", "✅ Priority Intake",   P['blue'],          "#FFFFFF",   P['blue'],
         "<strong>FDE / Builders assignment confirmed</strong><br>Fast-track to Stage 3"),
        ("C", "⏸ Not Eligible",      f"{P['surface']}",  P['muted'],  P['border'],
         "Reassess next Quarter or Position ProServ <strong>(Agentforce Starter Packs)</strong>"),
        ("D", "🟡 Conditional",       P['navy'],          "#FFFFFF",   P['navy'],
         "<strong>Partner with ProServ to close Gap</strong><br>DS-led sprint first"),
    ]
    st.markdown('<div style="display:flex;flex-direction:column;gap:8px;margin-top:4.5rem;">', unsafe_allow_html=True)
    for letter, title, bg, fg, border, body in outcomes:
        st.markdown(f"""
<div style="background:{bg};border:1px solid {border};border-radius:8px;padding:0.9rem 1rem;">
  <div style="font-size:0.95rem;font-weight:700;color:{fg};margin-bottom:0.3rem;">{title}</div>
  <div style="font-size:0.8rem;color:{'rgba(255,255,255,0.75)' if fg == '#FFFFFF' else P['muted']};line-height:1.5;">{body}</div>
</div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── Interactive scoring ───────────────────────────────────────────────────────
st.markdown("---")
st.markdown("### Interactive Scoring — Where does your account land?")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Readiness Criteria (0–8)")
    r = {
        "Criterion": ["Licensing", "Executive Sponsorship", "Primary Use Case",
                      "Defined KPIs / ROI", "Organizational Readiness",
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

    ptc_high  = ptc_level in ["Medium", "High"]
    ready_high = readiness_score >= 5

    st.markdown("#### Result")
    if ready_high and ptc_high:
        st.markdown(f"""
<div style="background:{P['blue']};border-radius:8px;padding:1rem 1.2rem;color:white;">
  <strong>✅ ZONE B — Priority Intake</strong><br>
  <span style="font-size:0.85rem;opacity:0.9;">Assign FDE pod immediately. Fast-track to Stage 3.</span>
</div>""", unsafe_allow_html=True)
    elif ready_high and not ptc_high:
        st.markdown(f"""
<div style="background:{P['surface2']};border:1px solid {P['border']};border-radius:8px;padding:1rem 1.2rem;color:{P['text']};">
  <strong>🕐 ZONE A — Defer</strong><br>
  <span style="font-size:0.85rem;color:{P['muted']};">Consumption plan required first. Route to Consumption Lead / Success.</span>
</div>""", unsafe_allow_html=True)
    elif not ready_high and ptc_high:
        st.markdown(f"""
<div style="background:{P['navy']};border-radius:8px;padding:1rem 1.2rem;color:white;">
  <strong>🟡 ZONE D — Conditional Intake</strong><br>
  <span style="font-size:0.85rem;opacity:0.9;">DS-led readiness acceleration (2–4 weeks). No FDE pod until Readiness ≥ 5/8.</span>
</div>""", unsafe_allow_html=True)
    else:
        st.markdown(f"""
<div style="background:{P['surface']};border:1px solid {P['border']};border-radius:8px;padding:1rem 1.2rem;color:{P['muted']};">
  <strong>⏸ ZONE C — Not Eligible</strong><br>
  <span style="font-size:0.85rem;">Redirect to SE / pre-sales. Reassess next quarter.</span>
</div>""", unsafe_allow_html=True)

    st.markdown(f"""
<div class="alert-red" style="margin-top:1rem;">
  ⛔ <strong>Hard rule:</strong> No FDE pod assigned with Readiness &lt; 5/8 or Low PTC —
  regardless of AOV or business pressure.
</div>""", unsafe_allow_html=True)
