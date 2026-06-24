import streamlit as st
from main import ask, MODELS, PRICES

st.set_page_config(page_title="Multi-Model Comparison Tool", layout="wide", page_icon="✦")

# ── Global styles ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

* { font-family: 'Inter', sans-serif; }

/* ── Page background ── */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(145deg, #f5f0ff 0%, #eef6ff 45%, #eafff7 100%);
    min-height: 100vh;
}
[data-testid="stHeader"] { background: transparent; }

/* ── Hero banner ── */
.hero {
    background: linear-gradient(120deg, #c9b8f5 0%, #a8d8f0 55%, #a8f0d8 100%);
    border-radius: 20px;
    padding: 2.4rem 2.8rem 2rem;
    margin-bottom: 2rem;
    box-shadow: 0 4px 24px rgba(140,100,220,0.10);
}
.hero h1 {
    font-size: 2.2rem !important;
    font-weight: 700 !important;
    color: #12004a !important;
    margin: 0 0 0.3rem !important;
    letter-spacing: -0.8px;
}
.hero p {
    color: #1e0e52 !important;
    font-size: 1.02rem;
    margin: 0;
}

/* ── Step badges ── */
.step-row {
    display: flex;
    gap: 1.2rem;
    margin-bottom: 1.8rem;
    flex-wrap: wrap;
}
.step-card {
    flex: 1;
    min-width: 160px;
    background: rgba(255,255,255,0.75);
    border: 1.5px solid #e2d5f8;
    border-radius: 14px;
    padding: 1rem 1.1rem;
    backdrop-filter: blur(8px);
    box-shadow: 0 2px 10px rgba(140,100,220,0.06);
}
.step-num {
    display: inline-block;
    width: 26px; height: 26px;
    background: linear-gradient(135deg, #b39ddb, #90caf9);
    border-radius: 50%;
    color: white;
    font-size: 0.75rem;
    font-weight: 700;
    text-align: center;
    line-height: 26px;
    margin-bottom: 0.45rem;
}
.step-title  { font-weight: 600; font-size: 0.88rem; color: #12004a; margin-bottom: 0.15rem; }
.step-detail { font-size: 0.78rem; color: #3d3060; }

/* ── Section labels ── */
.section-label {
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: #4a2d9c;
    margin-bottom: 0.35rem;
}

/* ── Inputs ── */
textarea {
    background: rgba(255,255,255,0.85) !important;
    border: 1.5px solid #d4b8f0 !important;
    border-radius: 12px !important;
    font-size: 0.97rem !important;
    box-shadow: 0 2px 8px rgba(140,100,220,0.06) !important;
    transition: border-color 0.2s;
}
textarea:focus { border-color: #9575cd !important; }
[data-baseweb="select"] {
    background: rgba(255,255,255,0.85) !important;
    border-radius: 10px !important;
}

/* ── Model chips inside multiselect ── */
[data-baseweb="tag"] {
    background: linear-gradient(90deg, #e8d5ff, #d5eaff) !important;
    border-radius: 20px !important;
    color: #12004a !important;
    font-size: 0.78rem !important;
    font-weight: 600 !important;
}

/* ── Compare button ── */
[data-testid="stBaseButton-primary"] {
    background: linear-gradient(90deg, #b39ddb 0%, #90caf9 100%) !important;
    color: #1a0a4a !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    padding: 0.6rem 2.2rem !important;
    box-shadow: 0 4px 16px rgba(140,100,220,0.22) !important;
    transition: all 0.18s ease !important;
    width: 100%;
}
[data-testid="stBaseButton-primary"]:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 7px 20px rgba(140,100,220,0.3) !important;
}

/* ── Result cards ── */
.result-card {
    border-radius: 16px;
    padding: 1.4rem 1.5rem 1.2rem;
    border: 1.5px solid #e0d4f7;
    box-shadow: 0 4px 18px rgba(140,100,220,0.08);
    height: 100%;
    margin-bottom: 0.5rem;
}
.model-badge {
    display: inline-block;
    background: linear-gradient(90deg, #d8b8ff, #b8d8ff);
    border-radius: 20px;
    padding: 0.22rem 0.85rem;
    font-size: 0.78rem;
    font-weight: 700;
    color: #12004a;
    margin-bottom: 0.9rem;
    letter-spacing: 0.01em;
}
.provider-label {
    font-size: 0.68rem;
    color: #4a2d9c;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 0.1rem;
}
.answer-box {
    background: rgba(255,255,255,0.9);
    border-radius: 10px;
    padding: 0.9rem 1rem;
    font-size: 0.93rem;
    line-height: 1.65;
    color: #0d0020;
    min-height: 90px;
    margin-bottom: 1rem;
    border: 1px solid rgba(180,150,230,0.4);
}
.stats-row {
    display: flex;
    gap: 0.8rem;
}
.stat-pill {
    flex: 1;
    background: rgba(255,255,255,0.9);
    border: 1px solid #c8b0e8;
    border-radius: 10px;
    padding: 0.55rem 0.7rem;
    text-align: center;
}
.stat-label { font-size: 0.68rem; color: #4a2d9c; font-weight: 700; text-transform: uppercase; letter-spacing: 0.07em; }
.stat-value { font-size: 1.05rem; font-weight: 700; color: #12004a; }

/* ── Streamlit default text override ── */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stText"] { color: #0d0020 !important; }

/* ── Metrics ── */
[data-testid="stMetricLabel"] p { color: #4a2d9c !important; font-size: 0.75rem !important; font-weight: 600 !important; }
[data-testid="stMetricValue"]   { color: #12004a !important; font-weight: 700 !important; }

/* ── Alerts ── */
[data-testid="stAlert"] {
    border-radius: 12px !important;
    border-left: 4px solid #e6a817 !important;
    background: #fffbf0 !important;
    color: #3d2800 !important;
}
[data-testid="stAlert"] p { color: #3d2800 !important; }

/* ── Caption / footer ── */
[data-testid="stCaptionContainer"] p { color: #4a3070 !important; font-size: 0.75rem !important; }
hr { border-color: #c8b0e8 !important; }
</style>
""", unsafe_allow_html=True)


# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <h1>✦ Multi-Model Comparison Tool</h1>
  <p>Ask any question to multiple LLMs simultaneously — compare answers, speed, and cost side by side.</p>
</div>
""", unsafe_allow_html=True)

# ── How-to steps ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="step-row">
  <div class="step-card">
    <div class="step-num">1</div>
    <div class="step-title">Type your question</div>
    <div class="step-detail">Any question you'd ask a smart assistant.</div>
  </div>
  <div class="step-card">
    <div class="step-num">2</div>
    <div class="step-title">Pick your models</div>
    <div class="step-detail">Choose one or more LLMs from the list below.</div>
  </div>
  <div class="step-card">
    <div class="step-num">3</div>
    <div class="step-title">Hit Compare</div>
    <div class="step-detail">All selected models answer in parallel.</div>
  </div>
  <div class="step-card">
    <div class="step-num">4</div>
    <div class="step-title">Read the results</div>
    <div class="step-detail">Each card shows the answer, latency and cost.</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Data ──────────────────────────────────────────────────────────────────────
ALL_MODELS = MODELS + [
    "meta-llama/llama-3.1-8b-instruct",
    "google/gemma-3-12b-it",
]

CARD_COLORS = ["#f5f0ff", "#eef6ff", "#eafff7", "#fff8ee"]

DEFAULT_QUESTION = (
    "What is the difference between a process and a thread? Give a concise answer."
)

# ── Step 1 — Question ─────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Step 1 — Your question</div>', unsafe_allow_html=True)
question = st.text_area(
    label="question",
    value=DEFAULT_QUESTION,
    height=110,
    placeholder="e.g. Explain quantum entanglement in simple terms.",
    label_visibility="collapsed",
)

# ── Step 2 — Model picker ─────────────────────────────────────────────────────
st.markdown('<div class="section-label" style="margin-top:1.1rem;">Step 2 — Choose models</div>', unsafe_allow_html=True)
selected_models = st.multiselect(
    label="models",
    options=ALL_MODELS,
    default=ALL_MODELS,
    placeholder="Select at least one model…",
    label_visibility="collapsed",
)

st.write("")  # breathing room

# ── Step 3 — Run ─────────────────────────────────────────────────────────────
if "running" not in st.session_state:
    st.session_state.running = False

button_disabled = st.session_state.running or not question.strip() or not selected_models
_, btn_col, _ = st.columns([2, 3, 2])
with btn_col:
    run = st.button(
        "✦ Compare models" if not st.session_state.running else "⏳ Running…",
        type="primary",
        disabled=button_disabled,
    )

if not question.strip():
    st.warning("Please enter a question above to get started.")
elif not selected_models:
    st.warning("Select at least one model to compare.")

# ── Step 4 — Results ──────────────────────────────────────────────────────────
if run:
    st.session_state.running = True
    results = {}
    with st.spinner("Sending your question to all models — this may take a few seconds…"):
        for model in selected_models:
            try:
                results[model] = ask(question, model)
            except Exception as e:
                results[model] = e
    st.session_state.running = False

    st.divider()
    st.markdown('<div class="section-label" style="margin-bottom:1rem;">Step 4 — Results</div>', unsafe_allow_html=True)

    cols = st.columns(len(selected_models))
    for i, (col, model) in enumerate(zip(cols, selected_models)):
        result   = results[model]
        bg       = CARD_COLORS[i % len(CARD_COLORS)]
        provider = model.split("/")[0]
        name     = model.split("/")[-1]

        with col:
            if isinstance(result, Exception):
                st.markdown(f"""
                <div class="result-card" style="background:{bg};">
                  <div class="provider-label">{provider}</div>
                  <div class="model-badge">{name}</div>
                  <div class="answer-box" style="color:#c0392b;">
                    ⚠ {result}
                  </div>
                </div>""", unsafe_allow_html=True)
            else:
                answer, latency, in_tok, out_tok, cost = result
                safe_answer = answer.replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>")
                st.markdown(f"""
                <div class="result-card" style="background:{bg};">
                  <div class="provider-label">{provider}</div>
                  <div class="model-badge">{name}</div>
                  <div class="answer-box">{safe_answer}</div>
                  <div class="stats-row">
                    <div class="stat-pill">
                      <div class="stat-label">Latency</div>
                      <div class="stat-value">{latency:.2f}s</div>
                    </div>
                    <div class="stat-pill">
                      <div class="stat-label">Tokens in/out</div>
                      <div class="stat-value">{in_tok} / {out_tok}</div>
                    </div>
                    <div class="stat-pill">
                      <div class="stat-label">Cost</div>
                      <div class="stat-value">${cost:.5f}</div>
                    </div>
                  </div>
                </div>""", unsafe_allow_html=True)

    st.write("")
    st.caption("⚠ Prices are illustrative estimates based on published per-million-token rates and may not reflect actual billing.")
