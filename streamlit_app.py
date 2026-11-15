from __future__ import annotations

import streamlit as st

from water_results import DEMO_SAMPLE, parse_reading

st.set_page_config(page_title="Water Photo Analyzer", page_icon="💧", layout="wide")

st.markdown(
    """
    <style>
    :root { --ink:#173c3b; --muted:#617872; --teal:#216f66; --line:#dce7e1; }
    [data-testid="stAppViewContainer"] { background:#f6f8f5; color:var(--ink); }
    [data-testid="stSidebar"] { background:#edf3ee; border-right:1px solid var(--line); }
    .block-container { max-width:1100px; padding-top:2rem; padding-bottom:4rem; }
    h1,h2,h3 { color:var(--ink); letter-spacing:-.035em; }
    p,li { color:#385653; }
    div.stButton > button { border-radius:999px; min-height:2.8rem; font-weight:650; }
    div.stButton > button[kind="primary"] { background:var(--teal); border-color:var(--teal); }
    div.stButton > button:disabled {
        background:#4b6b63 !important;
        border-color:#4b6b63 !important;
        color:#ffffff !important;
        opacity:1 !important;
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3 {
        color:var(--ink) !important;
    }
    div[data-testid="stCheckbox"] label { align-items:flex-start; }
    div[data-testid="stCheckbox"] [data-testid="stWidgetLabel"] {
        flex:1 1 0;
        min-width:0;
    }
    div[data-testid="stCheckbox"] .stMarkdownEllipsis,
    div[data-testid="stCheckbox"] [data-testid="stMarkdownContainer"],
    div[data-testid="stCheckbox"] [data-testid="stMarkdownContainer"] p {
        display:block !important;
        max-width:100%;
        max-height:none !important;
        white-space:normal !important;
        overflow:visible !important;
        text-overflow:clip !important;
        -webkit-line-clamp:unset !important;
        overflow-wrap:anywhere;
        line-height:1.45;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] { border-color:var(--line); border-radius:18px; background:#ffffffc9; }
    .eyebrow { color:#55766e; font-size:.76rem; letter-spacing:.14em; text-transform:uppercase; font-weight:750; }
    .hero { background:linear-gradient(145deg,#173f3c,#27665b); color:#f5fbf6; border-radius:24px; padding:1.6rem; min-height:245px; }
    .hero small { color:#c5ddce; letter-spacing:.14em; font-weight:700; }
    .hero h2 { color:white; font-size:1.8rem; max-width:18rem; margin-top:1.2rem; }
    .hero p { color:#d6e7dd; }
    .demo { background:#fff4df; border:1px solid #ecd9ad; color:#76521b; padding:.9rem 1rem; border-radius:14px; font-weight:700; }
    .muted { color:#7b6848; font-size:.85rem; }
    .swatch { display:inline-block; width:1rem; height:1rem; border-radius:4px; margin-right:.45rem; vertical-align:-.15rem; border:1px solid #173c3b22; }
    .metric { color:#183d3b; font-size:1.7rem; font-weight:750; }
    .foot { border-top:1px solid var(--line); margin-top:2rem; padding-top:1rem; color:#627872; font-size:.84rem; }
    @media (max-width:760px) {
        .block-container { padding:1rem 1rem 3rem; }
        .hero { min-height:200px; }
        div[data-testid="stCheckbox"] label { gap:.55rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

STEPS = ["Welcome", "Prepare your kit", "Photo & context", "Results"]
PAGE_INDEX = {"welcome": 0, "prepare": 1, "capture": 2, "results": 3}
if "page" not in st.session_state:
    st.session_state.page = "welcome"
if "profile" not in st.session_state:
    st.session_state.profile = "Public user"


def go(page: str) -> None:
    st.session_state.page = page
    st.rerun()


def restart() -> None:
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()


def show_demo() -> None:
    st.markdown('<div class="demo">DEMO EXAMPLE · illustrative values only</div>', unsafe_allow_html=True)
    st.markdown('<p class="muted">Example numbers and colour squares are placeholders. They are not from your photo, sample, calibration, or live data.</p>', unsafe_allow_html=True)
    cols = st.columns(2)
    for col, item in zip(cols, DEMO_SAMPLE):
        with col, st.container(border=True):
            st.caption(f'{item["name"]} · DEMO')
            st.markdown(f'<div class="metric">{item["value"]} <small>{item["unit"]}</small></div>', unsafe_allow_html=True)
            st.markdown(f'<span class="swatch" style="background:{item["color"]}"></span><span class="muted">Demo colour square · not a test result</span>', unsafe_allow_html=True)


def context_fields() -> None:
    st.markdown("#### Optional field context")
    st.caption("Nothing is looked up automatically. Add only details you choose to type.")
    if st.checkbox("I choose to add location or weather notes to this session", key="include_context"):
        left, right = st.columns(2)
        with left:
            st.text_input("Site label or location", placeholder="A name you choose; coordinates optional", key="site_context")
        with right:
            st.text_input("Weather observed on site", placeholder="For example: overcast, after rain", key="weather_context")
        st.caption("No device-location permission is requested and no live weather is fetched.")


with st.sidebar:
    st.markdown('<div class="eyebrow">Field notes · early design</div>', unsafe_allow_html=True)
    st.markdown("### 💧 Water Photo Analyzer")
    st.caption("A guided workspace for documenting a water-test sample.")
    st.markdown("---")
    st.markdown("**Your workflow**")
    current = st.session_state.page
    for i, label in enumerate(STEPS):
        mark = "●" if i == PAGE_INDEX[current] else ("✓" if i < PAGE_INDEX[current] else "○")
        st.markdown(f"{mark}  {label}")
    if current != "welcome":
        st.markdown("---")
        st.caption(f"Profile: **{st.session_state.profile}**")
        st.button("Start a new session", on_click=restart, use_container_width=True)
    st.markdown("---")
    st.caption("Prototype only · no drinking-water safety assessment")

page = st.session_state.page
if page != "welcome":
    st.markdown(f'<div class="eyebrow">STEP {PAGE_INDEX[page]} OF 3 · {STEPS[PAGE_INDEX[page]].upper()}</div>', unsafe_allow_html=True)
    st.progress(PAGE_INDEX[page] / 3)

if page == "welcome":
    left, right = st.columns([1.2, .8], gap="large", vertical_alignment="center")
    with left:
        st.markdown('<div class="eyebrow">A thoughtful first version</div><h1 style="font-size:3.5rem">Water, observed.</h1><p style="font-size:1.1rem">A calm, step-by-step guide to preparing a chip, adding a photo, and keeping clear notes about what your kit actually reports.</p>', unsafe_allow_html=True)
        st.info("Photo workflow preview only. Real-photo pH, nitrate, and copper measurements are not calibrated or available.")
    with right:
        st.markdown('<div class="hero"><small>FIELDWORK, MADE CLEARER</small><h2>Good notes begin before the camera.</h2><p>Prepare · capture · record</p></div>', unsafe_allow_html=True)
    st.markdown("## Choose your view")
    a, b = st.columns(2)
    with a, st.container(border=True):
        st.markdown("### Public user")
        st.write("Plain-language explanations, with a clear line between a kit reading and a safety decision.")
    with b, st.container(border=True):
        st.markdown("### Field researcher")
        st.write("A structured place to record raw pH and nitrate readings with optional field context.")
    profile = st.radio("Choose a profile", ["Public user", "Field researcher"], horizontal=True, label_visibility="collapsed", key="profile_choice")
    st.session_state.profile = profile
    st.caption("Copper is a planned, unvalidated channel. No copper result is available in this build.")
    if st.button("Start the sampling guide →", type="primary"):
        go("prepare")

elif page == "prepare":
    st.title("Prepare your kit")
    st.write("Set up the chip and phone consistently. Follow your kit’s approved method for volumes, reagents, wait times, and disposal.")
    st.warning("This app does not supply assay volumes, reagent instructions, or reaction timing. Follow the instructions validated for your specific kit.")
    checklist = [
        ("protocol", "Read the kit protocol for sample volume, reagent order, reaction time, and disposal."),
        ("cradle", "Clip on the phone cradle and light hood securely; keep the lens clear and phone steady."),
        ("chip", "Check the chip is intact, then orient it using its printed marks and kit instructions."),
        ("sample", "Use a clean, labelled sample cup and the kit’s supplied transfer tool. Do not taste the sample."),
        ("light", "Set up the specified LED or diffuser on a stable surface; avoid changing the lighting during capture."),
    ]
    cols = st.columns(2)
    for i, (key, label) in enumerate(checklist):
        with cols[i % 2]:
            st.checkbox(label, key=f"prep_{key}")
    ready = all(st.session_state.get(f"prep_{key}", False) for key, _ in checklist)
    if ready:
        st.success("Setup checklist complete. Continue when your kit’s own protocol says the chip is ready.")
    else:
        st.caption("Check each reminder as you complete it. This does not replace your kit protocol.")
    with st.container(border=True):
        context_fields()
    if st.button("Continue to photo & upload →", type="primary", disabled=not ready):
        go("capture")

elif page == "capture":
    st.title("Capture or choose a photo")
    st.write("Keep the phone and light steady, include the full test zone, and avoid glare or shadows. Follow the kit protocol for when to photograph.")
    st.info("This prototype can preview a photo but does not measure its colour or infer pH, nitrate, or copper.")
    uploaded = st.file_uploader("Choose a chip photo", type=["jpg", "jpeg", "png", "tif", "tiff", "bmp"], help="Preview only; calibrated photo analysis is not implemented.", key="chip_photo")
    if uploaded is not None:
        st.image(uploaded, caption="Photo preview · no measurement is calculated", use_container_width=True)
    else:
        st.caption("No photo selected. You can continue to the clearly labelled demo results.")
    if st.session_state.get("include_context"):
        values = [st.session_state.get("site_context", "").strip(), st.session_state.get("weather_context", "").strip()]
        st.markdown("#### Your optional context")
        st.write(" · ".join(v for v in values if v) if any(values) else "You opted in but have not typed details.")
        st.caption("Only your entries are shown; no automatic location or live weather data.")
    back, _, forward = st.columns([1, 2, 1])
    with back:
        if st.button("← Back to preparation"):
            go("prepare")
    with forward:
        if st.button("Continue to results →", type="primary"):
            go("results")

elif page == "results":
    st.title("Your sample notes")
    profile = st.session_state.profile
    st.caption("Enter values read directly from your kit, if you have them. Photo-based measurements are unavailable.")
    entry, demo = st.columns([1, 1], gap="large")
    with entry, st.container(border=True):
        st.markdown("### Raw kit readings")
        st.write("Record the raw value shown by your kit. These entries are not photo measurements or validated concentrations.")
        ph_raw = st.text_input("pH reading · leave blank if none", placeholder="For example: 7.1", key="raw_ph")
        nc, uc = st.columns([1, 1])
        with nc:
            nitrate_raw = st.text_input("Nitrate reading · leave blank if none", placeholder="For example: 2.4", key="raw_nitrate")
        with uc:
            nitrate_unit = st.selectbox("Unit shown by your kit", ["mg/L as NO₃⁻", "mg/L as NO₃–N", "µg/L", "Other / not stated"], key="nitrate_unit")
        ph_value = nitrate_value = None
        if ph_raw.strip():
            try:
                ph_value = parse_reading(ph_raw, minimum=0, maximum=14)
            except ValueError as error:
                st.warning(f"pH entry: {error}")
        if nitrate_raw.strip():
            try:
                nitrate_value = parse_reading(nitrate_raw, minimum=0)
            except ValueError as error:
                st.warning(f"Nitrate entry: {error}")
        st.markdown("**Copper**")
        st.caption("Planned channel · unvalidated · no copper value or estimate is available.")
    with demo:
        st.markdown("### Example result cards")
        show_demo()
    if profile == "Field researcher":
        st.markdown("## Research notes")
        entries = []
        if ph_value is not None:
            entries.append(("pH", ph_raw.strip(), "unitless"))
        if nitrate_value is not None:
            entries.append(("Nitrate", nitrate_raw.strip(), nitrate_unit))
        if entries:
            for name, value, unit in entries:
                st.markdown(f"**{name}:** `{value}` {unit} — entered by you; not derived from the photo.")
        else:
            st.caption("No valid raw readings entered yet.")
    else:
        st.markdown("## In plain language")
        if ph_value is not None:
            st.write(f"You entered **{ph_raw.strip()}** for pH. This app records the number only; it cannot tell you whether the water is safe to drink.")
        if nitrate_value is not None:
            st.write(f"You entered **{nitrate_raw.strip()} {nitrate_unit}** for nitrate. This app does not verify the method or make a drinking-water decision.")
        if ph_value is None and nitrate_value is None:
            st.write("No kit readings entered. The example cards are demonstrations, not results from your water.")
        st.info("For a drinking-water decision, use local public-health guidance and appropriate accredited testing. Do not rely on this prototype.")
    if st.session_state.get("include_context"):
        data = [("Site", st.session_state.get("site_context", "").strip()), ("Weather", st.session_state.get("weather_context", "").strip())]
        filled = [(name, value) for name, value in data if value]
        if filled:
            st.markdown("#### Optional context you typed")
            st.write(" · ".join(f"{name}: {value}" for name, value in filled))
            st.caption("No location lookup or live weather data was used.")
    st.markdown('<div class="foot"><strong>Prototype boundary:</strong> Demo values are illustrative only. Uploaded photos are not analysed. No assay calibration, copper result, diagnosis, or water-safety determination is provided.</div>', unsafe_allow_html=True)
    back, _, new = st.columns([1, 2, 1])
    with back:
        if st.button("← Back to photo"):
            go("capture")
    with new:
        st.button("Start a new session", on_click=restart, type="primary")
