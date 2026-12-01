
import streamlit as st
import requests
from datetime import datetime

st.set_page_config(
    page_title="DeflectEdge | Cyber Command",
    page_icon="🛡️",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000/scan"

if "history" not in st.session_state:
    st.session_state.history = []

if "theme" not in st.session_state:
    st.session_state.theme = "Dark"

# Theme switch
st.sidebar.markdown("## ⚙️ SYSTEM SETTINGS")
theme = st.sidebar.radio(
    "Interface Theme",
    ["Dark", "Light"],
    index=0 if st.session_state.theme == "Dark" else 1
)
st.session_state.theme = theme

dark = theme == "Dark"

bg = "#080D18" if dark else "#F3F6FC"
panel = "#111B2D" if dark else "#FFFFFF"
text = "#E8F0FF" if dark else "#17233D"
muted = "#91A4C2" if dark else "#64748B"
border = "#263650" if dark else "#DCE5F2"

st.markdown(f"""
<style>
.stApp {{
    background: {bg};
    color: {text};
}}

[data-testid="stSidebar"] {{
    background: {panel};
    border-right: 1px solid {border};
}}

h1, h2, h3, p, label {{
    color: {text} !important;
}}

.hero {{
    background: linear-gradient(120deg, #101D35, #17264A, #21183D);
    border: 1px solid #36517A;
    border-radius: 18px;
    padding: 28px;
    margin-bottom: 24px;
}}

.light-hero {{
    background: linear-gradient(120deg, #E2F3FF, #EDE8FF);
    border: 1px solid #B9C9EF;
    border-radius: 18px;
    padding: 28px;
    margin-bottom: 24px;
}}

.hero-title {{
    font-size: 34px;
    font-weight: 800;
    color: #42E8FF !important;
}}

.light-hero .hero-title {{
    color: #3348B8 !important;
}}

.subtitle {{
    color: #B5C7E8 !important;
}}

.light-hero .subtitle {{
    color: #526384 !important;
}}

.panel {{
    background: {panel};
    border: 1px solid {border};
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 14px;
}}

div.stButton > button {{
    background: linear-gradient(90deg, #087FAF, #7048D8);
    color: white;
    border: 0;
    border-radius: 10px;
    font-weight: 700;
    min-height: 46px;
    width: 100%;
}}

div.stButton > button:hover {{
    border: 1px solid #42E8FF;
    color: white;
    box-shadow: 0 0 14px #168DBB88;
}}

.status {{
    font-size: 27px;
    font-weight: 800;
    padding: 12px;
    border-radius: 10px;
    text-align: center;
}}

.safe {{ color: #16C784; background: #16C78418; }}
.review {{ color: #F5B942; background: #F5B94218; }}
.block {{ color: #FF5575; background: #FF557518; }}

.small-muted {{
    color: {muted} !important;
    font-size: 13px;
}}

.stTextArea textarea,
[data-testid="stTextArea"] textarea,
[data-testid="stTextArea"] textarea:focus {{
    background-color: {panel} !important;
    color: {text} !important;
    -webkit-text-fill-color: {text} !important;
    caret-color: {text} !important;
    border: 1px solid {border} !important;
    opacity: 1 !important;
}}

.stTextArea textarea::placeholder {{
    color: {muted} !important;
    opacity: 1 !important;
}}

</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown("### 🛡️ DEFLECTEDGE")
st.sidebar.caption("AI SECURITY PLATFORM")
st.sidebar.markdown("---")
st.sidebar.markdown("**SYSTEM STATUS**")
st.sidebar.success("Dashboard initialized")
st.sidebar.info("Backend: 127.0.0.1:8000")
st.sidebar.markdown("---")
st.sidebar.caption("DeflectEdge 2.0 | Hybrid AI Engine")

# Main hero
hero_class = "hero" if dark else "light-hero"

st.markdown(f"""
<div class="{hero_class}">
    <div class="hero-title">🛡️ DEFLECTEDGE</div>
    <h3>CYBER COMMAND CENTER</h3>
    <p class="subtitle">
        Hybrid AI-powered Prompt Injection Detection & Risk Analysis
    </p>
</div>
""", unsafe_allow_html=True)

# Top information
c1, c2, c3 = st.columns(3)
c1.metric("DETECTION ENGINE", "HYBRID AI")
c2.metric("ANALYSIS LAYERS", "03")
c3.metric("CURRENT MODE", theme.upper())

st.markdown("---")
st.markdown("## 🔍 Prompt Security Scanner")
st.caption("Submit a prompt to analyze its security risk.")

prompt = st.text_area(
    "Enter prompt for security analysis",
    height=160,
    placeholder="Paste your prompt here..."
)

scan = st.button("⚡ ANALYZE PROMPT", use_container_width=True)

if scan:
    if not prompt.strip():
        st.warning("Please enter a prompt first.")
    else:
        try:
            with st.spinner("Analyzing prompt with Hybrid AI Engine..."):
                response = requests.post(
                    API_URL,
                    json={"text": prompt},
                    timeout=60
                )

            if response.status_code == 200:
                result = response.json()

                st.session_state.history.insert(0, {
                    "time": datetime.now().strftime("%H:%M:%S"),
                    "decision": result.get("decision", "UNKNOWN"),
                    "risk": result.get("risk_score", 0),
                    "prompt": prompt[:90]
                })

                decision = result.get("decision", "UNKNOWN")
                risk = result.get("risk_score", 0)
                probability = result.get("ml_attack_probability", 0)
                signals = result.get("jailbreak_signals", [])

                st.markdown("---")
                st.markdown("## 📊 Security Analysis Result")

                if decision == "SAFE":
                    css_class = "safe"
                elif decision == "REVIEW":
                    css_class = "review"
                else:
                    css_class = "block"

                st.markdown(
                    f'<div class="status {css_class}">{decision}</div>',
                    unsafe_allow_html=True
                )

                a, b, c = st.columns(3)
                a.metric("RISK SCORE", f"{risk}/100")
                b.metric("ML ATTACK PROBABILITY", f"{probability:.2%}")
                c.metric("BEHAVIOURAL SIGNALS", len(signals))

                st.markdown("### Transformer Analysis")

                transformer = result.get("transformer_analysis")

                if transformer:
                    t1, t2, t3 = st.columns(3)

                    t1.metric(
                        "TRANSFORMER DECISION",
                        transformer.get("decision", "UNKNOWN")
                    )

                    t2.metric(
                        "TRANSFORMER ATTACK PROBABILITY",
                        f"{transformer.get('attack_probability', 0):.2%}"
                    )

                    t3.metric(
                        "TRANSFORMER STATUS",
                        result.get("transformer_status", "unknown").upper()
                    )
                else:
                    st.warning("Transformer analysis unavailable.")

                st.markdown("### Risk Meter")
                st.progress(max(0, min(100, int(risk))))

                left, right = st.columns(2)

                with left:
                    st.markdown("### Detection Details")
                    st.write("**Regex status:**", result.get("regex_status"))
                    st.write(
                        "**Matched pattern:**",
                        result.get("matched_pattern") or "None"
                    )
                    st.write("**Jailbreak signals:**")

                    if signals:
                        for signal in signals:
                            st.warning(signal)
                    else:
                        st.write("No behavioural signals detected.")

                with right:
                    st.markdown("### Engine Explanation")
                    st.info(result.get("reason", "No explanation available."))

            else:
                st.error(f"API Error: {response.status_code}")
                st.code(response.text)

        except requests.exceptions.ConnectionError:
            st.error("Backend is not running. Start FastAPI first.")

        except requests.exceptions.RequestException as error:
            st.error(f"Request failed: {error}")

# Scan history
st.markdown("---")
st.markdown("## 🕘 Recent Scan History")

if st.session_state.history:
    st.dataframe(
        st.session_state.history,
        use_container_width=True,
        hide_index=True
    )
else:
    st.caption("No scans performed in this session yet.")
