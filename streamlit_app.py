from __future__ import annotations

import streamlit as st

from water_results import DEMO_SAMPLE, parse_reading


st.set_page_config(
    page_title="Water Photo Analyzer",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      :root { --ink:#173c3b; --muted:#637a75; --teal:#1b7068; --mint:#e9f3ed; --line:#dce7e1; }
      [data-testid="stAppViewContainer"] { background:#f6f8f5; color:var(--ink); }
      [data-testid="stHeader"] { background:transparent; }
      .block-container { max-width:1120px; padding-top:2rem; padding-bottom:4rem; }
      [data-testid="stSidebar"] { background:#edf3ee; border-right:1px solid var(--line); }
      [data-testid="stSidebar"] .block-container { padding-top:1.4rem; }
      h1,h2,h3 { color:var(--ink); letter-spacing:-.035em; }
      p,li { color:#385653; }
      [data-testid="stCaptionContainer"] p { color:var(--muted); }
      div.stButton > button { border-radius:999px; min-height:2.8rem; padding:0 1.15rem; font-weight:650; border:1px solid #c6d9d1; color:var(--ink); background:white; }
      div.stButton > button[kind="primary"] { background:var(--teal); border-color:var(--teal); color:white; }
      div.stButton > button:hover { border-color:var(--teal); color:var(--teal); }
      div.stButton > button[kind="primary"]:hover { color:white; background:#145a54; }
      div[data-testid="stVerticalBlockBorderWrapper"] { border-color:var(--line); border-radius:18px; background:rgba(255,255,255,.78); }
      div[data-testid="stAlert"] { border-radius:14px; }
      .eyebrow { font-size:.76rem; text-transform:uppercase; letter-spacing:.14em; color:#57766f; font-weight:750; }
      .hero-title { font-size:clamp(2.5rem,5.2vw,4.2rem); line-height:1.03; letter-spacing:-.06em; color:#153a38; font-weight:760; margin:.65rem 0 1rem; }
      .hero-copy { font-size:1.14rem; line-height:1.65; color:#48645f; max-width:38rem; }
      .hero-art { background:linear-gradient(145deg,#173f3c,#27665b); border-radius:24px; padding:1.6rem; min-height:300px; color:#f5fbf6; position:relative; overflow:hidden; }
      .hero-art .art-kicker { color:#bfd7c8; text-transform:uppercase; letter-spacing:.14em; font-size:.73rem; font-weight:700; }
      .hero-art .art-title { font-size:1.65rem; line-height:1.18; font-weight:700; margin-top:1rem; max-width:17rem; color:white; }
      .hero-art .art-bottom { position:absolute; left:1.6rem; bottom:1.5rem; color:#d2e4d9; font-size:.9rem; }
      .drop { position:absolute; width:160px; height:210px; right:28px; top:45px; border-radius:58% 42% 58% 42% / 66% 54% 46% 34%; transform:rotate(35deg); background:linear-gradient(145deg,#b4d4bb,#78ad95 60%,#55947f); box-shadow:inset -18px -16px 28px #27665b, 0 22px 48px #0e292755; }
      .drop:after { content:""; position:absolute; width:24px; height:56px; left:38px; top:35px; border-radius:50%; transform:rotate(-18deg); background:#ffffff77; }
      .hero-art .art-label { position:absolute; right:20px; bottom:24px; background:#eff7ef; color:#17443f; padding:.6rem .85rem; border-radius:12px; font-size:.75rem; font-weight:750; }
      .step-label { color:#52746b; font-size:.8rem; text-transform:uppercase; letter-spacing:.12em; font-weight:750; }
      .demo-banner { background:#fff4df; border:1px solid #ecd9ad; color:#76521b; padding:.9rem 1rem; border-radius:14px; font-weight:700; }
      .demo-caption { color:#7b6848; font-size:.85rem; }
      .swatch { display:inline-block; width:1.1rem; height:1.1rem; border-radius:5px; vertical-align:-.15rem; margin-right:.45rem; border:1px solid #173c3b22; }
      .metric-name { color:#607771; font-size:.82rem; font-weight:700; text-transform:uppercase; letter-spacing:.08em; }
      .metric-value { color:#183d3b; font-size:1.75rem; line-height:1.25; font-weight:750; }
      .footer-note { border-top:1px solid var(--line); margin-top:2.5rem; padding-top:1rem; font-size:.83rem; color:#627872; }
      @media (max-width:760px) { .block-container { padding:1rem 1rem 3rem; } .hero-art { min-height:245px; } .drop { width:118px; height:156px; right:24px; top:55px; } }
    </style>
    """,
    unsafe_allow_html=True,
)

STEPS = ["Welcome", "Prepare your kit", "Photo & context", "Results"]
if "page" not in st.session_state:
    st.session_state.page = "welcome"
if "profile" not in st.session_state:
    st.session_state.profile = "Public user"

PAGE_INDEX = {"welcome": 0, "prepare": 1, "capture": 2, "results": 3}


def go(page: str) -> None:
    st.session_state.page = page
    st.rerun()


def restart() -> None:
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()


def show_demo() -> None:
    st.markdown('<div class="demo-banner">DEMO EXAMPLE · illustrative values only</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="demo-caption">These sample numbers and colour squares are interface placeholders. They do not come from your photo, your sample, a calibration, or a live dataset.</p>',
        unsafe_allow_html=True,
    )
    cols = st.columns(2)
    for col, item in zip(cols, DEMO_SAMPLE):
        with col:
            with st.container(border=True):
                st.markdown(f'<span class="metric-name">{item["name"]} · DEMO</span>', unsafe_allow_html=True)
                st.markdown(f'<div class="metric-value">{item["value"]} <span style="font-size:.9rem;font-weight:550">{item["unit"]}</span></div>', unsafe_allow_html=True)
                st.markdown(
                    f'<div><span class="swatch" style="background:{item["color"]}" aria-label="demo colour square"></span><span class="demo-caption">Demo colour square · not a test result</span></div>',
                    unsafe_allow_html=True,
                )


def context_fields() -> None:
    st.markdown("#### Optional field context")
    st.caption("Nothing is looked up automatically. Only add details you choose to type; location and weather are optional.")
    opted_in = st.checkbox(
        "I choose to add location or weather notes to this session",
        key="include_context",
    )
    if opted_in:
        left, right = st.columns(2)
        with left:
            st.text_input("Site label or location", placeholder="A name you choose; coordinates optional", key="site_context")
        with right:
            st.text_input("Weather observed on site", placeholder="For example: overcast, after rain", key="weather_context")
        st.caption("No device-location permission is requested and no live weather is fetched.")


with st.sidebar:
    st.markdown("<div class='eyebrow'>Field notes · early design</div>", unsafe_allow_html=True)
    st.markdown("### 💧 Water Photo Analyzer")
    st.caption("A guided workspace for documenting a water-test sample.")
    st.markdown("---")
    st.markdown("**Your workflow**")
    current = st.session_state.page
    for index, step_name in enumerate(STEPS):
        marker = "●" if index == PAGE_INDEX[current] else ("✓" if index < PAGE_INDEX[current] else "○")
        st.markdown(f"{marker}  {step_name}")
    if current != "welcome":
        st.markdown("---")
        st.caption(f"Profile: **{st.session_state.profile}**")
        st.button("Start a new session", on_click=restart, use_container_width=True)
    st.markdown("---")
    st.caption("Prototype only · no drinking-water safety assessment")

page = st.session_state.page
if page != "welcome":
    st.markdown(f'<div class="step-label">STEP {PAGE_INDEX[page]} OF 3 · {STEPS[PAGE_INDEX[page]].upper()}</div>', unsafe_allow_html=True)
    st.progress(PAGE_INDEX[page] / 3)

if page == "welcome":
    left, right = st.columns([1.2, 0.8], gap="large", vertical_alignment="center")
    with left:
        st.markdown(
            """
            <div class="eyebrow">A thoughtful first version</div>
            <div class="hero-title">Water, observed.</div>
            <div class="hero-copy">A calm, step-by-step guide to preparing a chip, adding a photo, and keeping clear notes about what your kit actually reports.</div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")
        st.info("The photo workflow is a preview. Real-photo pH, nitrate, and copper measurements are not calibrated or available.")
    with right:
        st.markdown(
            """
            <div class="hero-art">
              <div class="art-kicker">FIELDWORK, MADE CLEARER</div>
              <div class="art-title">Good notes begin before the camera.</div>
              <div class="drop"></div>
              <div class="art-bottom">Prepare · capture · record</div>
              <div class="art-label">EARLY DESIGN</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("## Choose your view")
    public_col, researcher_col = st.columns(2, gap="medium")
    with public_col:
        with st.container(border=True):
            st.markdown("### Public user")
            st.write("Plain-language explanations, with a clear line between a recorded kit reading and a safety decision.")
    with researcher_col:
        with st.container(border=True):
            st.markdown("### Field researcher")
            st.write("A structured place to enter raw pH and nitrate readings, plus optional field context.")
    profile = st.radio(
        "Choose a profile",
        ["Public user", "Field researcher"],
        horizontal=True,
        label_visibility="collapsed",
        key="profile_choice",
    )
    st.session_state.profile = profile
    st.caption("Copper is a planned, unvalidated channel. No copper result is available in this build.")
    if st.button("Start the sampling guide →", type="primary"):
        go("prepare")

elif page == "prepare":
    st.title("Prepare your kit")
    st.write("Take a moment to set up the chip and phone consistently. Use the kit’s own approved method wherever it specifies a volume, reagent, wait time, or disposal step.")
    st.warning("This app does not supply assay volumes, reagent instructions, or reaction timing. Follow the instructions validated for your specfic kit.")

