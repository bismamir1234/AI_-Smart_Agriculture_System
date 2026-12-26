"""
Reusable UI Components & Premium Design System
==============================================
AI Smart Agriculture Prediction System

Provides a clean, SaaS-grade green-and-white visual identity for Streamlit:
- Forest Green (#14532D), Fresh Green (#22C55E), Soft Off-White (#F8FAF7),
  crisp white cards, charcoal text, and light lime accents (#BEF264 / #86EFAC).
- Smooth CSS hover elevations, image zoom transitions, animated sidebar
  navigation, subtle fade-in keyframes, and a leaf-inspired SVG brand identity.
- Graceful fallback cards whenever a crop photograph is unavailable.
"""

from __future__ import annotations

import base64
from pathlib import Path
from typing import Iterable

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CROPS_IMG_DIR = PROJECT_ROOT / "assets" / "crops"

# Inline crisp leaf-AI vector logo (no external dependency, scales sharply)
LEAF_LOGO_SVG = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="38" height="38" fill="none">
  <rect width="48" height="48" rx="14" fill="url(#agriGrad)"/>
  <path d="M35.5 13.5C24.5 13.5 15.5 19.5 13.5 31.5C13.2 33.3 14.7 34.8 16.5 34.5C28.5 32.5 35.5 24.5 35.5 13.5Z" fill="#FFFFFF" fill-opacity="0.96"/>
  <path d="M13 35C18 27 25 21 34 15" stroke="#14532D" stroke-width="2.4" stroke-linecap="round"/>
  <circle cx="23.5" cy="24.5" r="2.1" fill="#22C55E"/>
  <circle cx="29" cy="19.5" r="1.7" fill="#14532D"/>
  <defs>
    <linearGradient id="agriGrad" x1="0" y1="0" x2="48" y2="48" gradientUnits="userSpaceOnUse">
      <stop stop-color="#14532D"/>
      <stop offset="1" stop-color="#22C55E"/>
    </linearGradient>
  </defs>
</svg>
"""

FALLBACK_LEAF_SVG = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 80" width="96" height="64" fill="none">
  <path d="M88 18C59 18 37 32 32 61C31.5 64 34 66.5 37 66C66 61 88 44 88 18Z" fill="#22C55E" fill-opacity="0.28" stroke="#14532D" stroke-width="2.6"/>
  <path d="M30 66C44 48 61 34 84 20" stroke="#14532D" stroke-width="2.6" stroke-linecap="round"/>
</svg>
"""

FEATURED_CROPS: list[dict[str, str]] = [
    {
        "key": "tomato",
        "name": "Tomato",
        "tag": "Vegetable",
        "desc": "Nutrient-rich warm-season crop thriving in balanced loam soil and steady sunlight.",
    },
    {
        "key": "potato",
        "name": "Potato",
        "tag": "Tuber Crop",
        "desc": "High-yielding staple preferring cool temperatures, loose soil, and potassium.",
    },
    {
        "key": "onion",
        "name": "Onion",
        "tag": "Vegetable",
        "desc": "Essential culinary bulb sensitive to drainage, pH balance, and seasonal moisture.",
    },
    {
        "key": "rice",
        "name": "Rice",
        "tag": "Cereal Grain",
        "desc": "Primary global food crop suited to high rainfall, humidity, and fertile plains.",
    },
    {
        "key": "wheat",
        "name": "Wheat",
        "tag": "Cereal Grain",
        "desc": "Cool-season Rabi staple favored in temperate regions with moderate irrigation.",
    },
    {
        "key": "cotton",
        "name": "Cotton",
        "tag": "Fiber Crop",
        "desc": "Major cash crop flourishing under warm sunshine and nitrogen-managed soils.",
    },
    {
        "key": "maize",
        "name": "Maize",
        "tag": "Cereal Grain",
        "desc": "Versatile high-growth grain adapting across Kharif and spring farming zones.",
    },
    {
        "key": "mango",
        "name": "Mango",
        "tag": "Orchard Fruit",
        "desc": "Tropical perennial prized in warm climates with distinct dry flowering seasons.",
    },
]

# Map dataset labels (lowercase) to available local crop image stems
CROP_IMAGE_ALIASES: dict[str, str] = {
    "tomato": "tomato",
    "potato": "potato",
    "onion": "onion",
    "rice": "rice",
    "wheat": "wheat",
    "cotton": "cotton",
    "cotton(lint)": "cotton",
    "maize": "maize",
    "mango": "mango",
}

PREMIUM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

:root {
    --forest: #14532D;
    --forest-mid: #166534;
    --fresh: #22C55E;
    --lime: #BEF264;
    --bg-soft: #F8FAF7;
    --card-bg: #FFFFFF;
    --border-soft: #E2ECE3;
    --text-dark: #14261B;
    --text-muted: #4B5E52;
    --shadow-sm: 0 4px 16px rgba(20, 83, 45, 0.06);
    --shadow-md: 0 12px 30px rgba(20, 83, 45, 0.12);
    --radius-lg: 20px;
    --radius-md: 16px;
}

/* Global Font & Canvas */
html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    color: var(--text-dark);
}

.stApp {
    background-color: var(--bg-soft);
}

.main .block-container {
    padding-top: 1.35rem;
    padding-bottom: 2.2rem;
    max-width: 1320px;
    animation: fadeSlideIn 0.45s ease-out;
}

@keyframes fadeSlideIn {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* Headings */
h1, h2, h3 {
    font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
    color: var(--forest) !important;
    letter-spacing: -0.02em;
}

/* ---------------- Sidebar Styling ---------------- */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0F3E22 0%, #14532D 52%, #166534 100%) !important;
    border-right: none;
    box-shadow: 4px 0 24px rgba(15, 62, 34, 0.14);
}
section[data-testid="stSidebar"] > div {
    padding-top: 1.2rem;
}
.sb-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 0.4rem 0.2rem 1.0rem 0.2rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.14);
    margin-bottom: 0.9rem;
}
.sb-brand-text h4 {
    color: #FFFFFF !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 1.06rem;
    font-weight: 800;
    margin: 0;
    line-height: 1.15;
}
.sb-brand-text span {
    color: #BBF7D0;
    font-size: 0.74rem;
    font-weight: 500;
}
.sb-section-label {
    color: rgba(190, 242, 100, 0.92);
    font-size: 0.69rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin: 0.6rem 0 0.4rem 0.2rem;
}

/* Style Sidebar Radio as sleek SaaS nav pills */
section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 0.32rem !important;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid transparent;
    border-left: 3px solid transparent;
    border-radius: 12px !important;
    padding: 0.56rem 0.85rem !important;
    margin: 0 !important;
    cursor: pointer;
    transition: all 0.22s ease !important;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(255, 255, 255, 0.11);
    border-left: 3px solid #BEF264;
    transform: translateX(4px);
}
section[data-testid="stSidebar"] div[role="radiogroup"] label[data-checked="true"],
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(90deg, rgba(34, 197, 94, 0.34) 0%, rgba(190, 242, 100, 0.12) 100%) !important;
    border-left: 4px solid #22C55E !important;
    border-color: rgba(134, 239, 172, 0.35) !important;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
}
section[data-testid="stSidebar"] div[role="radiogroup"] label p {
    color: #F0FDF4 !important;
    font-size: 0.90rem !important;
    font-weight: 600 !important;
}
/* Hide default radio circle dot in sidebar */
section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {
    display: none !important;
}

.sb-status-box {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 14px;
    padding: 0.78rem 0.9rem;
    margin-top: 0.65rem;
}
.sb-status-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 0.78rem;
    color: #ECFDF5;
    padding: 0.2rem 0;
}
.sb-dot-on {
    background: #22C55E;
    color: #052E16;
    font-weight: 700;
    font-size: 0.68rem;
    padding: 0.12rem 0.48rem;
    border-radius: 999px;
}
.sb-dot-off {
    background: #FDE68A;
    color: #78350F;
    font-weight: 700;
    font-size: 0.68rem;
    padding: 0.12rem 0.48rem;
    border-radius: 999px;
}
section[data-testid="stSidebar"] .stCaption,
section[data-testid="stSidebar"] small {
    color: rgba(220, 252, 231, 0.80) !important;
}

/* ---------------- Hero Section ---------------- */
.hero-wrap {
    position: relative;
    border-radius: 24px;
    overflow: hidden;
    min-height: 360px;
    display: flex;
    align-items: center;
    box-shadow: 0 20px 44px rgba(20, 83, 45, 0.20);
    margin-bottom: 1.5rem;
    background: linear-gradient(135deg, #0F3E22 0%, #14532D 60%, #16A34A 100%);
}
.hero-bg-img {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    transform: scale(1.01);
    transition: transform 0.8s ease;
}
.hero-wrap:hover .hero-bg-img {
    transform: scale(1.045);
}
.hero-overlay {
    position: absolute;
    inset: 0;
    background: linear-gradient(96deg, rgba(11, 46, 25, 0.88) 0%, rgba(20, 83, 45, 0.68) 54%, rgba(20, 83, 45, 0.22) 100%);
}
.hero-content {
    position: relative;
    z-index: 2;
    padding: 3rem 3.1rem;
    max-width: 720px;
    color: #FFFFFF;
}
.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(190, 242, 100, 0.18);
    border: 1px solid rgba(190, 242, 100, 0.55);
    color: #ECFCCB;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    padding: 0.30rem 0.85rem;
    border-radius: 999px;
    margin-bottom: 1rem;
    backdrop-filter: blur(6px);
}
.hero-title {
    font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
    font-size: clamp(2.0rem, 3.6vw, 3.05rem);
    font-weight: 800;
    color: #FFFFFF !important;
    line-height: 1.12;
    margin: 0 0 0.85rem 0;
    letter-spacing: -0.025em;
}
.hero-sub {
    color: #E2F8E9;
    font-size: 1.07rem;
    line-height: 1.6;
    margin: 0;
    max-width: 600px;
}

/* ---------------- Section Header ---------------- */
.page-header {
    background: linear-gradient(120deg, #FFFFFF 0%, #F0FDF4 100%);
    border: 1px solid var(--border-soft);
    border-left: 5px solid var(--fresh);
    border-radius: 18px;
    padding: 1.35rem 1.7rem;
    margin-bottom: 1.35rem;
    box-shadow: var(--shadow-sm);
}
.page-header h1 {
    font-size: 1.78rem;
    margin: 0 0 0.25rem 0;
    color: var(--forest) !important;
}
.page-header p {
    color: var(--text-muted);
    font-size: 0.95rem;
    margin: 0;
}

.section-heading {
    margin: 1.6rem 0 0.8rem 0;
}
.section-heading h2 {
    font-size: 1.35rem;
    margin: 0 0 0.15rem 0;
    color: var(--forest) !important;
}
.section-heading p {
    color: var(--text-muted);
    font-size: 0.90rem;
    margin: 0;
}

/* ---------------- KPI / Statistics Cards ---------------- */
.stat-card {
    background: var(--card-bg);
    border: 1px solid var(--border-soft);
    border-radius: 18px;
    padding: 1.25rem 1.3rem;
    box-shadow: var(--shadow-sm);
    position: relative;
    overflow: hidden;
    transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
    height: 100%;
}
.stat-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 4px;
    background: linear-gradient(90deg, #14532D 0%, #22C55E 65%, #BEF264 100%);
}
.stat-card:hover {
    transform: translateY(-5px);
    box-shadow: var(--shadow-md);
    border-color: #86EFAC;
}
.stat-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.65rem;
}
.stat-label {
    font-size: 0.77rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: #166534;
}
.stat-icon-wrap {
    width: 36px;
    height: 36px;
    border-radius: 11px;
    background: linear-gradient(135deg, #DCFCE7 0%, #ECFCCB 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.05rem;
    border: 1px solid #BBF7D0;
}
.stat-value {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.95rem;
    font-weight: 800;
    color: #0F291A;
    line-height: 1.1;
}
.stat-sub {
    font-size: 0.81rem;
    color: var(--text-muted);
    margin-top: 0.35rem;
}

/* ---------------- Crop Image Cards ---------------- */
.crop-card {
    background: #FFFFFF;
    border: 1px solid var(--border-soft);
    border-radius: 18px;
    overflow: hidden;
    box-shadow: var(--shadow-sm);
    transition: transform 0.28s ease, box-shadow 0.28s ease, border-color 0.28s ease;
    margin-bottom: 1.05rem;
    height: calc(100% - 1.05rem);
}
.crop-card:hover {
    transform: translateY(-6px);
    box-shadow: var(--shadow-md);
    border-color: #86EFAC;
}
.crop-img-wrap {
    position: relative;
    height: 168px;
    overflow: hidden;
    background: linear-gradient(135deg, #ECFDF5 0%, #DCFCE7 100%);
}
.crop-img-wrap img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    transition: transform 0.45s cubic-bezier(0.22, 1, 0.36, 1);
}
.crop-card:hover .crop-img-wrap img {
    transform: scale(1.09);
}
.crop-tag {
    position: absolute;
    top: 11px;
    left: 11px;
    background: rgba(20, 83, 45, 0.86);
    color: #ECFCCB;
    font-size: 0.70rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    padding: 0.22rem 0.62rem;
    border-radius: 999px;
    backdrop-filter: blur(4px);
}
.crop-body {
    padding: 0.95rem 1.05rem 1.08rem 1.05rem;
}
.crop-name {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.08rem;
    font-weight: 700;
    color: var(--forest);
    margin: 0 0 0.28rem 0;
}
.crop-desc {
    font-size: 0.84rem;
    color: var(--text-muted);
    line-height: 1.48;
    margin: 0;
}

/* Fallback box when no photograph exists */
.crop-fallback {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    height: 100%;
    background: linear-gradient(135deg, #ECFDF5 0%, #DCFCE7 55%, #ECFCCB 100%);
    color: var(--forest);
    font-weight: 700;
    font-size: 0.92rem;
}

/* ---------------- Module / Info Cards ---------------- */
.saas-panel {
    background: #FFFFFF;
    border: 1px solid var(--border-soft);
    border-radius: 18px;
    padding: 1.35rem 1.45rem;
    box-shadow: var(--shadow-sm);
    transition: transform 0.24s ease, box-shadow 0.24s ease;
    height: 100%;
}
.saas-panel:hover {
    transform: translateY(-3px);
    box-shadow: var(--shadow-md);
}
.panel-badge {
    display: inline-block;
    background: #DCFCE7;
    color: #14532D;
    border: 1px solid #86EFAC;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    padding: 0.20rem 0.65rem;
    margin-bottom: 0.65rem;
}

/* ---------------- Prediction Result Showcase ---------------- */
.result-showcase {
    background: linear-gradient(135deg, #FFFFFF 0%, #F0FDF4 65%, #ECFCCB 100%);
    border: 2px solid #22C55E;
    border-radius: 20px;
    padding: 1.35rem;
    box-shadow: 0 12px 30px rgba(34, 197, 94, 0.14);
    animation: fadeSlideIn 0.4s ease-out;
    margin: 0.75rem 0 1.0rem 0;
}
.result-eyebrow {
    font-size: 0.76rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: #166534;
    margin-bottom: 0.25rem;
}
.result-main {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: clamp(1.75rem, 2.8vw, 2.35rem);
    font-weight: 800;
    color: #14532D;
    line-height: 1.15;
    margin: 0.1rem 0 0.35rem 0;
}
.result-meta {
    font-size: 0.90rem;
    color: #365314;
}

/* Large Selected/Predicted Crop Preview Frame */
.preview-photo-frame {
    border-radius: 18px;
    overflow: hidden;
    border: 1px solid #BBF7D0;
    box-shadow: var(--shadow-sm);
    height: 215px;
    background: linear-gradient(135deg, #ECFDF5 0%, #DCFCE7 100%);
}
.preview-photo-frame img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    transition: transform 0.45s ease;
}
.preview-photo-frame:hover img {
    transform: scale(1.06);
}

/* ---------------- Buttons ---------------- */
div.stButton > button,
div.stFormSubmitButton > button {
    border-radius: 12px !important;
    font-weight: 700 !important;
    padding: 0.60rem 1.15rem !important;
    transition: all 0.22s ease !important;
    border: 1px solid #BBF7D0 !important;
}
div.stButton > button[kind="primary"],
div.stFormSubmitButton > button[kind="primary"] {
    background: linear-gradient(135deg, #14532D 0%, #16A34A 60%, #22C55E 100%) !important;
    border: none !important;
    color: #FFFFFF !important;
    box-shadow: 0 6px 18px rgba(22, 163, 74, 0.28) !important;
}
div.stButton > button[kind="primary"]:hover,
div.stFormSubmitButton > button[kind="primary"]:hover {
    filter: brightness(1.06);
    transform: translateY(-2px);
    box-shadow: 0 10px 24px rgba(20, 83, 45, 0.32) !important;
}
div.stButton > button[kind="secondary"]:hover {
    background: #ECFDF5 !important;
    border-color: #22C55E !important;
    color: #14532D !important;
    transform: translateY(-1px);
}

/* Form Container Card */
div[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1px solid var(--border-soft);
    border-radius: 20px;
    padding: 1.45rem 1.55rem 1.35rem 1.55rem;
    box-shadow: var(--shadow-sm);
}

/* Tabs Polish */
button[data-baseweb="tab"] {
    font-weight: 600 !important;
    border-radius: 10px 10px 0 0 !important;
    padding: 0.6rem 1.1rem !important;
    transition: background-color 0.2s ease !important;
}
button[data-baseweb="tab"]:hover {
    background: #ECFDF5 !important;
}

/* ---------------- Footer ---------------- */
.agri-footer {
    margin-top: 2.5rem;
    padding: 1.65rem 1.8rem;
    background: linear-gradient(135deg, #0F3E22 0%, #14532D 100%);
    border-radius: 20px;
    color: #DCFCE7;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    box-shadow: 0 12px 28px rgba(20, 83, 45, 0.16);
}
.footer-left {
    display: flex;
    align-items: center;
    gap: 14px;
}
.footer-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.05rem;
    font-weight: 800;
    color: #FFFFFF;
    margin: 0;
}
.footer-tagline {
    font-size: 0.85rem;
    color: #BBF7D0;
    margin: 0.1rem 0 0 0;
}
.footer-note {
    font-size: 0.77rem;
    color: rgba(220, 252, 231, 0.82);
    max-width: 460px;
    text-align: right;
    line-height: 1.45;
}

@media (max-width: 768px) {
    .hero-content { padding: 2rem 1.4rem; }
    .footer-note { text-align: left; }
}
</style>
"""


def inject_theme() -> None:
    """Inject the complete premium agriculture CSS theme."""
    st.markdown(PREMIUM_CSS, unsafe_allow_html=True)


@st.cache_data(show_spinner=False)
def get_image_data_uri(filename: str) -> str | None:
    """Read a local image from assets/crops/ and return a cached base64 data URI."""
    path = CROPS_IMG_DIR / filename
    if not path.exists():
        return None
    suffix = path.suffix.lower().lstrip(".")
    mime = "jpeg" if suffix in ("jpg", "jpeg") else suffix
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/{mime};base64,{b64}"


def find_crop_image_uri(crop_name: str) -> str | None:
    """Find the best matching local crop photo URI for a crop label."""
    stem = CROP_IMAGE_ALIASES.get(crop_name.strip().lower(), crop_name.strip().lower())
    for ext in ("jpg", "jpeg", "png", "webp"):
        uri = get_image_data_uri(f"{stem}.{ext}")
        if uri:
            return uri
    return None


def find_hero_image_uri() -> str | None:
    """Return the hero farm background photograph URI if available."""
    for ext in ("jpg", "jpeg", "png", "webp"):
        uri = get_image_data_uri(f"hero_farm.{ext}")
        if uri:
            return uri
    return None


def render_sidebar_brand() -> None:
    st.markdown(
        f"""
        <div class="sb-brand">
            {LEAF_LOGO_SVG}
            <div class="sb-brand-text">
                <h4>Smart Agriculture AI</h4>
                <span>BS AI Exhibition Platform</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_page_header(title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <div class="page-header">
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_heading(title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <div class="section-heading">
            <h2>{title}</h2>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_stat_card(label: str, value: str, subtitle: str, icon: str = "📊") -> None:
    st.markdown(
        f"""
        <div class="stat-card">
            <div class="stat-top">
                <div class="stat-label">{label}</div>
                <div class="stat-icon-wrap">{icon}</div>
            </div>
            <div class="stat-value">{value}</div>
            <div class="stat-sub">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_crop_card(crop: dict[str, str]) -> None:
    uri = find_crop_image_uri(crop["key"])
    if uri:
        media_html = f'<img src="{uri}" alt="{crop["name"]}" loading="lazy"/>'
    else:
        media_html = (
            f'<div class="crop-fallback">{FALLBACK_LEAF_SVG}<span>{crop["name"]}</span></div>'
        )
    st.markdown(
        f"""
        <div class="crop-card">
            <div class="crop-img-wrap">
                {media_html}
                <span class="crop-tag">{crop["tag"]}</span>
            </div>
            <div class="crop-body">
                <div class="crop-name">{crop["name"]}</div>
                <p class="crop-desc">{crop["desc"]}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_photo_preview(crop_name: str, caption: str | None = None) -> None:
    """Render a sleek rounded photograph frame for the selected or predicted crop."""
    uri = find_crop_image_uri(crop_name)
    if uri:
        media_html = f'<img src="{uri}" alt="{crop_name}"/>'
    else:
        media_html = (
            f'<div class="crop-fallback">{FALLBACK_LEAF_SVG}'
            f'<span>{crop_name.title()} — photo not bundled locally</span></div>'
        )
    st.markdown(f'<div class="preview-photo-frame">{media_html}</div>', unsafe_allow_html=True)
    if caption:
        st.caption(caption)


def render_footer() -> None:
    st.markdown(
        f"""
        <div class="agri-footer">
            <div class="footer-left">
                {LEAF_LOGO_SVG}
                <div>
                    <p class="footer-title">AI Smart Agriculture Prediction System</p>
                    <p class="footer-tagline">Empowering Smarter Agriculture Through Machine Learning</p>
                </div>
            </div>
            <div class="footer-note">
                Experimental ML prototype built for BS Artificial Intelligence university exhibition.
                Predictions depend on historical dataset quality and do not constitute guaranteed agricultural advice.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_status_panel(items: Iterable[tuple[str, bool]]) -> None:
    rows = "".join(
        f'<div class="sb-status-row"><span>{label}</span>'
        f'<span class="{"sb-dot-on" if ok else "sb-dot-off"}">{"LIVE" if ok else "PENDING"}</span></div>'
        for label, ok in items
    )
    st.markdown(f'<div class="sb-status-box">{rows}</div>', unsafe_allow_html=True)
