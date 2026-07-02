from auth import require_password
import streamlit as st
import pandas as pd

require_password()

st.set_page_config(page_title="3 · Engage", page_icon="🤝", layout="wide")

SF_BLUE = "#0070D2"; SF_DARK = "#032D60"
st.markdown(f"""<style>
  .stage-header{{background:linear-gradient(90deg,{SF_DARK},{SF_BLUE});color:white;
    padding:0.8rem 1.4rem;border-radius:8px;margin-bottom:1rem;}}
  .stage-header h3{{color:white;margin:0;}}
  .q-card{{padding:1.1rem 1.3rem;border-radius:10px;height:100%;color:#1a1a1a;}}
  .q-card h2,.q-card h4,.q-card p,.q-card strong,.q-card em{{color:#1a1a1a;}}
  .q-lead{{background:#e8eaf6;border-top:4px solid #3949ab;}}
  .q-codeliver{{background:#e8f5e9;border-top:4px solid #2e7d32;}}
  .q-advise{{background:#fff8e1;border-top:4px solid #f9a825;}}
  .q-monitor{{background:#f3e5f5;border-top:4px solid #7b1fa2;}}
  /* selector cards */
  .sel-card{{padding:1rem 1.2rem;border-radius:10px;border:2px solid #ddd;
    cursor:pointer;color:#1a1a1a;transition:box-shadow .15s;}}
  .sel-card h4{{margin:0 0 0.3rem;font-size:1rem;}}
  .sel-card p{{margin:0;font-size:0.82rem;color:#444;}}
  div[data-testid="stButton"] button{{
    width:100%;text-align:left;padding:0.9rem 1.1rem;border-radius:10px;
    border:2px solid #ddd;background:white;color:#1a1a1a;
    font-size:0.9rem;line-height:1.4;white-space:normal;height:auto;}}
  div[data-testid="stButton"] button:hover{{border-color:{SF_BLUE};box-shadow:0 2px 8px rgba(0,112,210,0.2);}}
</style>""", unsafe_allow_html=True)

st.markdown(f'<div class="stage-header"><h3>🤝 Step 3 — How We Engage: The 4-Quadrant Matrix</h3>'
            f'<p>Pod size and duration driven by Customer Expertise × UC Complexity</p></div>', unsafe_allow_html=True)

st.markdown("""
The level of FDE involvement — pod size, duration, model — is determined by plotting the account on **two axes**:
- **Axis X — Customer Expertise Level:** Low (early adopter, limited AI/AF capability) → High (mature team, internal architects)
- **Axis Y — Use Case Complexity & Product Gap:** Low (standard AF deployment) → High (multi-modal, voice, complex orchestration, known gaps)
""")

st.markdown("### Select a quadrant to explore the engagement model")

if "engage_selected" not in st.session_state:
    st.session_state.engage_selected = "codeliver"

# ── Quadrant matrix (image 1 layout) + Pod grid (image 2 layout) ─────────────
# Layout: axis label col + matrix col | spacer | pod grid col
left, spacer, right = st.columns([5, 0.3, 5])

with left:
    st.markdown("**Engagement Model Matrix**")
    # Y-axis label + 2×2 grid side by side
    yax, matrix = st.columns([0.18, 5])
    with yax:
        st.markdown("""
        <div style="display:flex;align-items:center;justify-content:center;height:320px;">
          <div style="writing-mode:vertical-rl;transform:rotate(180deg);
            font-size:0.78rem;font-weight:600;color:white;letter-spacing:0.05em;">
            Level of Customer Expertise ▲
          </div>
        </div>""", unsafe_allow_html=True)
    with matrix:
        # Top row: Monitor (grey) | Co-deliver (blue)
        tr1, tr2 = st.columns(2)
        # Bottom row: Advise (light blue) | Lead (dark navy)
        br1, br2 = st.columns(2)

        quadrants = [
            ("monitor",   tr1, "#b0bec5", "#f5f5f5",  "#1a1a1a", "Monitor",     "for signals of technical blockers or readiness for graduation"),
            ("codeliver", tr2, "#0070D2", "#0070D2",  "white",   "Co-deliver",  "with the Customer, ProServ, or a Partner"),
            ("advise",    br1, "#90caf9", "#e3f2fd",  "#1a1a1a", "Advise",      "the Customer, putting hands on keyboard when it accelerates progress"),
            ("lead",      br2, "#032D60", "#032D60",  "white",   "Lead",        "Hyperfocus execution, partnering with ProServ or Partner when needed"),
        ]

        for key, col, border, bg, fg, title, desc in quadrants:
            is_sel = st.session_state.engage_selected == key
            outline = f"3px solid #FFB75D" if is_sel else f"2px solid {border}"
            with col:
                st.markdown(f"""
                <div style="background:{bg};border:{outline};border-radius:8px;
                  padding:1rem 1.1rem;min-height:140px;color:{fg};margin-bottom:4px;">
                  <div style="font-size:1.15rem;font-weight:700;margin-bottom:0.4rem;">{title}</div>
                  <div style="font-size:0.82rem;opacity:0.9;">{desc}</div>
                </div>""", unsafe_allow_html=True)
                if st.button(f"Select", key=f"btn_{key}"):
                    st.session_state.engage_selected = key
                    st.rerun()

        st.markdown("""
        <div style="text-align:center;font-size:0.78rem;font-weight:600;color:white;
          margin-top:4px;letter-spacing:0.04em;">
          Use Case Complexity / Product Gap ▶
        </div>""", unsafe_allow_html=True)

with right:
    st.markdown("**Pod Involvement**")
    # Top row: NO POD (light) | FULL POD (blue)
    pr1, pr2 = st.columns(2)
    # Bottom row: ½ POD (light) | FULL POD + SPECIALISTS (dark navy)
    pb1, pb2 = st.columns(2)

    pods = [
        ("monitor",   pr1, "#f0f0f0", "#1a1a1a", "NO POD",              "Light-touch DS (25%)\n4 weeks",           "Customer Success",  ""),
        ("codeliver", pr2, "#0070D2", "white",   "FULL POD",            "12 weeks",                                 "Partner + Customer", ""),
        ("advise",    pb1, "#e3f2fd", "#1a1a1a", "½ POD",               "6–8 weeks\nno renew\nDS (part-time) + 1 FDE", "ProServ / Partner", ""),
        ("lead",      pb2, "#032D60", "white",   "FULL POD + SPECIALISTS", "12 weeks + renew",                      "ProServ",           ""),
    ]

    for key, col, bg, fg, title, duration, handover, grad in pods:
        is_sel = st.session_state.engage_selected == key
        outline = f"3px solid #FFB75D" if is_sel else "2px solid transparent"
        dur_lines = duration.replace("\n", "<br>")
        with col:
            st.markdown(f"""
            <div style="background:{bg};border:{outline};border-radius:8px;
              padding:1rem 1.1rem;min-height:140px;color:{fg};margin-bottom:4px;">
              <div style="font-size:0.95rem;font-weight:700;margin-bottom:0.3rem;">{title}</div>
              <div style="font-size:1.1rem;font-weight:600;margin-bottom:0.4rem;">{dur_lines}</div>
              <div style="font-size:0.78rem;opacity:0.85;">Handover Partner:<br><strong>{handover}</strong></div>
            </div>""", unsafe_allow_html=True)

selected = st.session_state.engage_selected

q_data = {
    "lead": {
        "title": "LEAD", "emoji": "🏆",
        "subtitle": "High Complexity / Low Customer Expertise",
        "profile": "Customer is committed and motivated but lacks the internal capability to move without FDE leadership. Use case is complex or product-gap-heavy.",
        "pod": "Full pod (1 DS + 1–2 FDEs), sometimes + Specialist",
        "duration": "12 weeks standard, renewable once (or paid-pod)",
        "handover": "ProServ / Partner",
        "exit": "Customer team trained, agent in production at scale, path to Partner/ProServ for next UC",
        "examples": "LVMH",
        "bg": "#032D60", "fg": "white", "border": "#032D60",
    },
    "codeliver": {
        "title": "CO-DELIVER", "emoji": "🤝",
        "subtitle": "High Complexity / High Customer Expertise",
        "profile": "Sophisticated customer with a strong internal team AND frontier use cases (voice, multi-agent, complex orchestration). FDE brings product depth and feedback loop.",
        "pod": "Full pod (1 DS + 1-2 FDE)",
        "duration": "12 weeks, extendable for breakthrough use cases",
        "handover": "Partner / Customer internal + CSM",
        "exit": "Agent in steady-state consumption, customer team self-sufficient on expansion",
        "examples": "Bouygues Telecom ($5.58M AOV), L'Oréal ($45M AOV), Adecco (Voice + NGC)",
        "bg": "#0070D2", "fg": "white", "border": "#0070D2",
    },
    "advise": {
        "title": "ADVISE", "emoji": "💡",
        "subtitle": "Low Complexity / Low Customer Expertise",
        "profile": "Customer is at early-stage Agentforce adoption with standard use cases and limited internal capability. Risk of dilution if FDE is overcommitted here.",
        "pod": "Half pod (1 DS - 50%, FDE shared across 2 accounts) or FDE Specialist only",
        "duration": "6–8 weeks max",
        "handover": "Partner / light CSM",
        "exit": "Agent live in pilot, Partner/ProServ able to run independently, FDE disengages with ecosystem handoff",
        "examples": "Equans (standard use case, low readiness — plan graduation Q3), Engie (early-stage)",
        "bg": "#e3f2fd", "fg": "#1a1a1a", "border": "#90caf9",
    },
    "monitor": {
        "title": "MONITOR", "emoji": "👁️",
        "subtitle": "Low Complexity / High Customer Expertise",
        "profile": "Customer has strong internal capability and use cases are standard or well-understood. FDE role is advisory — strategic guidance, guardrails, product roadmap visibility.",
        "pod": "No dedicated pod — DS / Portfolio Leader touch",
        "duration": "Ongoing, light-touch",
        "handover": "CSM / Account Team only",
        "exit": "Steady-state consumption confirmed, Customer Success / Partner takes over",
        "examples": "Edenred, Criteo (ramp-down phase)",
        "bg": "#f5f5f5", "fg": "#1a1a1a", "border": "#b0bec5",
    },
}

st.markdown("---")
q = q_data[selected]
st.markdown(f"""
<div style="background:{q['bg']};border-left:6px solid {q['border']};border-radius:10px;
  padding:1.4rem 1.8rem;color:{q['fg']};">
  <div style="font-size:1.5rem;font-weight:700;margin-bottom:0.4rem;color:{q['fg']};">
    {q['emoji']} {q['title']}
  </div>
  <div style="font-size:1rem;font-weight:600;margin-bottom:1rem;opacity:0.85;color:{q['fg']};">
    {q['subtitle']}
  </div>
  <p style="margin:0.4rem 0;color:{q['fg']};"><strong style="color:{q['fg']};">Profile:</strong> {q['profile']}</p>
  <p style="margin:0.4rem 0;color:{q['fg']};"><strong style="color:{q['fg']};">Pod:</strong> {q['pod']}</p>
  <p style="margin:0.4rem 0;color:{q['fg']};"><strong style="color:{q['fg']};">Duration:</strong> {q['duration']}</p>
  <p style="margin:0.4rem 0;color:{q['fg']};"><strong style="color:{q['fg']};">Post-FDE handover:</strong> {q['handover']}</p>
  <p style="margin:0.4rem 0;color:{q['fg']};"><strong style="color:{q['fg']};">Exit trigger:</strong> {q['exit']}</p>
  <p style="margin:0.4rem 0;color:{q['fg']};"><strong style="color:{q['fg']};">FR examples:</strong> <em>{q['examples']}</em></p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("### Pod Sizing Summary")
pod = {
    "Quadrant": ["Lead", "Co-Deliver", "Advise", "Monitor"],
    "Model": ["Full pod + Specialist", "Full pod", "Half pod / Shared FDE", "No dedicated pod"],
    "Pod Composition": ["1 DS (100%) + 2 FDEs (+ Specialist)", "1 DS (75%) + 1-2 FDE", "1 DS (50%) + shared FDE or Specialist", "DS (25%) / Portfolio Leader touch"],
    "Duration": ["12 weeks", "12 weeks", "6–8 weeks", "Ongoing light-touch"],
    "Renewal": ["Once, with OU approval", "Once per cycle", "Exception only or via Paid", "N/A"],
}
st.dataframe(pd.DataFrame(pod), use_container_width=True, hide_index=True)

st.markdown("---")
st.markdown("### What FDEs Do (and Don't Do)")
c1, c2 = st.columns(2)
with c1:
    st.markdown("#### ✅ In Scope")
    for item in ["Agent design, configuration, prompt engineering", "Data Cloud setup for Agentforce use cases", "POC / POT to unblock delivery", "Technical barrier escalation to Product/Engineering", "Upskilling the ecosystem"]:
        st.markdown(f"✅ {item}")
with c2:
    st.markdown("#### ⛔ Out of Scope")
    for item in ["Core CRM implementation (non-Agentforce)", "ETL, data cleansing, API dev outside Agentforce", "Pre-sales POC for deal cycles (SE role)", "Day-to-day IT ops post-go-live", "Owning the client relationship or project management"]:
        st.markdown(f"⛔ {item}")
