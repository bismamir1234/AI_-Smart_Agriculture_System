"""
Local Crop, Hero & Dashboard Feature Image Loader.

Uses locally stored realistic photography from `assets/images/` (and checks
drop-in locations for `field.webp`) so the app works seamlessly offline
without broken image links, with graceful inline SVG fallbacks.
"""

from __future__ import annotations

import base64
from pathlib import Path
from typing import Any
from urllib.parse import quote

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "assets" / "images"

# Priority order for the aerial green farmland hero image
HERO_CANDIDATE_PATHS: list[Path] = [
    PROJECT_ROOT / "field.webp",
    IMAGES_DIR / "field.webp",
    PROJECT_ROOT / "assets" / "field.webp",
    IMAGES_DIR / "hero_farm.jpg",
]

# Featured 8 crops & vegetables gallery
FEATURED_CROPS: list[dict[str, str]] = [
    {
        "key": "tomato",
        "name": "Tomato",
        "category": "Vegetable",
        "season": "Warm Season",
        "file": "tomato.jpg",
        "dataset_note": "Agricultural Reference",
        "description": "High-value warm-season vegetable rich in vitamins; thrives in fertile, well-drained loamy soil with balanced NPK.",
    },
    {
        "key": "potato",
        "name": "Potato",
        "category": "Vegetable",
        "season": "Rabi / Cool",
        "file": "potato.jpg",
        "dataset_note": "Yield Dataset",
        "description": "World-leading tuber staple favoring cool temperatures, loose potassium-rich soil, and steady moisture control.",
    },
    {
        "key": "onion",
        "name": "Onion",
        "category": "Vegetable",
        "season": "Rabi / Kharif",
        "file": "onion.jpg",
        "dataset_note": "Yield Dataset",
        "description": "Essential bulb crop cultivated year-round across regional climates; sensitive to waterlogging and soil pH.",
    },
    {
        "key": "rice",
        "name": "Rice",
        "category": "Cereal Grain",
        "season": "Kharif",
        "file": "rice.jpg",
        "dataset_note": "Both ML Datasets",
        "description": "Primary staple grain thriving under high humidity, abundant rainfall, warm temperatures, and nitrogen-rich paddies.",
    },
    {
        "key": "wheat",
        "name": "Wheat",
        "category": "Cereal Grain",
        "season": "Rabi",
        "file": "wheat.jpg",
        "dataset_note": "Yield Dataset",
        "description": "Foundational winter cereal grain suited to moderate rainfall, cool growing phases, and nutrient-balanced loam soils.",
    },
    {
        "key": "cotton",
        "name": "Cotton",
        "category": "Cash Crop",
        "season": "Kharif",
        "file": "cotton.jpg",
        "dataset_note": "Both ML Datasets",
        "description": "Major fiber cash crop requiring sunny warm climates, black or deep alluvial soils, and well-timed irrigation.",
    },
    {
        "key": "maize",
        "name": "Maize",
        "category": "Cereal Grain",
        "season": "Kharif / Spring",
        "file": "maize.jpg",
        "dataset_note": "Both ML Datasets",
        "description": "Versatile high-yield cereal adaptable to varied rainfall and soil zones; responds strongly to nitrogen management.",
    },
    {
        "key": "mango",
        "name": "Mango",
        "category": "Fruit Crop",
        "season": "Summer Orchard",
        "file": "mango.jpg",
        "dataset_note": "Recommendation Dataset",
        "description": "Tropical orchard fruit favored by warm dry flowering periods, deep well-drained soil, and strong sunlight exposure.",
    },
]

# 6 Agriculture Dashboard Feature Cards below the Hero
DASHBOARD_MODULES: list[dict[str, str]] = [
    {
        "key": "classification",
        "title": "Crop Classification",
        "badge": "ML Benchmark",
        "file": "rice.jpg",
        "anchor": "#crop-classification",
        "cta": "Explore Classification",
        "page": "Model Performance",
        "description": "Compare Random Forest, SVM, Decision Tree, and KNN accuracy, precision, recall, F1-score, and confusion matrices.",
    },
    {
        "key": "recommendation",
        "title": "Crop Recommendation",
        "badge": "Live Predictor",
        "file": "tomato.jpg",
        "anchor": "#crop-recommendation",
        "cta": "Recommend a Crop",
        "page": "Crop Recommendation",
        "description": "Enter soil NPK, temperature, humidity, pH, and rainfall to receive an instant prediction from the trained classifier.",
    },
    {
        "key": "yield",
        "title": "Yield Prediction",
        "badge": "Regression AI",
        "file": "maize.jpg",
        "anchor": "#yield-prediction",
        "cta": "Predict Yield",
        "page": "Crop Yield Prediction",
        "description": "Forecast crop yield per hectare using pre-harvest crop, season, region, rainfall, fertilizer, and pesticide inputs.",
    },
    {
        "key": "soil",
        "title": "Soil Analysis",
        "badge": "NPK & pH",
        "file": "soil_irrigation.jpg",
        "fallback_file": "potato.jpg",
        "anchor": "#soil-analysis",
        "cta": "Analyze Soil Profile",
        "page": "Agriculture Analytics",
        "description": "Inspect nitrogen, phosphorus, potassium, and pH profiles across all 22 balanced crops with feature correlations.",
    },
    {
        "key": "weather",
        "title": "Weather Insights",
        "badge": "Climate Patterns",
        "file": "wheat.jpg",
        "anchor": "#weather-insights",
        "cta": "View Weather Data",
        "page": "Agriculture Analytics",
        "description": "Explore mean crop rainfall requirements and interactive annual rainfall versus historical yield relationships.",
    },
    {
        "key": "analytics",
        "title": "Agriculture Analytics",
        "badge": "Smart Tech & EDA",
        "file": "smart_tech.jpg",
        "fallback_file": "cotton.jpg",
        "anchor": "#analytics",
        "cta": "Open Analytics",
        "page": "Agriculture Analytics",
        "description": "Discover historical yield trends, seasonal patterns, dataset coverage, and regression actual-vs-predicted diagnostics.",
    },
]

_CATEGORY_THEME = {
    "vegetable": ("#14532D", "#22C55E", "#ECFCCB"),
    "cereal": ("#365314", "#84CC16", "#F7FEE7"),
    "grain": ("#365314", "#84CC16", "#F7FEE7"),
    "cash": ("#166534", "#4ADE80", "#F0FDF4"),
    "fruit": ("#14532D", "#16A34A", "#FEFCE8"),
    "default": ("#14532D", "#22C55E", "#DCFCE7"),
}

_CROP_TO_PHOTO_KEY: dict[str, str] = {
    "tomato": "tomato",
    "potato": "potato",
    "sweet potato": "potato",
    "onion": "onion",
    "garlic": "onion",
    "rice": "rice",
    "wheat": "wheat",
    "barley": "wheat",
    "ragi": "wheat",
    "jowar": "wheat",
    "bajra": "wheat",
    "small millets": "wheat",
    "other cereals": "wheat",
    "cotton": "cotton",
    "cotton(lint)": "cotton",
    "jute": "cotton",
    "mesta": "cotton",
    "sannhamp": "cotton",
    "maize": "maize",
    "mango": "mango",
}

EXTRA_CROP_NOTES: dict[str, str] = {
    "apple": "Temperate orchard fruit thriving in cool elevations with low humidity and balanced phosphorus.",
    "banana": "High-potassium tropical fruit crop preferring warm, humid conditions and steady rainfall.",
    "blackgram": "Nitrogen-fixing pulse legume suited to warm climates and well-drained loamy soils.",
    "chickpea": "Cool-season legume pulse tolerant of lower rainfall and neutral-to-alkaline soils.",
    "coconut": "Coastal palm crop suited to humid tropics and high rainfall (excluded from yield regressor due to nuts/ha unit).",
    "coffee": "Shade-grown highland plantation crop requiring moderate temperatures and reliable rainfall.",
    "grapes": "Perennial vine fruit thriving in warm sunny climates with high potassium & phosphorus soil.",
    "jute": "Humid-climate bast fiber crop thriving in warm alluvial river plains with high rainfall.",
    "kidneybeans": "Cool-to-moderate climate pulse crop with strong sensitivity to soil pH and drainage.",
    "lentil": "Low-rainfall cool-season pulse crop well suited for sustainable crop rotation.",
    "mothbeans": "Drought-tolerant arid-region legume suited to high heat and low rainfall.",
    "mungbean": "Short-duration warm-season pulse legume that improves soil nitrogen naturally.",
    "muskmelon": "Warm sunny cucurbit fruit favoring sandy loam soils and low-to-moderate rainfall.",
    "orange": "Citrus orchard fruit thriving in mild subtropical climates with well-drained soil.",
    "papaya": "Fast-growing tropical fruit crop preferring warm temperatures, high humidity, and fertile loam.",
    "pigeonpeas": "Deep-rooted drought-resilient pulse legume important for rainfed farming systems.",
    "pomegranate": "Hardy arid-to-semi-arid fruit shrub thriving in sunny low-rainfall environments.",
    "watermelon": "Heat-loving cucurbit fruit needing sandy loam soil, warm days, and moderate irrigation.",
}


def build_fallback_svg_uri(title: str, subtitle: str = "Smart Agriculture AI", category: str = "default") -> str:
    """Create a crisp inline SVG data URI used gracefully if a photo file is missing."""
    cat_key = next((k for k in _CATEGORY_THEME if k in category.lower()), "default")
    c1, c2, c3 = _CATEGORY_THEME[cat_key]
    safe_title = title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    safe_sub = subtitle.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 420">'
        f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/></linearGradient></defs>'
        f'<rect width="640" height="420" fill="url(#bg)"/>'
        f'<circle cx="540" cy="80" r="140" fill="rgba(255,255,255,0.09)"/>'
        f'<circle cx="110" cy="360" r="160" fill="rgba(217,249,157,0.12)"/>'
        f'<path d="M368 122C312 122 260 156 256 218C276 192 308 170 344 156C312 178 286 206 270 236'
        f'C284 240 296 242 308 240C356 232 376 182 368 122Z" fill="{c3}" opacity="0.92"/>'
        f'<text x="320" y="295" text-anchor="middle" font-family="Inter, Arial, sans-serif" '
        f'font-size="38" font-weight="800" fill="#FFFFFF">{safe_title}</text>'
        f'<text x="320" y="330" text-anchor="middle" font-family="Inter, Arial, sans-serif" '
        f'font-size="18" font-weight="600" fill="{c3}">{safe_sub}</text>'
        f'</svg>'
    )
    return "data:image/svg+xml;utf8," + quote(svg)


@st.cache_data(show_spinner=False)
def _read_image_data_uri(file_path_str: str, mtime: float) -> str | None:
    """Read an image file from disk and encode as base64 data URI (mtime invalidates cache on file drop-in)."""
    del mtime  # used purely as cache key
    path = Path(file_path_str)
    if not path.exists() or not path.is_file():
        return None
    suffix = path.suffix.lower().lstrip(".")
    mime_map = {"webp": "image/webp", "png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}
    mime = mime_map.get(suffix, "image/jpeg")
    try:
        encoded = base64.b64encode(path.read_bytes()).decode("ascii")
        return f"data:{mime};base64,{encoded}"
    except OSError:
        return None


def _load_local_uri(path: Path) -> str | None:
    if not path.exists():
        return None
    try:
        mtime = path.stat().st_mtime
    except OSError:
        return None
    return _read_image_data_uri(str(path), mtime)


def get_hero_image_info() -> tuple[str, str]:
    """Return (data_uri, source_label) preferring field.webp in project or assets/images."""
    for candidate in HERO_CANDIDATE_PATHS:
        uri = _load_local_uri(candidate)
        if uri:
            return uri, candidate.name
    return build_fallback_svg_uri("Smart Agriculture AI", "Aerial Farmland Landscape", "cereal"), "fallback"


def get_hero_image_uri() -> str:
    """Return the hero aerial farmland photo data URI."""
    uri, _ = get_hero_image_info()
    return uri


def get_crop_image_uri(crop_name: str, strict_exact: bool = False) -> tuple[str, bool]:
    """Resolve a crop name to a local photo data URI -> (data_uri, is_exact_photo)."""
    norm = crop_name.strip().lower()
    mapped_key = _CROP_TO_PHOTO_KEY.get(norm)
    if strict_exact and mapped_key != norm:
        mapped_key = None

    if mapped_key:
        for ext in ("webp", "jpg", "jpeg", "png"):
            uri = _load_local_uri(IMAGES_DIR / f"{mapped_key}.{ext}")
            if uri:
                return uri, (mapped_key == norm or (norm == "cotton(lint)" and mapped_key == "cotton"))

    return build_fallback_svg_uri(crop_name.title(), "Verified Crop Profile", norm), False


def get_featured_crops_with_uris() -> list[dict[str, Any]]:
    """Return the 8 featured crops enriched with photo data URIs and safe fallbacks."""
    items: list[dict[str, Any]] = []
    for meta in FEATURED_CROPS:
        uri = _load_local_uri(IMAGES_DIR / meta["file"])
        has_real_photo = uri is not None
        if uri is None:
            uri = build_fallback_svg_uri(meta["name"], meta["category"], meta["category"])
        items.append({**meta, "image_uri": uri, "has_real_photo": has_real_photo})
    return items


def get_dashboard_modules_with_uris() -> list[dict[str, Any]]:
    """Return the 6 dashboard feature cards enriched with local image data URIs."""
    items: list[dict[str, Any]] = []
    for meta in DASHBOARD_MODULES:
        uri = _load_local_uri(IMAGES_DIR / meta["file"])
        if uri is None and meta.get("fallback_file"):
            uri = _load_local_uri(IMAGES_DIR / meta["fallback_file"])
        has_real_photo = uri is not None
        if uri is None:
            uri = build_fallback_svg_uri(meta["title"], meta["badge"], "default")
        items.append({**meta, "image_uri": uri, "has_real_photo": has_real_photo})
    return items


def get_crop_description(crop_name: str) -> str:
    """Return a concise agronomic description for any crop name."""
    norm = crop_name.strip().lower()
    if norm == "cotton(lint)":
        norm = "cotton"
    for item in FEATURED_CROPS:
        if item["key"] == norm:
            return item["description"]
    return EXTRA_CROP_NOTES.get(
        norm,
        "Modeled agricultural crop profile analyzed directly from historical project dataset records.",
    )
