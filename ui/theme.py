"""
Design System, SVG Icons & Deep-Forest Dark Theme CSS for Smart Agriculture AI.

A balanced, refined "soft dark" agriculture palette — earthy deep forest-slate
surfaces paired with fresh emerald green, soft lime highlights, and crisp
high-contrast light sage typography.
"""

from __future__ import annotations

PALETTE = {
    "primary": "#22C55E",
    "primary_dark": "#14532D",
    "primary_mid": "#166534",
    "secondary": "#4ADE80",
    "accent": "#BEF264",
    "accent_light": "#D9F99D",
    "bg": "#0E1A14",
    "bg_alt": "#12231B",
    "card": "#172B21",
    "card_hover": "#1C3428",
    "border": "#254032",
    "border_strong": "#36634B",
    "text": "#D6E6DA",
    "heading": "#F0FDF4",
    "text_muted": "#9BB3A2",
}

SVG_ICONS: dict[str, str] = {
    "logo": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" width="38" height="38" fill="none">'
        '<rect width="40" height="40" rx="12" fill="url(#agGrad)"/>'
        '<defs><linearGradient id="agGrad" x1="0" y1="0" x2="40" y2="40" gradientUnits="userSpaceOnUse">'
        '<stop stop-color="#14532D"/><stop offset="1" stop-color="#22C55E"/></linearGradient></defs>'
        '<path d="M29.5 10.5C21 10.5 12.5 15 12 24.5C12 25.3 12.2 26.2 12.4 27C14.8 23.2 19.2 19.6 24.5 17.5'
        'C20.2 20.6 16.5 24.4 14 29C15.5 29.4 17.1 29.5 18.8 29.3C27 28.2 30.2 20 29.5 10.5Z" fill="#ECFCCB"/>'
        '<circle cx="24.5" cy="17.5" r="1.8" fill="#14532D"/>'
        '<circle cx="19.5" cy="22.8" r="1.5" fill="#14532D"/>'
        '<circle cx="12" cy="28.5" r="1.4" fill="#D9F99D"/>'
        '</svg>'
    ),
    "leaf": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/>'
        '<path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/></svg>'
    ),
    "target": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>'
    ),
    "trending": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/></svg>'
    ),
    "database": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14a9 3 0 0 0 18 0V5"/>'
        '<path d="M3 12a9 3 0 0 0 18 0"/></svg>'
    ),
    "award": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/></svg>'
    ),
    "activity": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>'
    ),
    "shield": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>'
    ),
    "bar_chart": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<line x1="12" y1="20" x2="12" y2="10"/><line x1="18" y1="20" x2="18" y2="4"/>'
        '<line x1="6" y1="20" x2="6" y2="16"/></svg>'
    ),
    "info": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/>'
        '<line x1="12" y1="8" x2="12.01" y2="8"/></svg>'
    ),
    "sprout": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M7 20h10"/><path d="M10 20c5.5-2.5.8-6.4 3-10"/>'
        '<path d="M9.5 9.4c1.1.8 1.8 2.2 2.3 3.7-2 .4-3.5.4-4.8-.3-1.2-.6-2.3-1.9-3-4.2 2.8-.5 4.4 0 5.5.8z"/>'
        '<path d="M14.1 6a7 7 0 0 0-1.1 4c1.9-.1 3.3-.6 4.3-1.4 1-1 1.6-2.3 1.7-4.6-2.7.1-4 1-4.9 2z"/></svg>'
    ),
    "cloud_rain": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242"/>'
        '<path d="M16 14v6"/><path d="M8 14v6"/><path d="M12 16v6"/></svg>'
    ),
    "flask": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M9 3h6"/><path d="M10 9V3"/><path d="M14 9V3"/>'
        '<path d="m14 9 5.5 9.5a2 2 0 0 1-1.7 3H6.2a2 2 0 0 1-1.7-3L10 9"/><path d="M7.5 15h9"/></svg>'
    ),
    "check": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">'
        '<polyline points="20 6 9 17 4 12"/></svg>'
    ),
    "arrow_up": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="m18 15-6-6-6 6"/></svg>'
    ),
    "arrow_right": (
        '<svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
    ),
}


def get_custom_css() -> str:
    """Return the complete responsive, scrollable soft-dark agriculture stylesheet."""
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');

:root {
    --ag-primary: #22C55E;
    --ag-primary-deep: #14532D;
    --ag-primary-mid: #166534;
    --ag-secondary: #4ADE80;
    --ag-accent: #BEF264;
    --ag-accent-light: #D9F99D;
    --ag-bg: #0E1A14;
    --ag-bg-alt: #12231B;
    --ag-surface: #172B21;
    --ag-surface-elev: #1C3428;
    --ag-border: rgba(134, 239, 172, 0.14);
    --ag-border-strong: rgba(74, 222, 128, 0.42);
    --ag-text: #D6E6DA;
    --ag-heading: #F0FDF4;
    --ag-muted: #9BB3A2;
    --ag-shadow-sm: 0 4px 16px rgba(0, 0, 0, 0.28);
    --ag-shadow-md: 0 14px 32px rgba(0, 0, 0, 0.40);
    --ag-shadow-lg: 0 22px 48px rgba(0, 0, 0, 0.50);
}

/* ---------- Full Vertical Scrolling ---------- */
html {
    scroll-behavior: smooth !important;
    overflow-x: clip !important;
    overflow-y: auto !important;
    height: auto !important;
    background: var(--ag-bg) !important;
}
body {
    overflow-x: clip !important;
    overflow-y: auto !important;
    height: auto !important;
    min-height: 100vh !important;
    background: var(--ag-bg) !important;
    color: var(--ag-text) !important;
}
.stApp {
    background:
        radial-gradient(ellipse 80% 45% at 50% -10%, rgba(34, 197, 94, 0.12), transparent 65%),
        radial-gradient(ellipse 60% 40% at 95% 40%, rgba(22, 101, 52, 0.14), transparent 70%),
        var(--ag-bg) !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    color: var(--ag-text) !important;
    overflow-x: clip !important;
    overflow-y: visible !important;
    height: auto !important;
    min-height: 100vh !important;
}
[data-testid="stAppViewContainer"] {
    overflow-x: clip !important;
    overflow-y: visible !important;
    height: auto !important;
    max-height: none !important;
    background: transparent !important;
}
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
.main,
.main .block-container {
    overflow-x: clip !important;
    overflow-y: visible !important;
    height: auto !important;
    max-height: none !important;
}
.main .block-container,
[data-testid="stMainBlockContainer"] {
    padding-top: 0.75rem !important;
    padding-bottom: 4.5rem !important;
    max-width: 1340px !important;
}
header[data-testid="stHeader"] {
    background: rgba(14, 26, 20, 0.78) !important;
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    height: 2.8rem !important;
    border-bottom: 1px solid rgba(134, 239, 172, 0.08);
}

.ag-anchor { display: block; position: relative; height: 0; scroll-margin-top: 86px; }

/* ---------- Animations ---------- */
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(18px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes scrollReveal {
    from { opacity: 0.25; transform: translateY(24px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes softPulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.55; }
}
@keyframes revealBackTop {
    0%, 5% { opacity: 0; transform: translateY(16px) scale(0.88); pointer-events: none; }
    12%, 100% { opacity: 1; transform: translateY(0) scale(1); pointer-events: auto; }
}
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
        scroll-behavior: auto !important;
    }
}
.ag-reveal { animation: fadeInUp 0.52s ease-out both; }
@supports (animation-timeline: view()) {
    .ag-reveal {
        animation: scrollReveal linear both;
        animation-timeline: view();
        animation-range: entry 0% cover 24%;
    }
}

/* ---------- Typography ---------- */
h1, h2, h3, h4, .ag-heading {
    font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
    color: var(--ag-heading) !important;
    letter-spacing: -0.02em;
}
p, label, span { color: inherit; }
div[data-testid="stCaptionContainer"] p { color: var(--ag-muted) !important; }
code {
    background: rgba(34, 197, 94, 0.14) !important;
    color: #BEF264 !important;
    border-radius: 5px;
    padding: 1px 5px;
}

/* ---------- Sticky Glassmorphic Dark Top Navbar ---------- */
[data-testid="stElementContainer"]:has(.ag-topnav),
[data-testid="stHtml"]:has(.ag-topnav) {
    position: sticky !important;
    top: 2.8rem !important;
    z-index: 950 !important;
}
.ag-topnav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    padding: 0.62rem 1.25rem;
    border-radius: 16px;
    background: rgba(18, 35, 27, 0.84);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(134, 239, 172, 0.16);
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.35);
    margin: 0.15rem 0 0.9rem 0;
    flex-wrap: wrap;
}
.ag-topnav-brand {
    display: inline-flex;
    align-items: center;
    gap: 9px;
    text-decoration: none !important;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 0.98rem;
    font-weight: 800;
    color: #F0FDF4 !important;
    white-space: nowrap;
}
.ag-topnav-links { display: flex; align-items: center; flex-wrap: wrap; gap: 0.25rem 1.15rem; }
.ag-nav-link {
    position: relative;
    text-decoration: none !important;
    font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
    font-size: 0.84rem;
    font-weight: 600;
    color: #C7DCD0 !important;
    padding: 0.3rem 0.1rem;
    transition: color 0.22s ease;
    white-space: nowrap;
}
.ag-nav-link::after {
    content: "";
    position: absolute;
    left: 0; right: 0; bottom: 0; height: 2.5px;
    border-radius: 999px;
    background: linear-gradient(90deg, #22C55E, #BEF264);
    transform: scaleX(0);
    transform-origin: left center;
    transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1);
}
.ag-nav-link:hover { color: #ECFCCB !important; }
.ag-nav-link:hover::after { transform: scaleX(1); }

/* ---------- Dark Modern Sidebar ---------- */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #112119 0%, #0C1712 100%) !important;
    border-right: 1px solid rgba(134, 239, 172, 0.12) !important;
    box-shadow: 6px 0 28px rgba(0, 0, 0, 0.35);
}
section[data-testid="stSidebar"] > div:first-child { padding-top: 1.15rem; }
.ag-brand-wrap {
    display: flex; align-items: center; gap: 12px;
    padding: 0.35rem 0.25rem 0.85rem 0.25rem;
    margin-bottom: 0.45rem;
    border-bottom: 1px solid rgba(134, 239, 172, 0.12);
}
.ag-brand-name { font-family: 'Plus Jakarta Sans', sans-serif; font-size: 1.04rem; font-weight: 800; color: #F0FDF4; line-height: 1.15; }
.ag-brand-sub { font-size: 0.69rem; font-weight: 700; color: #4ADE80; text-transform: uppercase; letter-spacing: 0.06em; margin-top: 2px; }
.ag-nav-label { font-size: 0.68rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; color: #86A391; margin: 0.75rem 0 0.35rem 0.3rem; }

section[data-testid="stSidebar"] div.stButton > button {
    width: 100% !important;
    display: flex !important;
    justify-content: flex-start !important;
    align-items: center !important;
    text-align: left !important;
    padding: 0.62rem 0.88rem !important;
    border-radius: 11px !important;
    font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
    font-size: 0.89rem !important;
    font-weight: 600 !important;
    border: 1px solid transparent !important;
    background: transparent !important;
    color: #C7DCD0 !important;
    box-shadow: none !important;
    transition: all 0.22s cubic-bezier(0.22, 1, 0.36, 1) !important;
    margin-bottom: 0.1rem !important;
}
section[data-testid="stSidebar"] div.stButton > button:hover {
    background: rgba(34, 197, 94, 0.14) !important;
    color: #ECFCCB !important;
    transform: translateX(4px);
    border-color: rgba(74, 222, 128, 0.28) !important;
}
section[data-testid="stSidebar"] div.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #166534 0%, #22C55E 100%) !important;
    color: #FFFFFF !important;
    border: 1px solid rgba(74, 222, 128, 0.5) !important;
    border-left: 4px solid #BEF264 !important;
    box-shadow: 0 8px 20px rgba(22, 163, 74, 0.30) !important;
}
section[data-testid="stSidebar"] div.stButton > button p { margin: 0 !important; }

.ag-status-box {
    background: #172B21;
    border: 1px solid rgba(134, 239, 172, 0.14);
    border-radius: 14px;
    padding: 0.82rem 0.88rem;
    margin-top: 0.65rem;
    box-shadow: var(--ag-shadow-sm);
}
.ag-status-title { font-size: 0.69rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; color: #86A391; margin-bottom: 0.45rem; }
.ag-status-row { display: flex; align-items: center; justify-content: space-between; font-size: 0.78rem; color: #D6E6DA; padding: 0.24rem 0; border-bottom: 1px dashed rgba(134, 239, 172, 0.12); }
.ag-status-row:last-child { border-bottom: none; }
.ag-dot { width: 8px; height: 8px; border-radius: 50%; display: inline-block; margin-right: 6px; }
.ag-dot-ok { background: #4ADE80; box-shadow: 0 0 0 3px rgba(74, 222, 128, 0.20); animation: softPulse 2.4s ease-in-out infinite; }
.ag-dot-warn { background: #FBBF24; box-shadow: 0 0 0 3px rgba(251, 191, 36, 0.20); }
.ag-badge-ok { font-size: 0.67rem; font-weight: 700; color: #BEF264; background: rgba(34, 197, 94, 0.2); padding: 1px 7px; border-radius: 999px; }
.ag-badge-warn { font-size: 0.67rem; font-weight: 700; color: #FDE68A; background: rgba(245, 158, 11, 0.22); padding: 1px 7px; border-radius: 999px; }
.ag-sidebar-note {
    background: rgba(22, 101, 52, 0.22);
    border: 1px solid rgba(74, 222, 128, 0.22);
    border-radius: 12px;
    padding: 0.68rem 0.82rem;
    font-size: 0.73rem;
    line-height: 1.45;
    color: #BDD3C3;
    margin-top: 0.72rem;
}

/* ---------- Full-Bleed Hero Section ---------- */
.ag-hero {
    position: relative;
    border-radius: 26px;
    overflow: hidden;
    min-height: clamp(430px, 58vh, 560px);
    display: flex;
    align-items: center;
    padding: 3.4rem 3.4rem;
    margin-bottom: 1.4rem;
    border: 1px solid rgba(134, 239, 172, 0.18);
    box-shadow: 0 26px 56px rgba(0, 0, 0, 0.48);
    animation: fadeInUp 0.55s ease-out;
}
.ag-hero-bg {
    position: absolute; inset: 0;
    background-size: cover; background-position: center;
    transform: scale(1.0);
    transition: transform 1.1s cubic-bezier(0.22, 1, 0.36, 1);
    z-index: 0;
    filter: brightness(0.88) contrast(1.06);
}
.ag-hero:hover .ag-hero-bg { transform: scale(1.06); }
.ag-hero::before {
    content: "";
    position: absolute; inset: 0;
    background: linear-gradient(
        104deg,
        rgba(8, 26, 16, 0.92) 0%,
        rgba(14, 48, 28, 0.74) 48%,
        rgba(10, 32, 19, 0.34) 100%
    );
    z-index: 1;
}
.ag-hero-content { position: relative; z-index: 2; max-width: 710px; }
.ag-hero-pill {
    display: inline-flex; align-items: center; gap: 8px;
    background: rgba(34, 197, 94, 0.18);
    border: 1px solid rgba(190, 242, 100, 0.45);
    backdrop-filter: blur(10px);
    color: #ECFCCB;
    font-size: 0.76rem; font-weight: 700; letter-spacing: 0.07em; text-transform: uppercase;
    padding: 0.36rem 0.95rem; border-radius: 999px; margin-bottom: 1.15rem;
}
.ag-hero-title {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: clamp(2.15rem, 4.1vw, 3.45rem) !important;
    font-weight: 800 !important;
    color: #FFFFFF !important;
    line-height: 1.07 !important;
    margin: 0 0 0.95rem 0 !important;
    letter-spacing: -0.03em;
    text-shadow: 0 4px 24px rgba(0, 0, 0, 0.38);
}
.ag-hero-title span { color: #BEF264; }
.ag-hero-subtitle { font-size: clamp(1rem, 1.3vw, 1.14rem); color: #DCFCE7; line-height: 1.65; margin: 0 0 1.6rem 0; max-width: 615px; }
.ag-hero-actions { display: flex; flex-wrap: wrap; gap: 0.85rem; margin-bottom: 1.55rem; }
.ag-cta-primary, .ag-cta-glass {
    display: inline-flex; align-items: center; gap: 8px; text-decoration: none !important;
    font-family: 'Plus Jakarta Sans', sans-serif; font-size: 0.93rem; font-weight: 700;
    padding: 0.78rem 1.45rem; border-radius: 13px;
    transition: all 0.24s cubic-bezier(0.22, 1, 0.36, 1); cursor: pointer;
}
.ag-cta-primary {
    background: linear-gradient(135deg, #22C55E 0%, #16A34A 100%);
    color: #052E16 !important;
    border: 1px solid #86EFAC;
    box-shadow: 0 10px 26px rgba(34, 197, 94, 0.32);
}
.ag-cta-primary:hover {
    background: linear-gradient(135deg, #4ADE80 0%, #22C55E 100%);
    transform: translateY(-3px);
    box-shadow: 0 16px 34px rgba(74, 222, 128, 0.42);
}
.ag-cta-glass {
    background: rgba(14, 26, 20, 0.42);
    color: #F0FDF4 !important;
    border: 1px solid rgba(190, 242, 100, 0.42);
    backdrop-filter: blur(10px);
}
.ag-cta-glass:hover {
    background: rgba(34, 197, 94, 0.24);
    border-color: #BEF264;
    transform: translateY(-3px);
}
.ag-hero-meta { display: flex; flex-wrap: wrap; gap: 0.65rem; }
.ag-hero-meta-item {
    display: inline-flex; align-items: center; gap: 6px;
    font-size: 0.79rem; font-weight: 600; color: #DCFCE7;
    background: rgba(14, 26, 20, 0.46);
    border: 1px solid rgba(134, 239, 172, 0.26);
    padding: 0.28rem 0.76rem; border-radius: 999px; backdrop-filter: blur(6px);
}

/* ---------- 6-Card Agriculture Dashboard Grid ---------- */
.ag-dash-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1.25rem; margin: 0.7rem 0 1.8rem 0; }
.ag-dash-card {
    background: var(--ag-surface);
    border: 1px solid var(--ag-border);
    border-radius: 20px;
    overflow: hidden;
    box-shadow: var(--ag-shadow-sm);
    display: flex; flex-direction: column;
    transition: transform 0.3s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.3s ease, border-color 0.3s ease, background 0.3s ease;
}
.ag-dash-card:hover {
    transform: translateY(-7px);
    box-shadow: var(--ag-shadow-lg);
    border-color: var(--ag-border-strong);
    background: var(--ag-surface-elev);
}
.ag-dash-img-wrap { position: relative; width: 100%; height: 185px; overflow: hidden; background: #102018; }
.ag-dash-img-wrap img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform 0.6s cubic-bezier(0.22, 1, 0.36, 1); filter: brightness(0.92); }
.ag-dash-card:hover .ag-dash-img-wrap img { transform: scale(1.09); filter: brightness(1.0); }
.ag-dash-img-overlay { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(10, 22, 16, 0.08) 0%, rgba(10, 22, 16, 0.50) 100%); pointer-events: none; }
.ag-dash-badge {
    position: absolute; top: 12px; left: 12px;
    background: rgba(14, 26, 20, 0.78);
    backdrop-filter: blur(8px);
    color: #BEF264;
    font-size: 0.69rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.05em;
    padding: 0.25rem 0.7rem; border-radius: 999px;
    border: 1px solid rgba(190, 242, 100, 0.35);
}
.ag-dash-body { padding: 1.15rem 1.25rem 1.25rem 1.25rem; display: flex; flex-direction: column; flex: 1; }
.ag-dash-title { font-family: 'Plus Jakarta Sans', sans-serif; font-size: 1.14rem; font-weight: 800; color: #F0FDF4; margin: 0 0 0.38rem 0; }
.ag-dash-desc { font-size: 0.86rem; color: var(--ag-muted); line-height: 1.54; margin: 0 0 1rem 0; flex: 1; }
.ag-dash-btn {
    display: inline-flex; align-items: center; justify-content: center; gap: 7px;
    text-decoration: none !important; width: 100%; padding: 0.62rem 1rem; border-radius: 11px;
    font-family: 'Plus Jakarta Sans', sans-serif; font-size: 0.84rem; font-weight: 700;
    color: #ECFCCB !important;
    background: rgba(34, 197, 94, 0.14);
    border: 1px solid rgba(74, 222, 128, 0.32);
    transition: all 0.24s ease;
}
.ag-dash-btn:hover {
    background: linear-gradient(135deg, #22C55E 0%, #16A34A 100%);
    color: #052E16 !important;
    border-color: #86EFAC;
    box-shadow: 0 8px 20px rgba(34, 197, 94, 0.30);
}

/* ---------- Page / Section Headers ---------- */
.ag-page-header {
    background: linear-gradient(120deg, #172B21 0%, #13251C 100%);
    border: 1px solid var(--ag-border);
    border-left: 5px solid #22C55E;
    border-radius: 18px;
    padding: 1.3rem 1.65rem;
    margin: 0.5rem 0 1.2rem 0;
    box-shadow: var(--ag-shadow-sm);
    display: flex; align-items: center; justify-content: space-between; gap: 1rem;
}
.ag-page-header-left { display: flex; align-items: center; gap: 1rem; }
.ag-header-icon {
    width: 46px; height: 46px; border-radius: 14px;
    background: linear-gradient(135deg, #14532D 0%, #22C55E 100%);
    color: #F0FDF4; display: flex; align-items: center; justify-content: center; flex-shrink: 0;
    box-shadow: 0 8px 18px rgba(34, 197, 94, 0.26);
}
.ag-page-title { font-family: 'Plus Jakarta Sans', sans-serif !important; font-size: 1.5rem !important; font-weight: 800 !important; color: #F0FDF4 !important; margin: 0 !important; line-height: 1.2; }
.ag-page-desc { font-size: 0.9rem; color: var(--ag-muted); margin: 0.2rem 0 0 0; line-height: 1.45; }
.ag-page-tag { background: rgba(190, 242, 100, 0.14); border: 1px solid rgba(190, 242, 100, 0.35); color: #D9F99D; font-size: 0.73rem; font-weight: 700; padding: 0.3rem 0.78rem; border-radius: 999px; white-space: nowrap; }

.ag-section-head { margin: 2.1rem 0 0.85rem 0; }
.ag-section-kicker { font-size: 0.72rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.09em; color: #4ADE80; margin-bottom: 0.16rem; }
.ag-section-title { font-family: 'Plus Jakarta Sans', sans-serif !important; font-size: 1.45rem !important; font-weight: 800 !important; color: #F0FDF4 !important; margin: 0 !important; }
.ag-section-sub { font-size: 0.91rem; color: var(--ag-muted); margin: 0.2rem 0 0 0; }
.ag-section-divider { height: 1px; margin: 2.4rem 0 1.4rem 0; background: linear-gradient(90deg, transparent 0%, rgba(134, 239, 172, 0.22) 20%, rgba(134, 239, 172, 0.22) 80%, transparent 100%); }

/* ---------- KPI Cards ---------- */
.ag-kpi {
    position: relative;
    background: var(--ag-surface);
    border: 1px solid var(--ag-border);
    border-radius: 18px;
    padding: 1.22rem 1.28rem 1.12rem 1.28rem;
    box-shadow: var(--ag-shadow-sm);
    overflow: hidden;
    height: 100%;
    transition: transform 0.26s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.26s ease, border-color 0.26s ease;
}
.ag-kpi::before { content: ""; position: absolute; top: 0; left: 0; right: 0; height: 4px; background: linear-gradient(90deg, #16A34A 0%, #4ADE80 60%, #BEF264 100%); }
.ag-kpi:hover { transform: translateY(-5px); box-shadow: var(--ag-shadow-md); border-color: var(--ag-border-strong); background: var(--ag-surface-elev); }
.ag-kpi-top { display: flex; align-items: center; justify-content: space-between; margin-bottom: 0.62rem; }
.ag-kpi-label { font-size: 0.73rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: var(--ag-muted); }
.ag-kpi-icon { width: 38px; height: 38px; border-radius: 11px; background: rgba(34, 197, 94, 0.14); color: #86EFAC; display: flex; align-items: center; justify-content: center; border: 1px solid rgba(74, 222, 128, 0.26); }
.ag-kpi-value { font-family: 'Plus Jakarta Sans', sans-serif; font-size: 1.92rem; font-weight: 800; color: #F0FDF4; line-height: 1.1; letter-spacing: -0.025em; }
.ag-kpi-sub { font-size: 0.79rem; color: var(--ag-muted); margin-top: 0.32rem; font-weight: 500; }

/* ---------- Crop & Vegetable Photo Cards ---------- */
.ag-crop-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 1.15rem; margin: 0.6rem 0 1.4rem 0; }
.ag-crop-card {
    background: var(--ag-surface);
    border: 1px solid var(--ag-border);
    border-radius: 18px;
    overflow: hidden;
    box-shadow: var(--ag-shadow-sm);
    display: flex; flex-direction: column;
    transition: transform 0.3s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.3s ease, border-color 0.3s ease, background 0.3s ease;
}
.ag-crop-card:hover { transform: translateY(-7px); box-shadow: var(--ag-shadow-lg); border-color: var(--ag-border-strong); background: var(--ag-surface-elev); }
.ag-crop-img-wrap { position: relative; width: 100%; height: 172px; overflow: hidden; background: #102018; }
.ag-crop-img-wrap img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform 0.55s cubic-bezier(0.22, 1, 0.36, 1); }
.ag-crop-card:hover .ag-crop-img-wrap img { transform: scale(1.09); }
.ag-crop-cat { position: absolute; top: 10px; left: 10px; background: rgba(14, 26, 20, 0.80); backdrop-filter: blur(6px); color: #BEF264; font-size: 0.66rem; font-weight: 700; letter-spacing: 0.05em; text-transform: uppercase; padding: 0.22rem 0.62rem; border-radius: 999px; border: 1px solid rgba(190, 242, 100, 0.3); }
.ag-crop-body { padding: 0.95rem 1.05rem 1.05rem 1.05rem; display: flex; flex-direction: column; flex: 1; }
.ag-crop-title-row { display: flex; align-items: center; justify-content: space-between; gap: 0.4rem; margin-bottom: 0.3rem; }
.ag-crop-name { font-family: 'Plus Jakarta Sans', sans-serif; font-size: 1.06rem; font-weight: 800; color: #F0FDF4; margin: 0; }
.ag-crop-season { font-size: 0.68rem; font-weight: 700; color: #86EFAC; background: rgba(34, 197, 94, 0.14); border: 1px solid rgba(74, 222, 128, 0.28); padding: 2px 7px; border-radius: 999px; white-space: nowrap; }
.ag-crop-desc { font-size: 0.82rem; color: var(--ag-muted); line-height: 1.48; margin: 0; flex: 1; }
.ag-crop-foot { display: flex; align-items: center; justify-content: space-between; margin-top: 0.7rem; padding-top: 0.56rem; border-top: 1px solid rgba(134, 239, 172, 0.12); font-size: 0.72rem; font-weight: 600; color: #86EFAC; }

/* ---------- Surface & Flow Cards ---------- */
.ag-surface-card {
    background: var(--ag-surface);
    border: 1px solid var(--ag-border);
    border-radius: 18px;
    padding: 1.3rem 1.4rem;
    box-shadow: var(--ag-shadow-sm);
    height: 100%;
    transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
}
.ag-surface-card:hover { transform: translateY(-4px); box-shadow: var(--ag-shadow-md); border-color: var(--ag-border-strong); }
.ag-surface-card h3 { font-size: 1.1rem !important; font-weight: 800 !important; margin: 0.25rem 0 0.42rem 0 !important; color: #F0FDF4 !important; }
.ag-surface-card p { font-size: 0.89rem; color: #BDD3C3; line-height: 1.56; margin: 0; }
.ag-tag-row { display: flex; flex-wrap: wrap; gap: 0.4rem; margin-top: 0.82rem; }
.ag-chip { display: inline-block; font-size: 0.72rem; font-weight: 600; color: #D9F99D; background: rgba(34, 197, 94, 0.14); border: 1px solid rgba(74, 222, 128, 0.26); padding: 0.2rem 0.58rem; border-radius: 999px; }

.ag-flow-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 0.95rem; margin: 0.7rem 0 1.2rem 0; }
.ag-flow-step { background: var(--ag-surface); border: 1px solid var(--ag-border); border-top: 3px solid #22C55E; border-radius: 16px; padding: 1rem 1.05rem; box-shadow: var(--ag-shadow-sm); transition: transform 0.24s ease, box-shadow 0.24s ease; }
.ag-flow-step:hover { transform: translateY(-4px); box-shadow: var(--ag-shadow-md); border-color: var(--ag-border-strong); }
.ag-flow-num { display: inline-block; font-size: 0.69rem; font-weight: 800; color: #052E16; background: #BEF264; padding: 2px 8px; border-radius: 999px; margin-bottom: 0.45rem; }
.ag-flow-step h4 { margin: 0 0 0.28rem 0 !important; font-size: 0.97rem !important; font-weight: 800 !important; color: #F0FDF4 !important; }
.ag-flow-step p { margin: 0; font-size: 0.81rem; color: var(--ag-muted); line-height: 1.45; }

/* ---------- Result Card & Preview ---------- */
.ag-result-card {
    background: linear-gradient(135deg, #14532D 0%, #166534 55%, #15803D 100%);
    border-radius: 22px;
    padding: 1.5rem 1.7rem;
    color: #FFFFFF;
    box-shadow: 0 18px 40px rgba(0, 0, 0, 0.42);
    border: 1px solid rgba(190, 242, 100, 0.45);
    margin: 0.8rem 0 1rem 0;
    display: flex; align-items: center; gap: 1.45rem;
    animation: fadeInUp 0.4s ease-out;
}
.ag-result-photo { width: 144px; height: 144px; border-radius: 16px; overflow: hidden; flex-shrink: 0; border: 3px solid rgba(190, 242, 100, 0.72); box-shadow: 0 10px 24px rgba(0, 0, 0, 0.35); background: #0D2918; }
.ag-result-photo img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform 0.5s ease; }
.ag-result-card:hover .ag-result-photo img { transform: scale(1.07); }
.ag-result-kicker { font-size: 0.73rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.09em; color: #D9F99D; margin-bottom: 0.2rem; }
.ag-result-title { font-family: 'Plus Jakarta Sans', sans-serif; font-size: 2.15rem; font-weight: 800; color: #FFFFFF; line-height: 1.1; margin: 0 0 0.34rem 0; }
.ag-result-sub { font-size: 0.91rem; color: #DCFCE7; line-height: 1.5; margin: 0; }
.ag-result-badges { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-top: 0.8rem; }
.ag-result-badge { background: rgba(14, 26, 20, 0.35); border: 1px solid rgba(255, 255, 255, 0.28); color: #F0FDF4; font-size: 0.77rem; font-weight: 600; padding: 0.26rem 0.74rem; border-radius: 999px; }

.ag-preview-card { background: var(--ag-surface); border: 1px solid var(--ag-border); border-radius: 18px; overflow: hidden; box-shadow: var(--ag-shadow-sm); height: 100%; transition: box-shadow 0.25s ease, border-color 0.25s ease; }
.ag-preview-card:hover { box-shadow: var(--ag-shadow-md); border-color: var(--ag-border-strong); }
.ag-preview-img { width: 100%; height: 192px; overflow: hidden; background: #102018; position: relative; }
.ag-preview-img img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform 0.55s ease; }
.ag-preview-card:hover .ag-preview-img img { transform: scale(1.07); }
.ag-preview-body { padding: 1rem 1.15rem 1.15rem 1.15rem; }

.ag-soil-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(118px, 1fr)); gap: 0.65rem; margin: 0.65rem 0 1rem 0; }
.ag-soil-tile { background: var(--ag-surface); border: 1px solid var(--ag-border); border-radius: 13px; padding: 0.72rem 0.8rem; text-align: center; box-shadow: var(--ag-shadow-sm); transition: transform 0.2s ease, border-color 0.2s ease; }
.ag-soil-tile:hover { transform: translateY(-2px); border-color: var(--ag-border-strong); }
.ag-soil-k { font-size: 0.68rem; font-weight: 700; text-transform: uppercase; color: var(--ag-muted); letter-spacing: 0.05em; }
.ag-soil-v { font-family: 'Plus Jakarta Sans', sans-serif; font-size: 1.24rem; font-weight: 800; color: #ECFCCB; margin-top: 0.14rem; }
.ag-soil-u { font-size: 0.67rem; color: #86A391; }

/* ---------- Buttons, Forms & Inputs ---------- */
div.stButton > button[kind="primary"],
div.stFormSubmitButton > button[kind="primary"],
div.stFormSubmitButton > button {
    background: linear-gradient(135deg, #16A34A 0%, #22C55E 100%) !important;
    color: #052E16 !important;
    border: 1px solid #86EFAC !important;
    border-radius: 12px !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-weight: 800 !important;
    padding: 0.62rem 1.25rem !important;
    box-shadow: 0 8px 22px rgba(34, 197, 94, 0.28) !important;
    transition: all 0.22s ease !important;
}
div.stButton > button[kind="primary"]:hover,
div.stFormSubmitButton > button[kind="primary"]:hover,
div.stFormSubmitButton > button:hover {
    background: linear-gradient(135deg, #22C55E 0%, #4ADE80 100%) !important;
    transform: translateY(-2px);
    box-shadow: 0 12px 28px rgba(74, 222, 128, 0.36) !important;
}
div.stButton > button[kind="secondary"] {
    background: #172B21 !important;
    color: #DCFCE7 !important;
    border: 1px solid rgba(134, 239, 172, 0.24) !important;
    border-radius: 12px !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-weight: 700 !important;
    padding: 0.56rem 1.1rem !important;
    box-shadow: var(--ag-shadow-sm) !important;
    transition: all 0.22s ease !important;
}
div.stButton > button[kind="secondary"]:hover {
    background: #1E3A2C !important;
    border-color: #4ADE80 !important;
    color: #ECFCCB !important;
    transform: translateY(-2px);
}
div[data-testid="stForm"] {
    background: var(--ag-surface) !important;
    border: 1px solid var(--ag-border) !important;
    border-radius: 20px !important;
    padding: 1.45rem 1.6rem !important;
    box-shadow: var(--ag-shadow-sm) !important;
    overflow: visible !important;
    height: auto !important;
}
div[data-testid="stNumberInput"] input,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    border-radius: 11px !important;
    border-color: #2B4A3A !important;
    background: #112019 !important;
    color: #F0FDF4 !important;
}
div[data-testid="stNumberInput"] input:focus,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus-within {
    border-color: #22C55E !important;
    box-shadow: 0 0 0 3px rgba(34, 197, 94, 0.22) !important;
}
.ag-field-hint { font-size: 0.73rem; color: #8FA897; margin: -0.35rem 0 0.55rem 0.1rem; line-height: 1.35; }
.ag-form-group-title { display: flex; align-items: center; gap: 7px; font-family: 'Plus Jakarta Sans', sans-serif; font-size: 0.87rem; font-weight: 800; color: #86EFAC; padding-bottom: 0.4rem; margin: 0.18rem 0 0.6rem 0; border-bottom: 1px solid rgba(134, 239, 172, 0.18); }

/* Tabs, alerts, expanders, dataframes */
button[data-baseweb="tab"] { font-family: 'Plus Jakarta Sans', sans-serif !important; font-weight: 700 !important; color: #9BB3A2 !important; padding: 0.58rem 1.05rem !important; border-radius: 10px 10px 0 0 !important; }
button[data-baseweb="tab"][aria-selected="true"] { color: #ECFCCB !important; background: rgba(34, 197, 94, 0.18) !important; }
div[data-testid="stExpander"] { background: var(--ag-surface) !important; border: 1px solid var(--ag-border) !important; border-radius: 16px !important; }
div[data-testid="stAlert"] { border-radius: 14px !important; border: 1px solid rgba(134, 239, 172, 0.22) !important; }
div[data-testid="stImage"] img { border-radius: 14px; border: 1px solid var(--ag-border); box-shadow: var(--ag-shadow-md); }
div[data-testid="stDataFrame"] { border-radius: 14px; overflow: hidden; border: 1px solid var(--ag-border); }

/* ---------- Floating Back-to-Top Button ---------- */
.ag-back-to-top {
    position: fixed; right: 26px; bottom: 26px; z-index: 1050;
    width: 48px; height: 48px; border-radius: 50%;
    background: linear-gradient(135deg, #16A34A 0%, #4ADE80 100%);
    color: #052E16 !important; text-decoration: none !important;
    display: flex; align-items: center; justify-content: center;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.48), 0 0 0 1px rgba(190, 242, 100, 0.45);
    transition: transform 0.25s ease, box-shadow 0.25s ease, background 0.25s ease;
}
.ag-back-to-top:hover { transform: translateY(-4px) scale(1.06); background: linear-gradient(135deg, #22C55E 0%, #BEF264 100%); }
@supports (animation-timeline: scroll()) {
    .ag-back-to-top { animation: revealBackTop linear both; animation-timeline: scroll(root block); }
}

/* ---------- Footer ---------- */
.ag-footer {
    margin-top: 2.8rem;
    background: linear-gradient(125deg, #13281E 0%, #193728 100%);
    color: #DCFCE7;
    border-radius: 22px;
    padding: 1.75rem 2.1rem;
    display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 1rem;
    border: 1px solid rgba(134, 239, 172, 0.16);
    box-shadow: 0 16px 36px rgba(0, 0, 0, 0.36);
    position: relative; overflow: hidden;
}
.ag-footer::after { content: ""; position: absolute; right: -30px; bottom: -45px; width: 180px; height: 180px; border-radius: 50%; background: radial-gradient(circle, rgba(190, 242, 100, 0.16) 0%, transparent 70%); }
.ag-footer-left { display: flex; align-items: center; gap: 0.9rem; position: relative; z-index: 1; }
.ag-footer-title { font-family: 'Plus Jakarta Sans', sans-serif; font-size: 1.06rem; font-weight: 800; color: #F0FDF4; margin: 0; }
.ag-footer-sub { font-size: 0.84rem; color: #9BB3A2; margin: 0.15rem 0 0 0; }

/* ---------- Responsive Breakpoints ---------- */
@media (max-width: 1120px) {
    .ag-dash-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .ag-crop-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .ag-flow-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 760px) {
    .ag-topnav { padding: 0.55rem 0.85rem; gap: 0.55rem; }
    .ag-topnav-links { gap: 0.25rem 0.75rem; }
    .ag-nav-link { font-size: 0.76rem; }
    .ag-hero { padding: 2.2rem 1.35rem; min-height: 360px; border-radius: 20px; }
    .ag-hero-actions { flex-direction: column; align-items: stretch; }
    .ag-cta-primary, .ag-cta-glass { justify-content: center; }
    .ag-dash-grid { grid-template-columns: 1fr; }
    .ag-crop-grid { grid-template-columns: 1fr; }
    .ag-flow-grid { grid-template-columns: 1fr; }
    .ag-result-card { flex-direction: column; text-align: center; }
    .ag-result-badges { justify-content: center; }
    .ag-page-header { flex-direction: column; align-items: flex-start; }
    .ag-back-to-top { right: 16px; bottom: 16px; width: 44px; height: 44px; }
    .main .block-container, [data-testid="stMainBlockContainer"] { padding-left: 0.85rem !important; padding-right: 0.85rem !important; }
}
</style>
"""
