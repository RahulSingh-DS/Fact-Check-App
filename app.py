#we are using streamlit for frontend as well as backend.
#And we are going to use Groq_API, instead of Gemini_API

#imports
import streamlit as st
from services.pdf_parser import extract_text_from_pdf
from services.claim_extractor import extract_claims
from services.verifier import verify_claims

st.set_page_config(
    page_title="TruthLayer AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- CSS ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(180deg, #0b1120 0%, #020617 100%);
    color: white;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    max-width: 1000px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

/* uploader styling */
section[data-testid="stFileUploaderDropzone"] {
    background: rgba(255,255,255,0.04) !important;
    border: 1px dashed rgba(255,255,255,0.18) !important;
    border-radius: 20px !important;
    padding: 1.5rem !important;
    transition: 0.2s ease;
}

section[data-testid="stFileUploaderDropzone"]:hover {
    border-color: rgba(59,130,246,0.6) !important;
}

/* buttons */
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #2563eb, #1d4ed8);
    color: white;
    border: none;
    padding: 0.9rem 1.2rem;
    border-radius: 14px;
    font-size: 1rem;
    font-weight: 700;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 25px rgba(37,99,235,0.35);
}

/* hero */
.hero {
    text-align: center;
    margin-bottom: 1.5rem;
}

.hero-title {
    font-size: 3rem;
    font-weight: 800;
    color: white;
    letter-spacing: -1px;
}

.hero-subtitle {
    font-size: 1.05rem;
    color: #94a3b8;
    margin-top: 0.7rem;
    max-width: 700px;
    margin-left: auto;
    margin-right: auto;
}

/* metrics */
.metric-card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 18px;
    padding: 1rem;
    text-align: center;
}

/* result cards */
.result-card {
    background: rgba(255,255,255,0.04);
    border-radius: 18px;
    padding: 1.4rem;
    margin-bottom: 1rem;
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

.badge {
    display: inline-block;
    padding: 0.45rem 0.8rem;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 700;
    margin-bottom: 1rem;
}

.section-title {
    font-size: 1.35rem;
    font-weight: 700;
    margin-top: 2rem;
    margin-bottom: 1rem;
}
</style>
""", unsafe_allow_html=True)

# ---------- HERO ----------
st.markdown("""
<div class="hero">
    <div class="hero-title">🛡️ TruthLayer AI</div>
    <div class="hero-subtitle">
        AI-powered document fact-checking with live web verification.
        Upload PDF or DOCX files and instantly detect misinformation.
    </div>
</div>
""", unsafe_allow_html=True)

# ---------- UPLOAD ----------
uploaded_file = st.file_uploader(
    "",
    type=["pdf", "docx"],
    label_visibility="collapsed"
)

# ---------- PROCESS ----------
if uploaded_file:
    with st.spinner("Reading document..."):
        extracted_text = extract_text_from_pdf(uploaded_file)

    if extracted_text:
        st.markdown('<div class="section-title">Document Summary</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{uploaded_file.name}</h3>
                <p style="color:#94a3b8;">Uploaded document</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{len(extracted_text):,}</h3>
                <p style="color:#94a3b8;">Characters extracted</p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("🔍 Fact Check Document"):
            with st.spinner("Extracting claims and verifying with live web data..."):
                claims = extract_claims(extracted_text)

                if claims:
                    verification_results = verify_claims(claims)

                    st.markdown('<div class="section-title">Fact Check Results</div>', unsafe_allow_html=True)

                    for idx, result in enumerate(verification_results, 1):
                        status = result["status"]

                        badge_styles = {
                            "VERIFIED": ("🟢 VERIFIED", "#14532d", "#86efac"),
                            "INACCURATE": ("🟠 INACCURATE", "#78350f", "#fdba74"),
                            "FALSE": ("🔴 FALSE", "#7f1d1d", "#fca5a5"),
                            "UNVERIFIABLE": ("⚪ UNVERIFIABLE", "#334155", "#cbd5e1")
                        }

                        label, bg, color = badge_styles.get(
                            status,
                            ("⚪ UNKNOWN", "#334155", "#cbd5e1")
                        )

                        st.markdown(f"""
                        <div class="result-card">
                            <div class="badge" style="background:{bg}; color:{color};">
                                {label}
                            </div>

                            <h4>Claim {idx}</h4>
                            <p><b>Claim:</b> {result['claim']}</p>
                            <p><b>Reason:</b> {result['reason']}</p>
                            <p><b>Correct Fact:</b> {result['correct_fact']}</p>
                        </div>
                        """, unsafe_allow_html=True)

                else:
                    st.error("No verifiable claims found.")

    else:
        st.error("Unable to extract readable text from document.")