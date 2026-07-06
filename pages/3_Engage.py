from auth import require_password
import streamlit as st
import pandas as pd
from styles import inject_global_css, page_header

require_password()
st.set_page_config(page_title="3 · Engage", page_icon="🤝", layout="wide")
inject_global_css()

P = {"blue": "#0176D3", "navy": "#032D60", "surface": "#1A1D27",
     "surface2": "#22263A", "border": "#2E3350", "text": "#E8ECF4", "muted": "#8B92A8"}

page_header("🤝", "Step 3 — How We Engage: The 4-Quadrant Matrix",
            "Pod size and duration driven by Customer Expertise × UC Complexity")

st.markdown("""
The level of FDE involvement is determined by two axes:
- **X — Customer Expertise:** Low (early adopter) → High (mature team, internal architects)
- **Y — UC Complexity & Product Gap:** Low (standard AF) → High (multi-modal, voice, complex orchestration)
""")

st.markdown("### Select a quadrant to explore the engagement model")

if "engage_selected" not in st.session_state:
    st.session_state.engage_selected = "codeliver"

left, spacer, right = st.columns([5, 0.2, 5])

# Quadrant definitions: (key, border_color, bg, fg, title, desc)
QUADRANTS = [
    ("monitor",   "#4A5568", P["surface2"],  P["muted"],  "Monitor",    "for signals of technical blockers or readiness for graduation"),
    ("codeliver", P["blue"],  P["blue"],      "#FFFFFF",   "Co-deliver", "with the Customer, ProServ, or a Partner"),
    ("advise",    "#1B9AF7",  "#0D1B2E",      P["text"],   "Advise",     "the Customer, putting hands on keyboard when it accelerates"),
    ("lead",      P["navy"],  P["navy"],      "#FFFFFF",   "Lead",       "Hyperfocus execution, partnering with ProServ or Partner"),
]

PODS = [
    ("monitor",   P["surface2"], P["muted"],  "NO POD",                 "Light-touch DS (25%) · 4 weeks",         "Customer Success"),
    ("codeliver", P["blue"],     "#FFFFFF",   "FULL POD",               "12 weeks",                               "Partner + Customer"),
    ("advise",    "#0D1B2E",     P["text"],   "½ POD",                  "6–8 weeks · DS (50%) + shared FDE",      "ProServ / Partner"),
    ("lead",      P["navy"],     "#FFFFFF",   "FULL POD + SPECIALISTS", "12 weeks + renew",                       "ProServ"),
]

with left:
    st.markdown(f'<div style="font-size:0.8rem;font-weight:700;color:{P["muted"]};letter-spacing:0.06em;text-transform:uppercase;margin-bottom:0.6rem;">Engagement Model Matrix</div>', unsafe_allow_html=True)
    yax, matrix = st.columns([0.12, 5])
    with yax:
        st.markdown(f"""
<div style="display:flex;align-items:center;justify-content:center;height:300px;">
  <div style="writing-mode:vertical-rl;transform:rotate(180deg);
    font-size:0.72rem;font-weight:700;color:{P['muted']};letter-spacing:0.05em;">
    Level of Customer Expertise ▲
  </div>
</div>""", unsafe_allow_html=True)
    with matrix:
        tr1, tr2 = st.columns(2)
        br1, br2 = st.columns(2)
        for (key, border, bg, fg, title, desc), col in zip(QUADRANTS, [tr1, tr2, br1, br2]):
            is_sel = st.session_state.engage_selected == key
            ring = f"0 0 0 2px #FFB75D" if is_sel else "none"
            with col:
                st.markdown(f"""
<div style="background:{bg};border:1px solid {border};border-radius:10px;
  padding:1rem 1.1rem;min-height:130px;color:{fg};margin-bottom:6px;
  box-shadow:{ring};">
  <div style="font-size:1rem;font-weight:700;margin-bottom:0.35rem;">{title}</div>
  <div style="font-size:0.78rem;opacity:0.8;line-height:1.4;">{desc}</div>
</div>""", unsafe_allow_html=True)
                if st.button(f"Select {title}", key=f"btn_{key}", use_container_width=True):
                    st.session_state.engage_selected = key
                    st.rerun()
        st.markdown(f"""
<div style="text-align:center;font-size:0.75rem;font-weight:700;
  color:{P['muted']};margin-top:6px;letter-spacing:0.04em;">
  Use Case Complexity / Product Gap ▶
</div>""", unsafe_allow_html=True)

with right:
    st.markdown(f'<div style="font-size:0.8rem;font-weight:700;color:{P["muted"]};letter-spacing:0.06em;text-transform:uppercase;margin-bottom:0.6rem;">Pod Involvement</div>', unsafe_allow_html=True)
    pr1, pr2 = st.columns(2)
    pb1, pb2 = st.columns(2)
    for (key, bg, fg, title, duration, handover), col in zip(PODS, [pr1, pr2, pb1, pb2]):
        is_sel = st.session_state.engage_selected == key
        ring = f"0 0 0 2px #FFB75D" if is_sel else "none"
        with col:
            st.markdown(f"""
<div style="background:{bg};border:1px solid {P['border']};border-radius:10px;
  padding:1rem 1.1rem;min-height:130px;color:{fg};margin-bottom:6px;
  box-shadow:{ring};">
  <div style="font-size:0.85rem;font-weight:700;margin-bottom:0.3rem;">{title}</div>
  <div style="font-size:0.82rem;margin-bottom:0.4rem;opacity:0.9;">{duration}</div>
  <div style="font-size:0.75rem;opacity:0.7;">Handover: <strong>{handover}</strong></div>
</div>""", unsafe_allow_html=True)

# ── Selected quadrant detail ──────────────────────────────────────────────────
Q_DATA = {
    "lead": {
        "title": "LEAD", "emoji": "🏆",
        "subtitle": "High Complexity / Low Customer Expertise",
        "color": P["navy"], "fg": "#FFFFFF",
        "profile": "Customer is committed but lacks internal capability. Use case is complex or product-gap-heavy.",
        "pod": "Full pod (1 DS + 1–2 FDEs), sometimes + Specialist",
        "duration": "12 weeks standard, renewable once (or paid-pod)",
        "handover": "ProServ / Partner",
        "exit": "Customer team trained, agent in production at scale, path to Partner/ProServ for next UC",
        "examples": "LVMH",
    },
    "codeliver": {
        "title": "CO-DELIVER", "emoji": "🤝",
        "subtitle": "High Complexity / High Customer Expertise",
        "color": P["blue"], "fg": "#FFFFFF",
        "profile": "Sophisticated customer + frontier use cases. FDE brings product depth and feedback loop.",
        "pod": "Full pod (1 DS + 1–2 FDEs)",
        "duration": "12 weeks, extendable for breakthrough use cases",
        "handover": "Partner / Customer internal + CSM",
        "exit": "Agent in steady-state consumption, customer team self-sufficient on expansion",
        "examples": "Bouygues Telecom, L'Oréal, Adecco (Voice + NGC)",
    },
    "advise": {
        "title": "ADVISE", "emoji": "💡",
        "subtitle": "Low Complexity / Low Customer Expertise",
        "color": "#0D1B2E", "fg": P["text"],
        "profile": "Early-stage Agentforce adoption, standard use cases, limited internal capability.",
        "pod": "Half pod (1 DS 50%, FDE shared across 2 accounts) or FDE Specialist only",
        "duration": "6–8 weeks max",
        "handover": "Partner / light CSM",
        "exit": "Agent live in pilot, Partner/ProServ able to run independently",
        "examples": "Equans, Engie (early-stage)",
    },
    "monitor": {
        "title": "MONITOR", "emoji": "👁️",
        "subtitle": "Low Complexity / High Customer Expertise",
        "color": P["surface2"], "fg": P["text"],
        "profile": "Strong internal capability, standard use cases. FDE role is advisory.",
        "pod": "No dedicated pod — DS / Portfolio Leader touch",
        "duration": "Ongoing, light-touch",
        "handover": "CSM / Account Team only",
        "exit": "Steady-state consumption confirmed, Customer Success / Partner takes over",
        "examples": "Edenred, Criteo (ramp-down phase)",
    },
}

st.markdown("---")
q = Q_DATA[st.session_state.engage_selected]
fields = [
    ("Profile",            q["profile"]),
    ("Pod",                q["pod"]),
    ("Duration",           q["duration"]),
    ("Post-FDE handover",  q["handover"]),
    ("Exit trigger",       q["exit"]),
    ("FR examples",        f"<em>{q['examples']}</em>"),
]
fields_html = "".join(f"""
<div style="padding:8px 0;border-bottom:1px solid rgba(255,255,255,0.1);display:flex;gap:12px;">
  <div style="width:140px;flex-shrink:0;font-size:0.75rem;font-weight:700;
              letter-spacing:0.06em;text-transform:uppercase;color:rgba(255,255,255,0.5);
              padding-top:2px;">{k}</div>
  <div style="font-size:0.88rem;color:{q['fg']};line-height:1.5;">{v}</div>
</div>""" for k, v in fields)

st.markdown(f"""
<div style="background:{q['color']};border:1px solid {P['border']};border-radius:12px;
  padding:1.4rem 1.8rem;">
  <div style="font-size:1.4rem;font-weight:800;color:{q['fg']};margin-bottom:0.2rem;">
    {q['emoji']} {q['title']}
  </div>
  <div style="font-size:0.9rem;color:rgba(255,255,255,0.6);margin-bottom:1.2rem;">{q['subtitle']}</div>
  {fields_html}
</div>
""", unsafe_allow_html=True)

# ── Pod sizing table ──────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("### Pod Sizing Summary")
pod = {
    "Quadrant":       ["Lead",                  "Co-Deliver",           "Advise",                           "Monitor"],
    "Model":          ["Full pod + Specialist",  "Full pod",             "Half pod / Shared FDE",            "No dedicated pod"],
    "Pod Composition":["1 DS (100%) + 2 FDEs",  "1 DS (75%) + 1-2 FDE","1 DS (50%) + shared FDE/Specialist","DS (25%) / PL touch"],
    "Duration":       ["12 weeks",               "12 weeks",             "6–8 weeks",                        "Ongoing light-touch"],
    "Renewal":        ["Once, with OU approval", "Once per cycle",       "Exception only or via Paid",        "N/A"],
}
st.dataframe(pd.DataFrame(pod), use_container_width=True, hide_index=True)

# ── In/Out of scope ───────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("### What FDEs Do (and Don't Do)")
c1, c2 = st.columns(2)
with c1:
    st.markdown(f'<div style="font-size:0.85rem;font-weight:700;color:#4CAF7D;margin-bottom:0.5rem;">✅ In Scope</div>', unsafe_allow_html=True)
    for item in ["Agent design, configuration, prompt engineering",
                 "Data Cloud setup for Agentforce use cases",
                 "POC / POT to unblock delivery",
                 "Technical barrier escalation to Product/Engineering",
                 "Upskilling the ecosystem"]:
        st.markdown(f'<div style="padding:7px 0;border-bottom:1px solid {P["border"]};font-size:0.85rem;color:{P["text"]};">✅ {item}</div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div style="font-size:0.85rem;font-weight:700;color:#FF6B6B;margin-bottom:0.5rem;">⛔ Out of Scope</div>', unsafe_allow_html=True)
    for item in ["Core CRM implementation (non-Agentforce)",
                 "ETL, data cleansing, API dev outside Agentforce",
                 "Pre-sales POC for deal cycles (SE role)",
                 "Day-to-day IT ops post-go-live",
                 "Owning the client relationship or project management"]:
        st.markdown(f'<div style="padding:7px 0;border-bottom:1px solid {P["border"]};font-size:0.85rem;color:{P["text"]};">⛔ {item}</div>', unsafe_allow_html=True)
