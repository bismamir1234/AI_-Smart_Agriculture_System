"""
Reusable HTML/Streamlit UI Components for Smart Agriculture AI.

Supports both a fully scrollable single-page experience (with sticky top
navigation, anchor links, scroll-reveal sections, and Back-to-Top button)
and standalone sidebar views.
"""

from __future__ import annotations

import html
from typing import Any

import streamlit as st

from ui.theme import SVG_ICONS


def _render_html(markup: str) -> None:
    """Render raw HTML safely inside Streamlit (no Markdown code-block side effects)."""
    st.html(markup)


def render_anchor(anchor_id: str) -> None:
    """Insert an invisible smooth-scroll anchor target clearing the sticky header."""
    _render_html(f'<div id="{html.escape(anchor_id)}" class="ag-anchor"></div>')


def render_divider() -> None:
    """Insert a subtle nature-inspired horizontal divider between scroll sections."""
    _render_html('<div class="ag-section-divider"></div>')


def render_sticky_navbar(links: list[tuple[str, str]]) -> None:
    """Render the glassmorphic sticky top navigation bar with animated link underlines."""
    nav_html = "".join(
        f'<a class="ag-nav-link" href="{html.escape(href)}">{html.escape(label)}</a>'
        for label, href in links
    )
    _render_html(
        f'<nav class="ag-topnav" aria-label="Primary section navigation">'
        f'<a class="ag-topnav-brand" href="#home">'
        f'<span style="display:inline-flex;transform:scale(0.82);transform-origin:left center;">{SVG_ICONS["logo"]}</span>'
        f'<span>Smart Agriculture AI</span>'
        f'</a>'
        f'<div class="ag-topnav-links">{nav_html}</div>'
        f'</nav>'
    )


def render_back_to_top() -> None:
    """Render the floating Back-to-Top anchor button fixed at bottom-right."""
    _render_html(
        f'<a href="#home" class="ag-back-to-top" title="Back to top" aria-label="Back to top">'
        f'{SVG_ICONS["arrow_up"]}'
        f'</a>'
    )


def render_sidebar_brand() -> None:
    """Render the Smart Agriculture AI SVG logo and wordmark in the sidebar."""
    _render_html(
        f'<div class="ag-brand-wrap">'
        f'<div style="flex-shrink:0;display:flex;align-items:center;">{SVG_ICONS["logo"]}</div>'
        f'<div>'
        f'<div class="ag-brand-name">Smart Agriculture AI</div>'
        f'<div class="ag-brand-sub">Precision Farming Suite</div>'
        f'</div></div>'
        f'<div class="ag-nav-label">View Mode / Pages</div>'
    )


def render_sidebar_status(items: list[tuple[str, bool, str]]) -> None:
    """Render compact live system readiness badges in the sidebar."""
    rows_html = []
    for label, ok, status_text in items:
        dot_cls = "ag-dot-ok" if ok else "ag-dot-warn"
        badge_cls = "ag-badge-ok" if ok else "ag-badge-warn"
        rows_html.append(
            f'<div class="ag-status-row">'
            f'<span><span class="ag-dot {dot_cls}"></span>{html.escape(label)}</span>'
            f'<span class="{badge_cls}">{html.escape(status_text)}</span>'
            f'</div>'
        )
    _render_html(
        f'<div class="ag-status-box">'
        f'<div class="ag-status-title">System Readiness</div>'
        f'{"".join(rows_html)}'
        f'</div>'
        f'<div class="ag-sidebar-note">'
        f'<strong>Experimental ML Notice:</strong> Predictions derive strictly from historical '
        f'datasets and trained models. Always consult local agronomists before making farming decisions.'
        f'</div>'
    )


def render_page_header(title: str, description: str, icon_key: str = "leaf", tag: str = "") -> None:
    """Render a consistent modern section/page header banner."""
    icon = SVG_ICONS.get(icon_key, SVG_ICONS["leaf"])
    tag_html = f'<div class="ag-page-tag">{html.escape(tag)}</div>' if tag else ""
    _render_html(
        f'<div class="ag-page-header ag-reveal">'
        f'<div class="ag-page-header-left">'
        f'<div class="ag-header-icon">{icon}</div>'
        f'<div>'
        f'<h2 class="ag-page-title">{html.escape(title)}</h2>'
        f'<p class="ag-page-desc">{html.escape(description)}</p>'
        f'</div></div>'
        f'{tag_html}'
        f'</div>'
    )


def render_section_heading(kicker: str, title: str, subtitle: str = "") -> None:
    """Render a crisp SaaS section heading with subtle scroll reveal."""
    sub_html = f'<p class="ag-section-sub">{html.escape(subtitle)}</p>' if subtitle else ""
    _render_html(
        f'<div class="ag-section-head ag-reveal">'
        f'<div class="ag-section-kicker">{html.escape(kicker)}</div>'
        f'<h2 class="ag-section-title">{html.escape(title)}</h2>'
        f'{sub_html}'
        f'</div>'
    )


def render_hero_banner(
    hero_uri: str,
    meta_pills: list[str],
    primary_href: str = "#dashboard",
    secondary_href: str = "#crop-recommendation",
) -> None:
    """Render the full-bleed aerial farmland hero with zoom hover and CTA buttons."""
    pills_html = "".join(
        f'<span class="ag-hero-meta-item">{SVG_ICONS["check"]}&nbsp;{html.escape(p)}</span>'
        for p in meta_pills
    )
    _render_html(
        f'<section class="ag-hero" aria-label="Smart Agriculture Hero">'
        f'<div class="ag-hero-bg" style="background-image: url(\'{hero_uri}\');"></div>'
        f'<div class="ag-hero-content">'
        f'<div class="ag-hero-pill">AI-Powered Precision Agriculture</div>'
        f'<h1 class="ag-hero-title">Smart Agriculture, <span>Smarter Decisions</span></h1>'
        f'<p class="ag-hero-subtitle">'
        f'Empowering farmers with Machine Learning, intelligent crop predictions, and data-driven agricultural insights.'
        f'</p>'
        f'<div class="ag-hero-actions">'
        f'<a href="{html.escape(primary_href)}" class="ag-cta-primary">'
        f'Explore Dashboard {SVG_ICONS["arrow_right"]}</a>'
        f'<a href="{html.escape(secondary_href)}" class="ag-cta-glass">'
        f'Analyze Your Farm</a>'
        f'</div>'
        f'<div class="ag-hero-meta">{pills_html}</div>'
        f'</div></section>'
    )


def render_dashboard_module_grid(modules: list[dict[str, Any]]) -> None:
    """Render the 6-card interactive Agriculture Dashboard grid."""
    cards: list[str] = []
    for mod in modules:
        cards.append(
            f'<article class="ag-dash-card ag-reveal">'
            f'<div class="ag-dash-img-wrap">'
            f'<img src="{mod["image_uri"]}" alt="{html.escape(mod["title"])}" loading="lazy"/>'
            f'<div class="ag-dash-img-overlay"></div>'
            f'<span class="ag-dash-badge">{html.escape(mod["badge"])}</span>'
            f'</div>'
            f'<div class="ag-dash-body">'
            f'<h3 class="ag-dash-title">{html.escape(mod["title"])}</h3>'
            f'<p class="ag-dash-desc">{html.escape(mod["description"])}</p>'
            f'<a href="{html.escape(mod["anchor"])}" class="ag-dash-btn">'
            f'{html.escape(mod["cta"])} {SVG_ICONS["arrow_right"]}</a>'
            f'</div></article>'
        )
    _render_html(f'<div class="ag-dash-grid">{"".join(cards)}</div>')


def render_kpi_card(label: str, value: str, subtitle: str, icon_key: str = "activity", delay_ms: int = 0) -> None:
    """Render a single elevated statistics card with green gradient accent."""
    icon = SVG_ICONS.get(icon_key, SVG_ICONS["activity"])
    _render_html(
        f'<div class="ag-kpi ag-reveal" style="animation-delay:{delay_ms}ms;">'
        f'<div class="ag-kpi-top">'
        f'<span class="ag-kpi-label">{html.escape(label)}</span>'
        f'<div class="ag-kpi-icon">{icon}</div>'
        f'</div>'
        f'<div class="ag-kpi-value">{html.escape(value)}</div>'
        f'<div class="ag-kpi-sub">{html.escape(subtitle)}</div>'
        f'</div>'
    )


def render_crop_gallery(crops: list[dict[str, Any]]) -> None:
    """Render the responsive 4-column realistic crop & vegetable photo card grid."""
    cards: list[str] = []
    for crop in crops:
        cards.append(
            f'<article class="ag-crop-card ag-reveal">'
            f'<div class="ag-crop-img-wrap">'
            f'<img src="{crop["image_uri"]}" alt="{html.escape(crop["name"])}" loading="lazy"/>'
            f'<span class="ag-crop-cat">{html.escape(crop["category"])}</span>'
            f'</div>'
            f'<div class="ag-crop-body">'
            f'<div class="ag-crop-title-row">'
            f'<h3 class="ag-crop-name">{html.escape(crop["name"])}</h3>'
            f'<span class="ag-crop-season">{html.escape(crop["season"])}</span>'
            f'</div>'
            f'<p class="ag-crop-desc">{html.escape(crop["description"])}</p>'
            f'<div class="ag-crop-foot">'
            f'<span>{html.escape(crop["dataset_note"])}</span>'
            f'<span style="color:#22C55E;">&#9679;</span>'
            f'</div></div></article>'
        )
    _render_html(f'<div class="ag-crop-grid">{"".join(cards)}</div>')


def render_result_card(
    kicker: str,
    title: str,
    subtitle: str,
    image_uri: str,
    image_alt: str,
    badges: list[str] | None = None,
) -> None:
    """Render a premium forest-green prediction result card with crop photography."""
    badges_html = ""
    if badges:
        badges_html = '<div class="ag-result-badges">' + "".join(
            f'<span class="ag-result-badge">{html.escape(b)}</span>' for b in badges
        ) + '</div>'
    _render_html(
        f'<div class="ag-result-card">'
        f'<div class="ag-result-photo">'
        f'<img src="{image_uri}" alt="{html.escape(image_alt)}"/>'
        f'</div>'
        f'<div style="flex:1;min-width:0;">'
        f'<div class="ag-result-kicker">{html.escape(kicker)}</div>'
        f'<div class="ag-result-title">{html.escape(title)}</div>'
        f'<p class="ag-result-sub">{html.escape(subtitle)}</p>'
        f'{badges_html}'
        f'</div></div>'
    )


def render_soil_tiles(tiles: list[tuple[str, str, str]]) -> None:
    """Render a compact responsive grid of input snapshot tiles."""
    items = "".join(
        f'<div class="ag-soil-tile">'
        f'<div class="ag-soil-k">{html.escape(k)}</div>'
        f'<div class="ag-soil-v">{html.escape(v)}</div>'
        f'<div class="ag-soil-u">{html.escape(u)}</div>'
        f'</div>'
        for k, v, u in tiles
    )
    _render_html(f'<div class="ag-soil-grid">{items}</div>')


def render_surface_card(kicker: str, title: str, body_html: str, chips: list[str] | None = None) -> None:
    """Render an elevated white information/module card."""
    chips_html = ""
    if chips:
        chips_html = '<div class="ag-tag-row">' + "".join(
            f'<span class="ag-chip">{html.escape(c)}</span>' for c in chips
        ) + '</div>'
    _render_html(
        f'<div class="ag-surface-card ag-reveal">'
        f'<div class="ag-section-kicker">{html.escape(kicker)}</div>'
        f'<h3>{html.escape(title)}</h3>'
        f'<p>{body_html}</p>'
        f'{chips_html}'
        f'</div>'
    )


def render_crop_preview_card(crop_name: str, image_uri: str, description: str, note: str, is_exact: bool) -> None:
    """Render the live selected-crop photograph preview card on the Yield page."""
    badge = "Field Photography" if is_exact else "Crop Reference"
    _render_html(
        f'<div class="ag-preview-card">'
        f'<div class="ag-preview-img">'
        f'<img src="{image_uri}" alt="{html.escape(crop_name)}"/>'
        f'<span class="ag-crop-cat">{badge}</span>'
        f'</div>'
        f'<div class="ag-preview-body">'
        f'<div class="ag-crop-title-row">'
        f'<h3 class="ag-crop-name" style="margin:0;">{html.escape(crop_name)}</h3>'
        f'<span class="ag-crop-season">Selected Crop</span>'
        f'</div>'
        f'<p class="ag-crop-desc" style="margin-top:0.35rem;">{html.escape(description)}</p>'
        f'<div class="ag-crop-foot"><span>{html.escape(note)}</span></div>'
        f'</div></div>'
    )


def render_footer() -> None:
    """Render the polished leaf-themed footer at the bottom of the page."""
    _render_html(
        f'<footer class="ag-footer ag-reveal">'
        f'<div class="ag-footer-left">'
        f'<div style="flex-shrink:0;display:flex;align-items:center;">{SVG_ICONS["logo"]}</div>'
        f'<div>'
        f'<div class="ag-footer-title">AI Smart Agriculture Prediction System</div>'
        f'<div class="ag-footer-sub">Empowering Smarter Agriculture Through Machine Learning</div>'
        f'</div></div>'
        f'</footer>'
    )
