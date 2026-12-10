# V3_INTERLEAVE_UNIFIED_HEADINGS
"""print_unified_systems.py (V2) — Ashtakavarga Interpretation, KP Strongly Applicable,
Complete BNN (6 modules), Complete Western (5 modules) & Research Yogas print engine.
"""
from __future__ import annotations
# ANTHARYAAMI_CONSOLIDATED_FILE_CHECK_V1
def _anth_is_consolidated_py(_p):
    try:
        import runtime_core as _rc_chk
        return bool(_rc_chk.is_consolidated_file(_p))
    except Exception:
        return False

import base64
import datetime
import html
import importlib.util
import io
import math
from pathlib import Path
import tkinter as tk
from tkinter import ttk

_BNN_MOD = None
_WEST_MOD = None
_KP_MOD = None
_KP_DB = None

RASHIS = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces",
]
RASHI_SHORTS = ["Ari", "Tau", "Gem", "Can", "Leo", "Vir", "Lib", "Sco", "Sag", "Cap", "Aqu", "Pis"]
SEVEN_PLANETS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

BAV_CLASSICAL_0_8 = {
    8: "Peak prosperity, royal favour, high honour, and effortless fulfilment.",
    7: "Material comforts, pleasure, warmth, and strong financial/social support.",
    6: "Reaps the full fruit of efforts; steady self-earned growth and respect.",
    5: "Overcomes barriers and adapts smoothly to challenges; constructive gains.",
    4: "Balanced mix of happiness and sorrow; sails steadily with moderate effort.",
    3: "Disturbs balance in health, relationships, or finances; requires patience.",
    2: "Obstacles, friction, delays, and extra exertion before results manifest.",
    1: "Heavy struggle, anxiety, or setbacks in this planet's significations.",
    0: "Severe affliction or depletion; exercise maximum caution during transits.",
}

HOUSE_MANSAGARI_THEMES = {
    1: "Self, vitality, physical constitution, personality, and overall life direction",
    2: "Accumulated wealth, family harmony, speech, and ancestral assets",
    3: "Courage, initiative, siblings, communication, and short journeys",
    4: "Home, mother, landed property, vehicles, and inner peace",
    5: "Intellect, children, creative merit (Purva Punya), and speculation",
    6: "Victory over rivals, health resilience, service, and debt resolution",
    7: "Marriage, business partnerships, public dealings, and spouse",
    8: "Longevity, transformation, occult research, and unearned/joint resources",
    9: "Fortune (Bhagya), father, higher learning, dharma, and long travel",
    10: "Career stature, authority, public reputation, and karma",
    11: "Income, financial gains, elder siblings, and fulfilment of desires",
    12: "Expenditure, foreign connections, isolation, sleep, and liberation",
}

UNIFIED_OPTION_KEYS = (
    "inc_vedic_dosha_remedies",
    "inc_bhava_chalit",
    "inc_sudarshana_chakra",
    "inc_dasha_5level",
    "inc_uniform_30_running",
    "inc_tajaka_analysis",
    "inc_ashtakavarga_interp",
    "inc_exact_date",
    "inc_research_yogas",
    "inc_kp_cusp_rulings",
    "inc_kp_planet_strong",
    "inc_kp_running_dba",
    "inc_bnn_positions",
    "inc_bnn_yogas_audit",
    "inc_bnn_linkages",
    "inc_bnn_life_domains",
    "inc_bnn_gochar",
    "inc_bnn_progressions",
    "inc_west_natal",
    "inc_west_cusps_temp",
    "inc_west_aspects",
    "inc_west_progressions",
    "inc_west_acg",
    "inc_num_profile",
    "inc_num_loshu",
    "inc_num_pythagorean",
    "inc_num_timing",
    "inc_panchang_daily",
    "inc_panchang_monthly_cal",
    "inc_panchang_muhurta",
)


def _load_sibling_module(filename: str, mod_name: str, existing_sys_key: str | None = None):
    import sys as _sys, traceback as _tb
    if existing_sys_key and _sys.modules.get(existing_sys_key) is not None:
        return _sys.modules[existing_sys_key]
    if _sys.modules.get(mod_name) is not None:
        return _sys.modules[mod_name]
    try:
        import startup_lazy_loader as _sll_u
        _lm_u, _ = _sll_u.load_lazy_module(filename, existing_sys_key or mod_name)
        if _lm_u is not None:
            return _lm_u
    except Exception:
        pass
    cands = [
        Path(__file__).resolve().parent / filename,
        Path(_sys.executable).resolve().parent / filename,
        Path.cwd() / filename,
    ]
    meipass = getattr(_sys, "_MEIPASS", None)
    if meipass:
        cands.append(Path(meipass) / filename)
    fp = next((p for p in cands if (p.is_file() or _anth_is_consolidated_py(p))), None)
    if fp is None:
        return None
    spec = importlib.util.spec_from_file_location(mod_name, str(fp))
    if spec is None or spec.loader is None:
        return None
    mod = importlib.util.module_from_spec(spec)
    # CRITICAL: register in sys.modules BEFORE exec_module so @dataclass + future annotations work
    _sys.modules[mod_name] = mod
    if existing_sys_key:
        _sys.modules[existing_sys_key] = mod
    try:
        spec.loader.exec_module(mod)
        return mod
    except Exception as exc:
        _sys.modules.pop(mod_name, None)
        if existing_sys_key and _sys.modules.get(existing_sys_key) is mod:
            _sys.modules.pop(existing_sys_key, None)
        print(f"[print_unified_systems] Failed loading {filename}: {exc}\n{_tb.format_exc()}")
        return None


def _get_bnn_mod():
    global _BNN_MOD
    if _BNN_MOD is None:
        _BNN_MOD = _load_sibling_module("BNN.py", "anth_bnn_print_mod", existing_sys_key="bnn_astrology_gui") or False
    return _BNN_MOD if _BNN_MOD else None


def _get_west_mod():
    global _WEST_MOD
    if _WEST_MOD is None:
        _WEST_MOD = _load_sibling_module("Western-Astrology.py", "anth_west_print_mod", existing_sys_key="western_astrology_gui") or False
    return _WEST_MOD if _WEST_MOD else None



def _get_kp_bundle(chart: dict, options: dict):
    try:
        from print_manager import _prepare_kp_print_bundle
        return _prepare_kp_print_bundle(chart, options)
    except Exception:
        return None


def _loc_html(snippet: str, lang: str) -> str:
    if not snippet or not lang or lang == "English":
        return snippet
    try:
        import lang_pack_runtime as _lpr
        return _lpr.tr_html(snippet, lang=lang)
    except Exception:
        return snippet


def _palette_and_font(options: dict) -> tuple[dict, str]:
    try:
        from print_manager import get_appearance_settings, COLOR_THEMES
        cfg = get_appearance_settings()
        pal = dict(COLOR_THEMES.get(options.get("color_theme") or cfg["print_color_theme"], cfg["palette"]))
        fam = options.get("font_family") or cfg["print_font_family"] or "Segoe UI"
        return pal, fam
    except Exception:
        return {
            "primary": "#10345c", "secondary": "#075985", "accent": "#d97724",
            "table_header_bg": "#e3ecf5", "highlight_bg": "#fff2cc",
            "strong_bg": "#e6f7ec", "text_color": "#111111",
        }, "Segoe UI"


# =============================================================================
# 1. PRINT DIALOG UI & OPTION WIRING HELPERS (CALLED BY print_manager.py)
# =============================================================================

def init_unified_dialog_vars(dlg) -> None:
    meta = dlg.chart.get("meta")
    for k in UNIFIED_OPTION_KEYS:
        setattr(dlg, f"{k}_var", tk.BooleanVar(value=(k == "inc_ashtakavarga_interp")))
    dlg.kp_strong_only_var = tk.BooleanVar(value=False)
    raw_g = str(getattr(meta, "gender", "Male") or "Male").strip().lower()
    dlg.bnn_gender_var = tk.StringVar(value=("Female" if raw_g.startswith("f") else "Male"))
    dlg.west_house_system_var = tk.StringVar(value="Placidus")
    dlg.west_acg_city_var = tk.StringVar(value="Birth Location")
    dlg._west_acg_custom_places = {}  # PRINT_WEST_ACG_PLACES_CATALOG_V1
    dlg.panchang_muhurta_event_var = tk.StringVar(value="Vivaha (Marriage / Wedding)")
    _num_def_dt = datetime.date.today().strftime("%Y-%m-%d")
    _num_def_dc = True
    try:
        _host_nws = getattr(dlg.master, "numerology_workspace", None)
        if _host_nws is not None:
            _num_def_dt = str(_host_nws.target_date_var.get() or _num_def_dt).strip()
            _num_def_dc = bool(_host_nws.loshu_inc_dc_var.get())
    except Exception:
        pass
    dlg.num_forecast_date_var = tk.StringVar(value=_num_def_dt)
    dlg.num_inc_dc_var = tk.BooleanVar(value=_num_def_dc)
    _now_y = datetime.datetime.now().year
    dlg.annual_year_var = tk.IntVar(value=_now_y)
    dlg.running_years_var = tk.StringVar(value="1.0")
    dlg.node_direction_var = tk.StringVar(value="Forward")
    dlg.sudarshana_preset_var = tk.StringVar(value="Classic (Lagna / Chandra / Surya)")


def attach_unified_dialog_controls(dlg, chk_grid: ttk.Frame) -> None:
    """LAYMAN_FIRST_UNIFIED_DIALOG_V1 — Technical unified sections (41..62); layman items live in Part I."""
    next_row = max(42, chk_grid.grid_size()[1])
    wrap = ttk.Frame(chk_grid)
    wrap.grid(row=next_row, column=0, columnspan=2, sticky="ew", pady=(6, 4))

    # --- Additional Vedic Technical Reports ---
    ttk.Separator(wrap, orient="horizontal").pack(fill=tk.X, pady=(4, 4))
    ved_bar = ttk.Frame(wrap)
    ved_bar.pack(fill=tk.X, pady=(0, 2))
    ttk.Label(
        ved_bar, text="—— Additional Vedic Technical Reports ——",
        font=("Segoe UI", 9, "italic", "bold"), foreground="#10345c",
    ).pack(side=tk.LEFT)
    ttk.Label(ved_bar, text="  Annual Year (Varshaphal/TP/Tajaka/Exact Date):").pack(side=tk.LEFT, padx=(8, 3))
    ttk.Spinbox(ved_bar, from_=1800, to=2400, textvariable=dlg.annual_year_var, width=5).pack(side=tk.LEFT)

    ttk.Checkbutton(wrap, text="41. Bhava Chalit (Cuspal ±15°) Chart (SVG) & Shifted Planets Table", variable=dlg.inc_bhava_chalit_var).pack(anchor=tk.W, pady=1)

    sud_row = ttk.Frame(wrap)
    sud_row.pack(fill=tk.X, pady=1)
    ttk.Checkbutton(sud_row, text="42. Sudarshana Chakra — 3-Ring Clockwise Chart (SVG) — Preset:", variable=dlg.inc_sudarshana_chakra_var).pack(side=tk.LEFT)
    ttk.Combobox(sud_row, textvariable=dlg.sudarshana_preset_var, values=["Classic (Lagna / Chandra / Surya)", "Lagna / Navamsa (D9) / Transit"], state="readonly", width=29).pack(side=tk.LEFT, padx=6)

    ttk.Checkbutton(wrap, text="43. Current Running 5-Level Vimshottari Dasha Stack (MD → AD → PD → Sookshma → Prana)", variable=dlg.inc_dasha_5level_var).pack(anchor=tk.W, pady=1)

    run30_row = ttk.Frame(wrap)
    run30_row.pack(fill=tk.X, pady=1)
    ttk.Checkbutton(run30_row, text="44. 30° Running Chart (Uniform Progression) — Years:", variable=dlg.inc_uniform_30_running_var).pack(side=tk.LEFT)
    ttk.Entry(run30_row, textvariable=dlg.running_years_var, width=5).pack(side=tk.LEFT, padx=4)
    ttk.Label(run30_row, text="Rahu/Ketu:").pack(side=tk.LEFT, padx=(4, 2))
    ttk.Combobox(run30_row, textvariable=dlg.node_direction_var, values=["Forward", "Backward"], state="readonly", width=9).pack(side=tk.LEFT)

    ttk.Checkbutton(wrap, text="45. Tajaka Neelakanthi Annual Analysis — Muntha, Pancha-Adhikaris, Varsheshwara & Yogas", variable=dlg.inc_tajaka_analysis_var).pack(anchor=tk.W, pady=1)
    ttk.Checkbutton(wrap, text="46. Ashtakavarga Interpretation — Wealth Ratios, 12-House Mansagari, Life Arc, BAV 0–8 & Gochara", variable=dlg.inc_ashtakavarga_interp_var).pack(anchor=tk.W, pady=1)

    # --- Additional KP Technical Reports ---
    ttk.Separator(wrap, orient="horizontal").pack(fill=tk.X, pady=(8, 4))
    ttk.Label(
        wrap, text="—— Additional KP Technical Reports ——",
        font=("Segoe UI", 9, "italic", "bold"), foreground="#176b87",
    ).pack(anchor=tk.W, pady=(0, 2))

    ttk.Checkbutton(wrap, text="47. KP Live Cusp Sub-Lord Rulings (Cusps I, VII, IX, X), Conjunctions, Hindu Aspects & Rahu/Ketu Agents", variable=dlg.inc_kp_cusp_rulings_var).pack(anchor=tk.W, pady=1)
    ttk.Checkbutton(wrap, text="48. KP Planet-by-Planet Strongly Applicable CSV Indications (STRONG Only)", variable=dlg.inc_kp_planet_strong_var).pack(anchor=tk.W, pady=1)
    ttk.Checkbutton(wrap, text="49. KP Running DBAS Cabinet (Maha–Bhukti–Antara–Sookshma) & Strongly Activated Events", variable=dlg.inc_kp_running_dba_var).pack(anchor=tk.W, pady=1)

    # --- BNN Technical Reports (BNN Life Domains is in Part I #7) ---
    ttk.Separator(wrap, orient="horizontal").pack(fill=tk.X, pady=(8, 4))
    bnn_bar = ttk.Frame(wrap)
    bnn_bar.pack(fill=tk.X, pady=(0, 2))
    ttk.Label(
        bnn_bar, text="—— Bhrigu Nandi Nadi Technical Modules (BNN Life Domains is in Part I #7) ——",
        font=("Segoe UI", 9, "italic", "bold"), foreground="#7c2d12",
    ).pack(side=tk.LEFT)
    ttk.Label(bnn_bar, text="  Gender:").pack(side=tk.LEFT, padx=(8, 2))
    ttk.Combobox(bnn_bar, textvariable=dlg.bnn_gender_var, values=["Male", "Female"], state="readonly", width=8).pack(side=tk.LEFT)
    bnn_vars = (
        dlg.inc_bnn_positions_var, dlg.inc_bnn_yogas_audit_var, dlg.inc_bnn_linkages_var,
        dlg.inc_bnn_life_domains_var, dlg.inc_bnn_gochar_var, dlg.inc_bnn_progressions_var,
    )
    ttk.Button(bnn_bar, text="All BNN", width=8, command=lambda: [v.set(True) for v in bnn_vars]).pack(side=tk.LEFT, padx=(8, 2))
    ttk.Button(bnn_bar, text="None", width=6, command=lambda: [v.set(False) for v in bnn_vars]).pack(side=tk.LEFT)

    ttk.Checkbutton(wrap, text="50. BNN 1 — Rashi Chart (SVG), Planetary Positions, Directional Trines & Parivartana", variable=dlg.inc_bnn_positions_var).pack(anchor=tk.W, pady=1)
    ttk.Checkbutton(wrap, text="51. BNN 2 — Special Yogas, 6-Step Audit, Marriage Diagnostic & R.G. Rao Sibling Count", variable=dlg.inc_bnn_yogas_audit_var).pack(anchor=tk.W, pady=1)
    ttk.Checkbutton(wrap, text="52. BNN 3 — Nadi Linkages & Degree-Wise Karmic Chains (All 9 Karakas)", variable=dlg.inc_bnn_linkages_var).pack(anchor=tk.W, pady=1)
    ttk.Checkbutton(wrap, text="53. BNN 5 — Gochar: Current Slow Transits (Jupiter, Saturn, Rahu, Ketu)", variable=dlg.inc_bnn_gochar_var).pack(anchor=tk.W, pady=1)
    ttk.Checkbutton(wrap, text="54. BNN 6 — 12-Year Jupiter & 30-Year Saturn Progression Cycles (Ages 1–84)", variable=dlg.inc_bnn_progressions_var).pack(anchor=tk.W, pady=1)

    # --- Western Complete Reports (5 Modules) ---
    ttk.Separator(wrap, orient="horizontal").pack(fill=tk.X, pady=(8, 4))
    west_bar = ttk.Frame(wrap)
    west_bar.pack(fill=tk.X, pady=(0, 2))
    ttk.Label(
        west_bar, text="—— Western Astrology & Astrocartography (Western Tab — All 5 Reports) ——",
        font=("Segoe UI", 9, "italic", "bold"), foreground="#1d4ed8",
    ).pack(side=tk.LEFT)
    ttk.Label(west_bar, text="  Houses:").pack(side=tk.LEFT, padx=(6, 2))
    ttk.Combobox(west_bar, textvariable=dlg.west_house_system_var, values=["Placidus", "Koch", "Whole Sign", "Equal House", "Campanus", "Regiomontanus", "Porphyry"], state="readonly", width=11).pack(side=tk.LEFT)
    ttk.Label(west_bar, text="  ACG:").pack(side=tk.LEFT, padx=(6, 2))
    west_acg_cb = ttk.Combobox(
        west_bar, textvariable=dlg.west_acg_city_var,
        values=["Birth Location", "New York, USA", "London, UK", "New Delhi, India", "Mumbai, India", "Hyderabad, India", "Bengaluru, India", "Dubai, UAE", "Singapore", "Tokyo, Japan", "Sydney, Australia", "Toronto, Canada"],
        state="readonly", width=16,
    )
    west_acg_cb.pack(side=tk.LEFT)

    def _pick_print_west_acg_place():
        try:
            import places_catalog_manager as _pcm_p
            cur_v = (dlg.west_acg_city_var.get() or "").strip()
            ic = cur_v.rsplit(",", 1)[-1].strip() if "," in cur_v else "India"
            picked = _pcm_p.open_place_search_dialog(dlg, initial_country=ic or "India", initial_place="")
            if picked is not None:
                lbl = (picked.get("label") or f"{picked.get('place', '')}, {picked.get('country', '')}").strip(", ")
                if not hasattr(dlg, "_west_acg_custom_places"):
                    dlg._west_acg_custom_places = {}
                dlg._west_acg_custom_places[lbl] = (float(picked["latitude"]), float(picked["longitude"]))
                vals = list(west_acg_cb["values"])
                if lbl not in vals:
                    west_acg_cb["values"] = [vals[0], lbl] + vals[1:] if vals else [lbl]
                dlg.west_acg_city_var.set(lbl)
        except Exception:
            pass

    ttk.Button(west_bar, text="🔍", width=3, command=_pick_print_west_acg_place).pack(side=tk.LEFT, padx=(2, 2))
    west_vars = (
        dlg.inc_west_natal_var, dlg.inc_west_cusps_temp_var, dlg.inc_west_aspects_var,
        dlg.inc_west_progressions_var, dlg.inc_west_acg_var,
    )
    ttk.Button(west_bar, text="All Western", width=10, command=lambda: [v.set(True) for v in west_vars]).pack(side=tk.LEFT, padx=(6, 2))
    ttk.Button(west_bar, text="None", width=6, command=lambda: [v.set(False) for v in west_vars]).pack(side=tk.LEFT)

    ttk.Checkbutton(wrap, text="55. Western 1 — Tropical Natal Wheel (SVG), Outer Bodies, Chiron, Lilith & Essential Dignities", variable=dlg.inc_west_natal_var).pack(anchor=tk.W, pady=1)
    ttk.Checkbutton(wrap, text="56. Western 2 — 12 House Cusps & Element / Modality / Hemisphere Temperament (SVG Bars)", variable=dlg.inc_west_cusps_temp_var).pack(anchor=tk.W, pady=1)
    ttk.Checkbutton(wrap, text="57. Western 3 — Ptolemaic/Keplerian Aspect Matrix Grid (SVG) & Complete Aspectarian", variable=dlg.inc_west_aspects_var).pack(anchor=tk.W, pady=1)
    ttk.Checkbutton(wrap, text="58. Western 4 — Secondary Progressions & Solar Arc Directions (Bi-Wheel SVG + Aspects)", variable=dlg.inc_west_progressions_var).pack(anchor=tk.W, pady=1)
    ttk.Checkbutton(wrap, text="59. Western 5 — Astrocartography (ACG) World Map (SVG) & Relocation Analysis", variable=dlg.inc_west_acg_var).pack(anchor=tk.W, pady=1)

    # --- Panchang & Muhurta Reports (Tab 11) ---
    ttk.Separator(wrap, orient="horizontal").pack(fill=tk.X, pady=(8, 4))
    pm_bar = ttk.Frame(wrap)
    pm_bar.pack(fill=tk.X, pady=(0, 2))
    ttk.Label(
        pm_bar, text="—— Panchang Calendar & Automated Muhurta (Tab 11) ——",
        font=("Segoe UI", 9, "italic", "bold"), foreground="#0f766e",
    ).pack(side=tk.LEFT)
    ttk.Label(pm_bar, text="  Muhurta:").pack(side=tk.LEFT, padx=(6, 2))
    ttk.Combobox(
        pm_bar, textvariable=dlg.panchang_muhurta_event_var,
        values=[
            "Vivaha (Marriage / Wedding)",
            "Griha Pravesh (Housewarming — New Home Entry)",
            "Vyapara Arambha (New Business / Shop / Office Opening)",
            "Namakarana (Baby Naming Ceremony)",
            "Annaprashana (First Solid Food / Rice Feeding)",
            "Upanayana (Sacred Thread / Yajnopavita)",
            "Bhumi Pujan / Shilanyas (Foundation Stone Laying)",
            "Vahana Kraya (Vehicle / Car Purchase & Delivery)",
            "Yatra / Videsha Gamana (Auspicious Travel / Foreign Trip)",
        ],
        state="readonly", width=26,
    ).pack(side=tk.LEFT)

    ttk.Checkbutton(wrap, text="60. Panchang 1 — Daily Panchang, Choghadiya & 24 Planetary Horas", variable=dlg.inc_panchang_daily_var).pack(anchor=tk.W, pady=1)
    ttk.Checkbutton(wrap, text="61. Panchang 2 — Monthly Panchang Calendar + Festivals Listed Below", variable=dlg.inc_panchang_monthly_cal_var).pack(anchor=tk.W, pady=1)
    ttk.Checkbutton(wrap, text="62. Panchang 3 — Automated Muhurta Picker Shortlist (Next 90 Days)", variable=dlg.inc_panchang_muhurta_var).pack(anchor=tk.W, pady=1)

    if hasattr(dlg, "print_model_combo"):
        user_models = sorted(dlg._read_print_models().keys()) if hasattr(dlg, "_read_print_models") else []
        clean_models = [
            "Layman Client Report (Basic + D1/D9 + Predictions)",
            "Quick Summary",
            "Full Horoscope",
            "Chronological Life Report (All Systems)",
            "Vedic Complete Report (All 18 Vargas + All Vedic Modules)",
            "All Systems (Vedic + BNN + KP + Western)",
            "Ashtakavarga Complete Report",
            "KP Complete Report",
            "BNN Complete Report",
            "Western & Astrocartography Complete Report",
            "Numerology Complete Report",
            "Divisional Focus",
            "Strength & Dasha",
            "Custom",
        ]
        for um in user_models:
            if um not in clean_models:
                clean_models.append(um)
        dlg.print_model_combo["values"] = clean_models


def collect_unified_dialog_options(dlg) -> dict:
    out = {k: bool(getattr(dlg, f"{k}_var").get()) for k in UNIFIED_OPTION_KEYS if hasattr(dlg, f"{k}_var")}
    if hasattr(dlg, "kp_strong_only_var"):
        out["kp_strong_only"] = bool(dlg.kp_strong_only_var.get())
    if hasattr(dlg, "bnn_gender_var"):
        out["bnn_gender"] = dlg.bnn_gender_var.get()
    if hasattr(dlg, "west_house_system_var"):
        out["west_house_system"] = dlg.west_house_system_var.get()
    if hasattr(dlg, "west_acg_city_var"):
        out["west_acg_city"] = dlg.west_acg_city_var.get()
        _w_cust = getattr(dlg, "_west_acg_custom_places", {}) or {}
        if out["west_acg_city"] in _w_cust:
            out["west_acg_lat"], out["west_acg_lon"] = _w_cust[out["west_acg_city"]]
    if hasattr(dlg, "panchang_muhurta_event_var"):
        out["panchang_muhurta_event"] = dlg.panchang_muhurta_event_var.get()
    if hasattr(dlg, "num_forecast_date_var"):
        out["num_forecast_date"] = dlg.num_forecast_date_var.get().strip()
    if hasattr(dlg, "num_inc_dc_var"):
        out["num_inc_dc"] = bool(dlg.num_inc_dc_var.get())
    if hasattr(dlg, "annual_year_var"):
        try:
            _ay = int(dlg.annual_year_var.get())
            out["varshaphal_year"] = _ay
            out["tithi_pravesha_year"] = _ay
            out["exact_date_year"] = _ay
        except Exception:
            pass
    if hasattr(dlg, "running_years_var"):
        try:
            out["running_years"] = float(dlg.running_years_var.get())
        except Exception:
            out["running_years"] = 1.0
    if hasattr(dlg, "node_direction_var"):
        out["node_direction"] = dlg.node_direction_var.get()
    if hasattr(dlg, "sudarshana_preset_var"):
        out["sudarshana_preset"] = dlg.sudarshana_preset_var.get()
    return out


def set_all_unified_dialog_vars(dlg, flag: bool) -> None:
    for k in UNIFIED_OPTION_KEYS:
        v = getattr(dlg, f"{k}_var", None)
        if v is not None:
            v.set(bool(flag))


def apply_unified_model_sections(dlg, sections: dict) -> None:
    for k in UNIFIED_OPTION_KEYS:
        v = getattr(dlg, f"{k}_var", None)
        if v is not None:
            v.set(bool(sections.get(k, False)))
    if "kp_strong_only" in sections and hasattr(dlg, "kp_strong_only_var"):
        dlg.kp_strong_only_var.set(bool(sections["kp_strong_only"]))


def get_builtin_unified_model(name: str, all_vargas: list[str], has_notes: bool) -> dict | None:
    if name == "Layman Client Report (Basic + D1/D9 + Predictions)":
        return {
            "vargas": ["D1", "D9"],
            "sections": {
                "inc_toc_page": True,
                "inc_basic": True,
                "inc_general_predictions": True,
                "inc_vedic_dosha_remedies": True,
                "inc_bphs_yogas": True,
                "inc_research_yogas": True,
                "inc_chronological_life_report": True,
                "inc_research_remedies": True,
                "inc_bnn_life_domains": True,
                "inc_kp_events_scan": True,
                "inc_num_profile": True,
                "inc_num_loshu": True,
                "inc_notes": has_notes,
            },
            "cover": True,
        }
    if name == "All Systems (Vedic + BNN + KP + Western)":
        all_keys = (
            "inc_toc_page", "inc_basic", "inc_graha", "inc_bcp", "inc_shadbala", "inc_bhavabala",
            "inc_ashtakavarga", "inc_dasha", "inc_shodashavarga", "inc_arudha",
            "inc_bphs_yogas", "inc_general_predictions", "inc_notes",
            "inc_shadbala_chart", "inc_bhavabala_chart", "inc_ashtakavarga_chart",
            "inc_bcp_chart", "inc_dasha_timeline", "inc_varga_heatmap",
            "inc_dasha_full_vimshottari", "inc_dasha_full_yogini",
            "inc_dasha_full_chara", "inc_dasha_full_ashtottari",
            "inc_kp_charts_profile", "inc_kp_planets_cusps",
            "inc_kp_significators_rp", "inc_kp_dasa", "inc_kp_events_scan",
            "inc_varshaphal", "inc_tithi_pravesha", "inc_navatara",
            "inc_running_chart", "inc_nakshatra_cycle",
            *UNIFIED_OPTION_KEYS,
        )
        secs = {k: True for k in all_keys}
        secs["kp_strong_only"] = False
        return {"vargas": list(all_vargas), "sections": secs, "cover": True}

    if name == "Vedic Complete Report (All 18 Vargas + All Vedic Modules)":
        ved_keys = (
            "inc_toc_page", "inc_basic", "inc_graha", "inc_bcp", "inc_shadbala", "inc_bhavabala",
            "inc_ashtakavarga", "inc_dasha", "inc_shodashavarga", "inc_arudha",
            "inc_bphs_yogas", "inc_general_predictions", "inc_notes",
            "inc_shadbala_chart", "inc_bhavabala_chart", "inc_ashtakavarga_chart",
            "inc_bcp_chart", "inc_dasha_timeline", "inc_varga_heatmap",
            "inc_dasha_full_vimshottari", "inc_dasha_full_yogini",
            "inc_dasha_full_chara", "inc_dasha_full_ashtottari",
            "inc_varshaphal", "inc_tithi_pravesha", "inc_navatara",
            "inc_running_chart", "inc_nakshatra_cycle",
            "inc_vedic_dosha_remedies", "inc_bhava_chalit", "inc_sudarshana_chakra",
            "inc_dasha_5level", "inc_uniform_30_running", "inc_tajaka_analysis",
            "inc_ashtakavarga_interp", "inc_exact_date", "inc_research_yogas",
        )
        secs = {k: True for k in ved_keys}
        secs["inc_notes"] = has_notes
        return {"vargas": list(all_vargas), "sections": secs, "cover": True}

    if name == "Numerology Complete Report":
        return {
            "vargas": ["D1"],
            "sections": {
                "inc_toc_page": True, "inc_basic": True,
                "inc_num_profile": True, "inc_num_loshu": True,
                "inc_num_pythagorean": True, "inc_num_timing": True,
                "inc_notes": has_notes,
            },
            "cover": True,
        }

    if name == "Ashtakavarga Complete Report":
        return {
            "vargas": ["D1", "D9"],
            "sections": {
                "inc_toc_page": True, "inc_basic": True, "inc_graha": True,
                "inc_ashtakavarga": True, "inc_ashtakavarga_chart": True,
                "inc_ashtakavarga_interp": True, "inc_notes": has_notes,
            },
            "cover": True,
        }

    if name in ("BNN Complete Report", "BNN Astrology Report"):
        return {
            "vargas": ["D1"],
            "sections": {
                "inc_toc_page": True, "inc_basic": True,
                "inc_bnn_positions": True, "inc_bnn_yogas_audit": True,
                "inc_bnn_linkages": True, "inc_bnn_life_domains": True,
                "inc_bnn_gochar": True, "inc_bnn_progressions": True,
                "inc_notes": has_notes,
            },
            "cover": True,
        }

    if name in ("KP Complete Report", "KP Strongly Applicable Report", "KP Astrology Report"):
        return {
            "vargas": ["D1"],
            "sections": {
                "inc_toc_page": True, "inc_basic": True,
                "inc_kp_charts_profile": True, "inc_kp_planets_cusps": True,
                "inc_kp_significators_rp": True, "inc_kp_dasa": True,
                "inc_kp_events_scan": True, "inc_kp_cusp_rulings": True,
                "inc_kp_planet_strong": True, "inc_kp_running_dba": True,
                "kp_strong_only": (name == "KP Strongly Applicable Report"),
                "inc_notes": has_notes,
            },
            "cover": True,
        }

    if name in ("Western & Astrocartography Complete Report", "Western & Astrocartography Report"):
        return {
            "vargas": [],
            "sections": {
                "inc_toc_page": True, "inc_basic": True,
                "inc_west_natal": True, "inc_west_cusps_temp": True,
                "inc_west_aspects": True, "inc_west_progressions": True,
                "inc_west_acg": True, "inc_notes": has_notes,
            },
            "cover": True,
        }
    return None



# =============================================================================
# 2. ASHTAKAVARGA INTERPRETATION REPORT (ALL 5 SUB-TABS)
# =============================================================================

def render_ashtakavarga_interp_html(chart: dict, options: dict, lang: str, add_heading_fn) -> list[str]:
    if not options.get("inc_ashtakavarga_interp", False):
        return []
    av = chart.get("ashtakavarga") or {}
    sav = av.get("sav") or {}
    bav = av.get("bav") or {}
    planets = chart.get("planets") or {}
    if not sav or "Ascendant" not in planets:
        return []

    out: list[str] = []
    _v3_uh = add_heading_fn("Ashtakavarga Interpretation — Wealth Ratios, Mansagari, Life Arc & BAV 0–8 Gochara")
    if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
    asc_s = int(planets["Ascendant"]["sign_num"])
    h_sign = {h: ((asc_s + h - 2) % 12) + 1 for h in range(1, 13)}
    h_sav = {h: int(sav.get(h_sign[h], 0)) for h in range(1, 13)}
    total_sav = sum(h_sav.values())

    peak_h = max(range(1, 13), key=lambda h: h_sav[h])
    low_h = min(range(1, 13), key=lambda h: h_sav[h])

    wealth_sum = sum(h_sav[h] for h in (1, 2, 4, 9, 10, 11))
    dust_sum = sum(h_sav[h] for h in (6, 8, 12))
    succ_sum = sum(h_sav[h] for h in (1, 9, 11))
    early_sum = sum(h_sav[h] for h in (1, 2, 3, 4))
    mid_sum = sum(h_sav[h] for h in (5, 6, 7, 8))
    late_sum = sum(h_sav[h] for h in (9, 10, 11, 12))

    if early_sum >= mid_sum and early_sum >= late_sum:
        arc_yoga = "Mudal Yoga (Strong Early Life / Ages 0–30)"
    elif mid_sum >= early_sum and mid_sum >= late_sum:
        arc_yoga = "Madhyama Yoga (Peak Mid-Life / Ages 30–60)"
    else:
        arc_yoga = "Antya Yoga (Rising Late-Life Prosperity / Ages 60+)"

    dir_sums = {
        "East (Fire: 1-5-9)": sum(int(sav.get(s, 0)) for s in (1, 5, 9)),
        "South (Earth: 2-6-10)": sum(int(sav.get(s, 0)) for s in (2, 6, 10)),
        "West (Air: 3-7-11)": sum(int(sav.get(s, 0)) for s in (3, 7, 11)),
        "North (Water: 4-8-12)": sum(int(sav.get(s, 0)) for s in (4, 8, 12)),
    }
    best_dir = max(dir_sums.items(), key=lambda kv: kv[1])

    # 1. Financial Ratios
    ratios = [
        ("Primary Wealth Sum (H1+H2+H4+H9+H10+H11)", "Favourable" if wealth_sum >= 164 else "Moderate",
         f"Total = {wealth_sum} (threshold 164: {'prosperous & income exceeds expenses' if wealth_sum >= 164 else 'steady effort builds reserves'})."),
        ("Dusthana / Expenditure Sum (H6+H8+H12)", "Favourable" if dust_sum <= 76 else "Caution",
         f"Total = {dust_sum} (threshold 76: {'expenses & obstacles stay controlled' if dust_sum <= 76 else 'higher expenditure/effort load'})."),
        ("Success vs Struggle (H1+H9+H11 vs H6+H8+H12)", "Smooth Flow" if succ_sum >= dust_sum else "High Effort",
         f"Success = {succ_sum} vs Struggle = {dust_sum} ({'largely smooth & successful trajectory' if succ_sum >= dust_sum else 'perseverance overcomes resistance'})."),
        ("Effort vs Gains (H11 vs H10)", "Strong Gains" if h_sav[11] > h_sav[10] else ("Balanced" if h_sav[11] == h_sav[10] else "Effort Heavy"),
         f"H11={h_sav[11]} vs H10={h_sav[10]} ({'gains exceed effort' if h_sav[11] > h_sav[10] else ('proportional reward' if h_sav[11] == h_sav[10] else 'hard work builds stature')})."),
        ("Income vs Expenses (H11 vs H12)", "Favourable" if h_sav[11] > h_sav[12] else "Watch Spend",
         f"H11={h_sav[11]} vs H12={h_sav[12]} ({'income exceeds expenses; strong wealth accumulation' if h_sav[11] > h_sav[12] else 'conscious budgeting advised'})."),
        ("Savings vs Outflow (H2 vs H12)", "Strong Savings" if h_sav[2] > h_sav[12] else "Moderate",
         f"H2={h_sav[2]} vs H12={h_sav[12]} ({'preserves bank balance & family reserves' if h_sav[2] > h_sav[12] else 'balance family outlay'})."),
    ]
    ratio_rows = "".join(
        f"<tr class='{'strong' if ('Favourable' in st or 'Strong' in st or 'Smooth' in st) else ''}'>"
        f"<td class='left'><strong>{html.escape(m)}</strong></td><td>{html.escape(st)}</td><td class='left'>{html.escape(d)}</td></tr>"
        for m, st, d in ratios
    )

    # Classical Ashtakavarga Yogas
    av_yogas = []
    if h_sav[2] >= 30:
        av_yogas.append(("Ancestral / Inheritance Yoga", "Active", f"H2={h_sav[2]} (>=30) — Promises ancestral/family inheritance and strong liquid reserves."))
    if h_sav[4] >= 30 and h_sav[11] >= 30:
        av_yogas.append(("Age-40 Rise Yoga", "Active", f"H4={h_sav[4]} & H11={h_sav[11]} (>=30) — Commanding stature, assets, and financial rise around/after age 40."))
    if h_sav[11] >= 31:
        av_yogas.append(("Elder Sibling / Gains Elevation", "Active", f"H11={h_sav[11]} (>=31) — Strong social network, gains, and influential elder sibling/mentor support."))
    for pn in SEVEN_PLANETS:
        ph = int(planets.get(pn, {}).get("house", 1))
        if h_sav[ph] >= 30:
            av_yogas.append((f"30+ SAV House Amplification ({pn})", "Active", f"{pn} in H{ph} ({h_sav[ph]} bindus) — Delivers house significations to a very high extent."))
    if not av_yogas:
        av_yogas.append(("Balanced SAV Distribution", "Balanced", "Bindus are evenly distributed across houses without extreme concentration."))
    yoga_rows = "".join(
        f"<tr class='strong'><td class='left'><strong>{html.escape(n)}</strong></td><td>{html.escape(st)}</td><td class='left'>{html.escape(d)}</td></tr>"
        for n, st, d in av_yogas
    )

    # 2. 12-House Mansagari Table
    mansagari_rows = []
    for h in range(1, 13):
        pts = h_sav[h]
        grade = "Very Strong" if pts >= 32 else ("Strong" if pts >= 29 else ("Balanced" if pts >= 25 else "Weak"))
        cls = " class='strong'" if pts >= 30 else (" class='highlight'" if pts <= 24 else "")
        mansagari_rows.append(
            f"<tr{cls}><td><strong>H{h}</strong></td><td>{html.escape(RASHIS[h_sign[h]-1])}</td>"
            f"<td><strong>{pts}</strong></td><td>{grade}</td>"
            f"<td class='left'>{html.escape(HOUSE_MANSAGARI_THEMES[h])}</td></tr>"
        )

    # 3. BAV 0-8 Natal Scoring & Gochara Transit Sign Map
    bav_rows = []
    for pn in SEVEN_PLANETS:
        pd = planets.get(pn)
        if not pd:
            continue
        p_sign = int(pd["sign_num"])
        p_house = int(pd["house"])
        p_bav_map = bav.get(pn) or {}
        nat_bav = int(p_bav_map.get(p_sign, 0))
        nat_sav = int(sav.get(p_sign, 0))
        good_tr = ", ".join(f"{RASHI_SHORTS[s-1]}({int(p_bav_map.get(s, 0))})" for s in range(1, 13) if int(p_bav_map.get(s, 0)) >= 4) or "-"
        weak_tr = ", ".join(f"{RASHI_SHORTS[s-1]}({int(p_bav_map.get(s, 0))})" for s in range(1, 13) if int(p_bav_map.get(s, 0)) <= 2) or "-"
        cls = " class='strong'" if nat_bav >= 5 else (" class='highlight'" if nat_bav <= 2 else "")
        bav_rows.append(
            f"<tr{cls}><td><strong>{html.escape(pn)}</strong> (H{p_house} {RASHI_SHORTS[p_sign-1]})</td>"
            f"<td><strong>{nat_bav}/8</strong> ({nat_sav})</td>"
            f"<td class='left'>{html.escape(BAV_CLASSICAL_0_8.get(nat_bav, ''))}</td>"
            f"<td class='left' style='font-size:0.88em;'>{html.escape(good_tr)}</td>"
            f"<td class='left' style='font-size:0.88em;'>{html.escape(weak_tr)}</td></tr>"
        )

    best_sun_jup = ", ".join(f"{RASHIS[h_sign[h]-1]} (H{h}: {h_sav[h]} pts)" for h in range(1, 13) if h_sav[h] >= 31) or "None >= 31"
    ausp_start = ", ".join(f"{RASHIS[h_sign[h]-1]} (H{h}: {h_sav[h]})" for h in range(1, 13) if h_sav[h] >= 30) or "None >= 30"
    low_bindu = ", ".join(f"{RASHIS[h_sign[h]-1]} (H{h}: {h_sav[h]})" for h in range(1, 13) if h_sav[h] <= 24) or "None <= 24"

    block = (
        "<div class='basic-grid'>"
        f"<div class='basic-item'><strong>Peak House:</strong> H{peak_h} {RASHIS[h_sign[peak_h]-1]} ({h_sav[peak_h]} pts) | <strong>Low:</strong> H{low_h} {RASHIS[h_sign[low_h]-1]} ({h_sav[low_h]} pts)</div>"
        f"<div class='basic-item'><strong>Wealth Sum:</strong> {wealth_sum} / 164 | <strong>Success vs Struggle:</strong> {succ_sum} vs {dust_sum}</div>"
        f"<div class='basic-item'><strong>Life-Arc Yoga:</strong> {html.escape(arc_yoga)} ({early_sum} · {mid_sum} · {late_sum})</div>"
        f"<div class='basic-item'><strong>Best Direction:</strong> {html.escape(best_dir[0])} ({best_dir[1]} pts) | <strong>Total SAV:</strong> {total_sav}</div>"
        "</div>"
        "<h3>1. Financial Wealth Ratios &amp; Classical Ashtakavarga Yogas</h3>"
        f"<table><thead><tr><th>Metric</th><th>Status</th><th>Interpretation</th></tr></thead><tbody>{ratio_rows}</tbody></table>"
        f"<table><thead><tr><th>Yoga / Rule</th><th>Status</th><th>Result &amp; Significance</th></tr></thead><tbody>{yoga_rows}</tbody></table>"
        "<h3>2. 12-House Mansagari SAV Strength Summary</h3>"
        f"<table><thead><tr><th>House</th><th>Sign</th><th>SAV</th><th>Grade</th><th>Classical Life Domain</th></tr></thead><tbody>{''.join(mansagari_rows)}</tbody></table>"
        "<h3>3. Bhinnashtakavarga (BAV 0–8) Natal Scoring &amp; Gochara Transit Sign Map</h3>"
        f"<table><thead><tr><th>Planet (Natal)</th><th>BAV / SAV</th><th>0–8 Classical Result</th><th>Good Transits (4+)</th><th>Weak (≤2)</th></tr></thead><tbody>{''.join(bav_rows)}</tbody></table>"
        "<h3>4. Muhurta &amp; Classical Gochara Quick Reference</h3>"
        f"<p><strong>Best Sun Months &amp; Jupiter Years (SAV ≥ 31):</strong> {html.escape(best_sun_jup)}<br/>"
        f"<strong>Auspicious Starting Rashis (SAV ≥ 30):</strong> {html.escape(ausp_start)}<br/>"
        f"<strong>Lowest-Bindu Rashis (Medical / Loan Resolution, SAV ≤ 24):</strong> {html.escape(low_bindu)}</p>"
    )
    out.append(_loc_html(block, lang))
    return out


# =============================================================================
# 3. ADDITIONAL KP TAB REPORTS (STRICTLY STRONGLY APPLICABLE)
# =============================================================================

def render_kp_extra_strong_sections_html(chart: dict, options: dict, lang: str, add_heading_fn) -> list[str]:
    flags = ("inc_kp_cusp_rulings", "inc_kp_planet_strong", "inc_kp_running_dba")
    if not any(options.get(k, False) for k in flags):
        return []

    bundle = _get_kp_bundle(chart, options)
    if bundle is None:
        return []

    kp_mod = bundle["mod"]
    db = bundle["db"]
    kc = bundle["chart"]
    eval_cache = bundle["eval_cache"]
    dpy = bundle["days_per_year"]
    p_disp = lambda code, sh=False: kp_mod.tr_kp_planet(code, lang, short=sh)
    s_disp = lambda s_idx, sh=False: kp_mod.tr_kp_sign(s_idx, lang, short=sh)

    out: list[str] = []

    if options.get("inc_kp_cusp_rulings", False):
        _v3_uh = add_heading_fn("KP Live Cusp Sub-Lord Rulings (Cusps I, VII, IX, X), Aspects & Rahu/Ketu Agents")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        ruling_blocks = []
        for c_num in (1, 7, 9, 10):
            r_lines = kp_mod._build_cusp_rulings_profile(db, kc, c_num, lang)
            if r_lines:
                ruling_blocks.append(
                    "<div class='bphs-yoga'>"
                    f"<h3>{html.escape(r_lines[0])}</h3>"
                    + "".join(f"<p>{html.escape(ln)}</p>" for ln in r_lines[1:])
                    + "</div>"
                )
        # Conjunctions, Hindu Aspects, Rahu/Ketu Agents
        conj_rows = []
        seen_c = set()
        for p in kp_mod.CORE_PLANETS:
            for q in kc["conjunctions"][p]:
                pair = tuple(sorted((p, q)))
                if pair not in seen_c:
                    seen_c.add(pair)
                    conj_rows.append(f"{p_disp(pair[0])} + {p_disp(pair[1])} ({s_disp(kc['planets'][p]['sign_idx'])})")
        asp_rows = [
            f"<tr><td><strong>{html.escape(p_disp(p))}</strong> ({html.escape(s_disp(kc['planets'][p]['sign_idx'], True))})</td>"
            f"<td class='left'>{html.escape(', '.join(p_disp(q) for q in kc['aspects_cast'][p]) or '-')}</td>"
            f"<td class='left'>{html.escape(', '.join(p_disp(q) for q in kc['aspected_by'][p]) or '-')}</td></tr>"
            for p in kp_mod.CORE_PLANETS
        ]
        node_rows = []
        for nd in ("Ra", "Ke"):
            na = kc["node_agent_info"][nd]
            node_rows.append(
                f"<tr><td><strong>{html.escape(p_disp(nd))} (H{kc['planets'][nd]['house']})</strong></td>"
                f"<td>{html.escape(', '.join(p_disp(x, True) for x in na['conj']) or 'None')}</td>"
                f"<td>{html.escape(', '.join(p_disp(x, True) for x in na['aspected_by']) or 'None')}</td>"
                f"<td>{html.escape(p_disp(na['stl'], True))} / {html.escape(p_disp(na['sgl'], True))}</td>"
                f"<td><strong>{html.escape(','.join(map(str, na['agent_houses'])))}</strong></td></tr>"
            )
        block = (
            "".join(ruling_blocks)
            + f"<p><strong>Conjunctions (Same Rasi):</strong> {html.escape(' | '.join(conj_rows) or 'None')}</p>"
            + "<table><thead><tr><th>Planet</th><th>Aspects Cast (Hindu)</th><th>Aspected By</th></tr></thead>"
            + f"<tbody>{''.join(asp_rows)}</tbody></table>"
            + "<table><thead><tr><th>Node</th><th>Conjunct</th><th>Aspected By</th><th>Star / Sign Lord</th><th>Agent Houses</th></tr></thead>"
            + f"<tbody>{''.join(node_rows)}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    if options.get("inc_kp_planet_strong", False):
        _v3_uh = add_heading_fn("KP Planet-by-Planet Strongly Applicable Indications (STRONG Events Only)")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        p_rows = []
        for code in kp_mod.CORE_PLANETS:
            sig = kc["planet_sigs"][code]
            strong_titles = []
            for hg in db.house_groupings:
                ev = eval_cache.get(hg["code"], {})
                if ev.get("status") != "STRONG":
                    continue
                if any(x[0] == code for x in ev.get("strong_sigs", [])):
                    strong_titles.append(f"{kp_mod.tr_kp_narrative(hg['title'], lang)} (H{hg['cusp']})")
            p_rows.append(
                f"<tr class='{'strong' if strong_titles else ''}'>"
                f"<td><strong>{html.escape(p_disp(code))}</strong></td>"
                f"<td>H{kc['planets'][code]['house']}</td>"
                f"<td>{html.escape(','.join(map(str, sig['all_ps'])))}</td>"
                f"<td>{html.escape(p_disp(sig['sbl'], True))} → {html.escape(','.join(map(str, sig['sub_houses'])))}</td>"
                f"<td class='left'>{html.escape(' · '.join(strong_titles) if strong_titles else 'No STRONG-grade events')}</td></tr>"
            )
        block = (
            "<p><em>Strictly filtered to events rated <strong>STRONG</strong> in this horoscope where the planet acts as a primary Grade A/B/CSL significator with harmonious Sub-Lord support.</em></p>"
            "<table><thead><tr><th>Planet</th><th>House</th><th>Signifies (P+Stl)</th><th>Sub-Lord</th><th>Strongly Applicable Events (STRONG Only)</th></tr></thead>"
            f"<tbody>{''.join(p_rows)}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    if options.get("inc_kp_running_dba", False):
        now_dt = datetime.datetime.now()
        _v3_uh = add_heading_fn(f"KP Running DBAS Cabinet & Strongly Activated Events ({now_dt.strftime('%d-%m-%Y')})")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        mahas = kp_mod.build_vimshottari_mahadasas(db, kc["dt_local"], kc["dbb_lord"], kc["dbb_years"], dpy)
        chain_items = []
        cur_list = mahas
        lvl_names = ["Maha Dasa (PM)", "Bhukti (Minister)", "Antara (Deputy)", "Sookshma"]
        for lvl in range(4):
            hit = next((x for x in cur_list if x["start"] <= now_dt <= x["end"]), None)
            if not hit:
                break
            chain_items.append((lvl_names[lvl], hit))
            if lvl < 3:
                cur_list = kp_mod.build_sub_periods(db, hit["lord"], hit["virtual_start"], hit["years"], kc["dt_local"], dpy)

        cab_rows = []
        active_lords = []
        for role, item in chain_items:
            ld = item["lord"]
            active_lords.append(ld)
            sig = kc["planet_sigs"][ld]
            cab_rows.append(
                f"<tr class='highlight'><td><strong>{html.escape(role)}</strong></td>"
                f"<td><strong>{html.escape(p_disp(ld))}</strong></td>"
                f"<td>{item['start'].strftime('%Y-%m-%d')}</td><td>{item['end'].strftime('%Y-%m-%d')}</td>"
                f"<td>{html.escape(','.join(map(str, sig['all_ps'])))}</td>"
                f"<td>{html.escape(p_disp(sig['sbl'], True))} → {html.escape(','.join(map(str, sig['sub_houses'])))}</td></tr>"
            )
        # Find STRONG events jointly supported by current Dasa & Bhukti lords
        uniq_top = list(dict.fromkeys(active_lords[:2]))
        act_strong = []
        for hg in db.house_groupings:
            ev = eval_cache.get(hg["code"], {})
            if ev.get("status") != "STRONG":
                continue
            fruitful_set = {x[0] for x in ev.get("fruitful", [])}
            if uniq_top and all(l_c in fruitful_set for l_c in uniq_top):
                act_strong.append(
                    f"<tr class='strong'><td><strong>H{hg['cusp']}</strong></td><td>{html.escape(hg['category'])}</td>"
                    f"<td class='left'><strong>{html.escape(kp_mod.tr_kp_narrative(hg['title'], lang))}</strong></td>"
                    f"<td>{html.escape(','.join(map(str, hg['dba'])))}</td></tr>"
                )
        empty_row = "<tr><td colspan=4><em>No STRONG events jointly triggered by current Dasa-Bhukti lords.</em></td></tr>"
        block = (
            "<table><thead><tr><th>Cabinet Role</th><th>Planet</th><th>Start</th><th>End</th><th>Signifies (P+Stl)</th><th>Sub-Lord</th></tr></thead>"
            f"<tbody>{''.join(cab_rows)}</tbody></table>"
            "<h3>Strongly Applicable Events Active in Current Dasa-Bhukti</h3>"
            "<table><thead><tr><th>Cusp</th><th>Category</th><th>Event (STRONG Only)</th><th>Joint DBA Houses</th></tr></thead>"
            f"<tbody>{''.join(act_strong) if act_strong else empty_row}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    return out


# =============================================================================
# 4. USER-CREATED RESEARCH YOGAS
# =============================================================================

def render_research_yogas_section_html(chart: dict, options: dict, lang: str, add_heading_fn) -> list[str]:
    if not options.get("inc_research_yogas", False):
        return []
    out: list[str] = []
    _v3_uh = add_heading_fn("User-Created Research Yogas (Custom Rules)")
    if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
    try:
        import custom_rules_manager as _crm
        matched = _crm.evaluate_user_yogas(chart, system="All", lang=lang)
    except Exception as exc:
        out.append(f"<p class='warning'>Research Yogas unavailable: {html.escape(str(exc))}</p>")
        return out

    if not matched:
        out.append("<p><em>No user-created Research Yogas matched this chart.</em></p>")
        return out

    for idx, item in enumerate(matched, 1):
        out.append(
            "<div class='bphs-yoga'>"
            f"<h3>{idx}. {html.escape(str(item.get('name', 'Research Yoga')))}</h3>"
            f"<p class='yoga-meta'><strong>Nature:</strong> {html.escape(str(item.get('nature', '-')))} &nbsp;|&nbsp; "
            f"<strong>Category:</strong> {html.escape(str(item.get('category', '-')))}</p>"
            f"<p><strong>Matched Condition:</strong> {html.escape(str(item.get('condition', '-')))}</p>"
            f"<p><strong>Interpretation:</strong> {html.escape(str(item.get('definition', '-')))}</p>"
            "</div>"
        )
    return out


# =============================================================================
# 5. BHRIGU NANDI NADI (BNN — ALL 6 REPORTS + SVG CHART)
# =============================================================================

def _render_bnn_chart_svg(bnn_mod, bnn_chart: dict, style: str, title: str, pal: dict, fam: str, size: int = 270) -> str:
    # PLANET_HOVER_AND_COLOR_V1
    import planet_hover_helper as _phh
    buckets = {i: [] for i in range(12)}
    asc = bnn_chart["asc"]
    buckets[asc["sign"]].append(("Asc", asc["deg"], False))
    for pn in bnn_mod.PLANET_LIST:
        p = bnn_chart["planets"][pn]
        buckets[p["sign"]].append((pn, p["deg"], p["retro"]))
    for s in buckets:
        buckets[s].sort(key=lambda x: x[1])

    primary = pal.get("primary", "#10345c")
    sec = pal.get("secondary", "#075985")
    txt = pal.get("text_color", "#111111")
    hdr_bg = pal.get("table_header_bg", "#e3ecf5")
    efam = html.escape(fam)
    s_f = float(size)
    w_scale = max(0.85, s_f / 360.0)

    svg = [
        f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" '
        f'xmlns="http://www.w3.org/2000/svg" style="background:#fff;border:1.8px solid {primary};">'
    ]
    if style == "South Indian":
        # CHART_TEXT_ARUDHA_FIT_V1: Auto-fit BNN center title strictly inside 2x2 center box
        from print_manager import _fit_svg_text_lines as _pm_fit_svg_lines
        cell = s_f / 4.0
        svg.append(f'<rect x="{cell:.1f}" y="{cell:.1f}" width="{2*cell:.1f}" height="{2*cell:.1f}" fill="{hdr_bg}" stroke="{primary}" stroke-width="1.2"/>')
        _bt_fs, _bt_lines = _pm_fit_svg_lines(title, max(44.0, 2.0 * cell - 12.0), max_fs=10.5, min_fs=6.0, max_lines=2, bold=True)
        _bt_y = s_f / 2.0 - (18.0 if len(_bt_lines) > 1 else 13.0)
        for _bln in _bt_lines:
            svg.append(f'<text x="{s_f/2:.1f}" y="{_bt_y:.1f}" text-anchor="middle" font-size="{_bt_fs:.1f}" font-family="{efam},Nirmala UI,Arial" font-weight="bold" fill="{primary}">{html.escape(_bln)}</text>')
            _bt_y += _bt_fs + 2.0
        svg.append(f'<text x="{s_f/2:.1f}" y="{_bt_y + 3.0:.1f}" text-anchor="middle" font-size="8.5" font-family="{efam},Nirmala UI,Arial" fill="{sec}">Bhrigu Nandi Nadi (Rashi)</text>')
        svg.append(f'<text x="{s_f/2:.1f}" y="{_bt_y + 16.0:.1f}" text-anchor="middle" font-size="8.2" font-family="{efam},Nirmala UI,Arial" fill="{txt}">Ayan: {bnn_chart["ayanamsa"]:.2f}°</text>')
        for s_idx, (col, row) in bnn_mod.SOUTH_GRID_POS.items():
            x0, y0 = col * cell, row * cell
            bg = "#fff7e6" if s_idx == asc["sign"] else "#ffffff"
            d_let = bnn_mod.DIRECTIONS[s_idx % 4][0][0]
            svg.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{cell:.1f}" height="{cell:.1f}" fill="{bg}" stroke="{sec}" stroke-width="1"/>')
            svg.append(f'<text x="{x0+3:.1f}" y="{y0+10:.1f}" font-size="7.5" font-family="{efam},Arial" font-weight="bold" fill="{sec}">{bnn_mod.SIGN_ABBR[s_idx]} ({d_let})</text>')
            items = buckets[s_idx]
            fs = 8.5 if len(items) <= 4 else 7.2
            lh = fs + 1.8
            for idx, (pn, deg, retro) in enumerate(items[:6]):
                ab = bnn_mod.PLANET_ABBR.get(pn, pn[:2])
                rf = "(R)" if (retro and pn not in ("Rahu", "Ketu", "Asc")) else ""
                col_p = _phh.get_planet_color_for_bnn_chart(bnn_chart, pn)
                svg.append(f'<text x="{x0+cell/2:.1f}" y="{y0+21+idx*lh:.1f}" text-anchor="middle" font-size="{fs}" font-family="{efam},Arial" font-weight="bold" fill="{col_p}">{ab}{rf} {int(deg):02d}°</text>')
    else:
        from print_manager import NORTH_INDIAN_HOUSE_LAYOUT, _fit_svg_text_lines as _pm_fit_svg_lines
        hdr_h = 15.0
        ds = max(120.0, s_f - hdr_h - 2.0)
        dx, dy = (s_f - ds) / 2.0, hdr_h + 1.0
        m = ds / 2.0
        _bn_fs, _bn_lines = _pm_fit_svg_lines(f"BNN — {title}", s_f - 10.0, max_fs=9.0, min_fs=6.0, max_lines=1, bold=True)
        svg.extend([
            f'<text x="{s_f/2:.1f}" y="11.5" text-anchor="middle" font-size="{_bn_fs:.1f}" font-family="{efam},Nirmala UI,Arial" font-weight="bold" fill="{primary}">{html.escape(_bn_lines[0] if _bn_lines else title)}</text>',
            f'<rect x="{dx:.1f}" y="{dy:.1f}" width="{ds:.1f}" height="{ds:.1f}" fill="#fff" stroke="{primary}" stroke-width="1.2"/>',
            f'<line x1="{dx:.1f}" y1="{dy:.1f}" x2="{dx+ds:.1f}" y2="{dy+ds:.1f}" stroke="{sec}" stroke-width="1.1"/>',
            f'<line x1="{dx:.1f}" y1="{dy+ds:.1f}" x2="{dx+ds:.1f}" y2="{dy:.1f}" stroke="{sec}" stroke-width="1.1"/>',
            f'<polygon points="{dx+m:.1f},{dy:.1f} {dx+ds:.1f},{dy+m:.1f} {dx+m:.1f},{dy+ds:.1f} {dx:.1f},{dy+m:.1f}" fill="none" stroke="{primary}" stroke-width="1.3"/>',
        ])
        asc_s = asc["sign"]
        for h_num, geom in NORTH_INDIAN_HOUSE_LAYOUT.items():
            s_idx = (asc_s + h_num - 1) % 12
            rx_n, ry_n = geom["rashi"]
            px_n, py_n = geom["planets"]
            svg.append(f'<text x="{dx+rx_n*ds:.1f}" y="{dy+ry_n*ds:.1f}" text-anchor="middle" font-size="8.2" font-family="{efam},Arial" font-weight="bold" fill="#b30000">{s_idx+1}</text>')
            items = [x for x in buckets[s_idx] if x[0] != "Asc"]
            chunks = [items[i:i+2] for i in range(0, len(items[:6]), 2)]
            lh = 9.5
            sy = dy + py_n * ds - ((len(chunks) - 1) * lh) / 2.0 + 3.0
            for ri, grp in enumerate(chunks):
                tspans = []
                for gi, (pn, dg, rt) in enumerate(grp):
                    col_p = _phh.get_planet_color_for_bnn_chart(bnn_chart, pn)
                    tok = f"{bnn_mod.PLANET_ABBR.get(pn, pn[:2])}{'(R)' if (rt and pn not in ('Rahu','Ketu')) else ''} {int(dg):02d}°"
                    sep = " " if gi > 0 else ""
                    tspans.append(f'{sep}<tspan fill="{col_p}" font-weight="bold">{html.escape(tok)}</tspan>')
                svg.append(f'<text x="{dx+px_n*ds:.1f}" y="{sy+ri*lh:.1f}" text-anchor="middle" font-size="7.8" font-family="{efam},Arial">{"".join(tspans)}</text>')
    svg.append("</svg>")
    return "\n".join(svg)


def render_bnn_sections_html(chart: dict, options: dict, lang: str, style: str, add_heading_fn) -> list[str]:
    flags = (
        "inc_bnn_positions", "inc_bnn_yogas_audit", "inc_bnn_linkages",
        "inc_bnn_life_domains", "inc_bnn_gochar", "inc_bnn_progressions",
    )
    if not any(options.get(k, False) for k in flags):
        return []

    bnn_mod = _get_bnn_mod()
    if bnn_mod is None:
        _hdr = add_heading_fn("Bhrigu Nandi Nadi (BNN)")
        return ([_hdr] if isinstance(_hdr, str) and _hdr else []) + ["<p class='warning'>BNN.py module is unavailable.</p>"]

    meta = chart.get("meta")
    if meta is None:
        return []

    pal, fam = _palette_and_font(options)
    calc_cfg = chart.get("calc_config", {}) or {}
    ayan_name = calc_cfg.get("ayanamsha_name") or "Traditional Lahiri (Chitrapaksha)"
    use_true_node = "true" in str(calc_cfg.get("node_mode", "True")).lower()
    gender = str(options.get("bnn_gender") or getattr(meta, "gender", "Male") or "Male")
    client_name = str(options.get("client_name") or getattr(meta, "name", "Native"))

    try:
        bnn_chart = bnn_mod.calculate_chart(
            int(meta.year), int(meta.month), int(meta.day),
            int(meta.hour), int(meta.minute), min(59, max(0, int(round(float(getattr(meta, "second", 0.0)))))),
            float(getattr(meta, "lat_deg", 16.3067)),
            float(getattr(meta, "lon_deg", 80.4365)),
            float(getattr(meta, "tz_hours", 5.5)),
            ayanamsa_name=ayan_name, use_true_node=use_true_node,
        )
    except Exception as exc:
        _hdr = add_heading_fn("Bhrigu Nandi Nadi (BNN)")
        return ([_hdr] if isinstance(_hdr, str) and _hdr else []) + [f"<p class='warning'>BNN calculation error: {html.escape(str(exc))}</p>"]

    planets = bnn_chart["planets"]
    ev_audit = bnn_mod.evaluate_bnn_special_yogas(planets, gender=gender, include_vakri=True)
    self_k = ev_audit["self_karaka"]
    out: list[str] = []

    if options.get("inc_bnn_positions", False):
        _v3_uh = add_heading_fn("BNN — Rashi Chart, Planetary Positions, Directional Trines & Parivartana")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        svg_bnn = _render_bnn_chart_svg(bnn_mod, bnn_chart, style, client_name, pal, fam, size=270)
        dir_map = {0: [], 1: [], 2: [], 3: []}
        rows_html = []
        for pn in bnn_mod.PLANET_LIST:
            p = planets[pn]
            di = ev_audit["dignity_audit"][pn]
            dir_map[p["sign"] % 4].append(f"{bnn_mod.PLANET_ABBR[pn]}({int(p['deg']):02d}°)")
            st_bits = [f"H{di['house_from_self']}/{bnn_mod.PLANET_ABBR[self_k]} ({di['zone_status']})"]
            if p["retro"]:
                st_bits.append("Retro(12H)")
            if p["combust"]:
                st_bits.append("Combust")
            cls = " class='strong'" if not di["is_hidden"] and p["dignity"] in ("Exalted", "Own Sign") else ""
            rows_html.append(
                f"<tr{cls}><td><strong>{html.escape(pn)}</strong></td>"
                f"<td>{html.escape(p['sign_name'])}</td><td>{html.escape(p['dms'])}</td>"
                f"<td>{html.escape(p['direction'])} / {html.escape(p['element'].split()[0])}</td>"
                f"<td>{html.escape(p['nakshatra'])} (P{p['pada']})</td>"
                f"<td>{html.escape(' '.join(st_bits))}</td>"
                f"<td>{html.escape(di['effective_dignity'])}</td>"
                f"<td class='left'>{html.escape(bnn_mod.KARAKA_SIGNIFICATIONS[pn])}</td></tr>"
            )
        dir_items = "".join(
            f"<div class='basic-item'><strong>{bnn_mod.DIRECTIONS[k][0]} ({bnn_mod.DIRECTIONS[k][1]}):</strong> "
            f"{html.escape(', '.join(dir_map[k]) or 'Empty')}</div>"
            for k in range(4)
        )
        pari_txt = "; ".join(
            f"{ex['p1']} ({ex['p1_sign']}) ⇄ {ex['p2']} ({ex['p2_sign']})"
            for ex in bnn_chart["parivartana"]
        ) or "None detected"
        block = (
            f"<div class='chart-card' style='margin:6px auto 10px auto;'>"
            f"<div class='chart-caption'>BNN Natal Rashi Chart ({html.escape(style)} | Gender: {html.escape(gender)} | Self Karaka: {html.escape(self_k)})</div>"
            f"{svg_bnn}</div>"
            f"<div class='basic-grid'>{dir_items}"
            f"<div class='basic-item'><strong>Active Houses (from {html.escape(self_k)}):</strong> {html.escape(', '.join(ev_audit['active_planets']) or 'None')}</div>"
            f"<div class='basic-item'><strong>Hidden Houses (4,6,8,10 from {html.escape(self_k)}):</strong> {html.escape(', '.join(ev_audit['hidden_planets']) or 'None')}</div>"
            f"<div class='basic-item' style='grid-column:span 2;'><strong>Parivartana Exchanges (BNN-F12):</strong> {html.escape(pari_txt)}</div>"
            f"</div>"
            "<table><thead><tr><th>Planet</th><th>Sign</th><th>Degree</th><th>Dir / Elem</th>"
            "<th>Nakshatra</th><th>BNN Status</th><th>Effective Dignity</th><th>Karaka Role</th></tr></thead>"
            f"<tbody>{''.join(rows_html)}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    if options.get("inc_bnn_yogas_audit", False):
        _v3_uh = add_heading_fn("BNN — Special Yogas, 6-Step Audit, Marriage Diagnostic & Sibling Count")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        sib = ev_audit["siblings"]
        y_rows = []
        for y in ev_audit["yogas"]:
            st_l = y["status"].lower()
            cls = " class='strong'" if "active" in st_l else (" class='highlight'" if ("caution" in st_l or "watch" in st_l) else "")
            y_rows.append(
                f"<tr{cls}><td><strong>{html.escape(y['name'])}</strong></td>"
                f"<td>{html.escape(y['category'])}</td><td>{html.escape(y['status'])}</td>"
                f"<td>{html.escape(y['confidence'])}</td>"
                f"<td class='left'>{html.escape(y['condition'])}<br/><em>Positive:</em> {html.escape(y['positive'])}<br/><em>Transit:</em> {html.escape(y['transit'])}</td></tr>"
            )
        block = (
            "<div class='basic-grid'>"
            f"<div class='basic-item' style='grid-column:span 2;'><strong>Marriage Diagnostic (BNN-F15/F16):</strong> {html.escape(ev_audit['marriage_summary'])}</div>"
            f"<div class='basic-item'><strong>Elder Sibling Indicator (BNN-F17):</strong> {html.escape(', '.join(sib['elder']) or 'None')}</div>"
            f"<div class='basic-item'><strong>Younger Sibling Sequence:</strong> {html.escape(', '.join(sib['younger']) or 'None')}</div>"
            "</div>"
            "<table><thead><tr><th>BNN Yoga / Rule</th><th>Category</th><th>Status</th><th>Confidence</th><th>Condition, Outcome &amp; Transit Activator</th></tr></thead>"
            f"<tbody>{''.join(y_rows)}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    if options.get("inc_bnn_linkages", False):
        _v3_uh = add_heading_fn("BNN — Nadi Linkages & Degree-Wise Karmic Chains (All 9 Karakas)")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        l_rows = []
        for pn in bnn_mod.PLANET_LIST:
            res = bnn_mod.analyze_bnn_linkages(planets, pn, include_vakri=True, gender=gender)
            grp = res["groups"]
            behind = ", ".join(f"{x['planet']}({int(x['deg'])}°)" for x in res["behind"]) or "-"
            ahead = ", ".join(f"{x['planet']}({int(x['deg'])}°)" for x in res["ahead"]) or "-"
            t1 = ", ".join(x["planet"] for x in grp["same_rashi"] + grp["parivartana_links"]) or "-"
            t2 = ", ".join(f"{x['planet']}({x['house_rel']}H)" for x in grp["trine_59"]) or "-"
            t34 = ", ".join(f"{x['planet']}({x['house_rel']}H)" for x in grp["next_2"] + grp["opp_7"]) or "-"
            l_rows.append(
                f"<tr><td><strong>{html.escape(pn)}</strong> ({html.escape(res['focal']['sign_name'][:3])} {int(res['focal']['deg']):02d}°)</td>"
                f"<td>{html.escape(behind)}</td><td>{html.escape(ahead)}</td>"
                f"<td><strong>{html.escape(t1)}</strong></td><td>{html.escape(t2)}</td><td>{html.escape(t34)}</td></tr>"
            )
        block = (
            "<table><thead><tr><th>Focal Karaka</th><th>Behind (Past / Origin)</th><th>Ahead (Future / Result)</th>"
            "<th>Tier 1 (Same / Pari)</th><th>Tier 2 (5H / 9H)</th><th>Tier 3–4 (2H / 7H)</th></tr></thead>"
            f"<tbody>{''.join(l_rows)}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    if options.get("inc_bnn_life_domains", False):
        _v3_uh = add_heading_fn("BNN — Complete 8-Domain Life Synthesis")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        spouse_k = "Venus" if not gender.lower().startswith("f") else "Mars"
        domains = [
            (f"1. Self / Jeeva & Life Path ({self_k})", self_k),
            ("2. Career, Profession & Prapta Karma (Saturn)", "Saturn"),
            ("3. Wealth, Prosperity & Assets (Venus / Jupiter)", "Venus" if self_k == "Jupiter" else "Jupiter"),
            (f"4. Marriage & Spouse ({spouse_k})", spouse_k),
            ("5. Education, Intellect & Commerce (Mercury)", "Mercury"),
            ("6. Father, Authority & Fame (Sun)", "Sun"),
            ("7. Mother, Mind & Travel (Moon)", "Moon"),
            ("8. Karmic Ambition & Spirituality (Rahu / Ketu)", "Rahu"),
        ]
        blocks = []
        for heading, karaka in domains:
            res = bnn_mod.analyze_bnn_linkages(planets, karaka, include_vakri=True, gender=gender)
            fp = res["focal"]
            di = res["dignity_info"]
            grp = res["groups"]
            chain = " → ".join(
                f"[{x['planet']}]" if x["is_focal"] else f"{x['planet']}({x['house_rel']})"
                for x in res["trine_chain"]
            )
            links = grp["same_rashi"] + grp["parivartana_links"] + grp["trine_59"] + grp["next_2"] + grp["opp_7"]
            seen_k = set()
            li_html = []
            for it in links:
                if it["planet"] in seen_k:
                    continue
                seen_k.add(it["planet"])
                pinfo = bnn_mod.BNN_PAIR_DETAILS.get(frozenset({karaka, it["planet"]}))
                desc = pinfo["predicts"] if pinfo else bnn_mod.BNN_COMBINATIONS.get(frozenset({karaka, it["planet"]}), "")
                li_html.append(
                    f"<p><strong>With {html.escape(it['planet'])} ({html.escape(it['tier'])}, {html.escape(it['sign'])} {html.escape(it['dms'])}):</strong> "
                    f"{html.escape(desc)}</p>"
                )
            if not li_html:
                li_html.append(f"<p>No direct Tier 1–4 links; operates via dispositor {html.escape(di['dispositor'])} ({html.escape(di['dispositor_status'])}).</p>")
            blocks.append(
                "<div class='bphs-yoga'>"
                f"<h3>{html.escape(heading)}</h3>"
                f"<p class='yoga-meta'><strong>Placement:</strong> {html.escape(fp['sign_name'])} ({html.escape(fp['dms'])}) | "
                f"H{di['house_from_self']}/{html.escape(self_k)} ({html.escape(di['zone_status'])}) | "
                f"<strong>1-5-9 Chain:</strong> {html.escape(chain)}</p>"
                f"{''.join(li_html)}</div>"
            )
        out.append(_loc_html("".join(blocks), lang))

    if options.get("inc_bnn_gochar", False):
        now_dt = datetime.datetime.now()
        _v3_uh = add_heading_fn(f"BNN — Gochar Slow Transits ({now_dt.strftime('%d-%m-%Y')})")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        try:
            t_chart = bnn_mod.calculate_chart(
                now_dt.year, now_dt.month, now_dt.day, now_dt.hour, now_dt.minute, 0,
                float(getattr(meta, "lat_deg", 16.3067)),
                float(getattr(meta, "lon_deg", 80.4365)),
                float(getattr(meta, "tz_hours", 5.5)),
                ayanamsa_name=ayan_name, use_true_node=use_true_node,
            )
            triggers = bnn_mod.analyze_transit_triggers(planets, t_chart["planets"], exact_orb=3.0, gender=gender)
            t_strip = " &nbsp;|&nbsp; ".join(
                f"<strong>{p}:</strong> {t_chart['planets'][p]['sign_name']} {t_chart['planets'][p]['dms']}"
                for p in ("Jupiter", "Saturn", "Rahu", "Ketu")
            )
            t_rows = []
            for tr in triggers[:25]:
                cls = " class='highlight'" if tr["exact"] else (" class='strong'" if "HIGH" in tr["priority"] else "")
                t_rows.append(
                    f"<tr{cls}><td><strong>{html.escape(tr['transit_planet'])}</strong></td>"
                    f"<td>{html.escape(tr['transit_pos'])}</td><td>{html.escape(tr['relation'])}</td>"
                    f"<td><strong>{html.escape(tr['natal_planet'])}</strong></td><td>{html.escape(tr['natal_pos'])}</td>"
                    f"<td>{tr['deg_diff']:.2f}°</td><td>{html.escape(tr['priority'])}</td>"
                    f"<td class='left'>{html.escape(tr['meaning'])}</td></tr>"
                )
            block = (
                f"<p>{t_strip}</p>"
                "<table><thead><tr><th>Transit</th><th>Transit Pos</th><th>Linkage</th><th>Natal</th>"
                "<th>Natal Pos</th><th>Orb°</th><th>Priority</th><th>BNN Activation</th></tr></thead>"
                f"<tbody>{''.join(t_rows)}</tbody></table>"
            )
            out.append(_loc_html(block, lang))
        except Exception as exc:
            out.append(f"<p class='warning'>BNN Gochar error: {html.escape(str(exc))}</p>")

    if options.get("inc_bnn_progressions", False):
        _v3_uh = add_heading_fn("BNN — 12-Year Jupiter & 30-Year Saturn Progression Cycles")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        cur_age = max(1, min(84, datetime.datetime.now().year - int(meta.year) + 1))
        rows = bnn_mod.generate_bnn_progression_table(planets, int(meta.year), max_age=84, gender=gender)
        p_rows = []
        for r in rows:
            cls = " class='highlight'" if r["age"] == cur_age else (" class='strong'" if r.get("is_critical_rahu") else "")
            p_rows.append(
                f"<tr{cls}><td>{r['age']}</td><td>{r['year']}</td><td>{html.escape(r['jup_cycle'])}</td>"
                f"<td>{html.escape(r['jup_sign'])}</td><td>{html.escape(r['jup_hits'])}</td>"
                f"<td>{html.escape(r['sat_cycle'])}</td><td>{html.escape(r['sat_sign'])}</td>"
                f"<td>{html.escape(r['sat_hits'])}</td><td class='left'>{html.escape(r['theme'])}</td></tr>"
            )
        block = (
            "<table><thead><tr><th>Age</th><th>Year</th><th>Jup Cyc</th><th>Prog Jupiter</th><th>Jup 1-5-9 Hits</th>"
            "<th>Sat Cyc</th><th>Prog Saturn</th><th>Sat 1-5-9 Hits</th><th>Activated Themes</th></tr></thead>"
            f"<tbody>{''.join(p_rows)}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    return out


# =============================================================================
# 6. WESTERN ASTROLOGY & ASTROCARTOGRAPHY (ALL 5 REPORTS + VECTOR SVGs)
# =============================================================================

def _render_western_wheel_svg(w_mod, inner_chart: dict, pal: dict, fam: str, outer_chart: dict | None = None, size: int = 360) -> str:
    s = float(size)
    w_scale = max(0.85, s / 360.0)
    cx, cy = s / 2.0, s / 2.0
    is_bi = outer_chart is not None
    r_out = s * 0.45
    r_zod = r_out * 0.85
    r_mid = r_zod * (0.76 if is_bi else 1.0)
    r_hin = r_mid * (0.65 if is_bi else 0.70)
    r_hub = r_hin * 0.88
    asc_lon = inner_chart["angles"]["Ascendant"]
    cusps = inner_chart["cusps"]
    efam = html.escape(fam)

    def _ang(lon: float) -> float:
        return (180.0 + (float(lon) - float(asc_lon))) % 360.0

    def _xy(rad: float, deg: float) -> tuple[float, float]:
        r_rad = math.radians(deg)
        return cx + rad * math.cos(r_rad), cy - rad * math.sin(r_rad)

    def _spread(chart_obj: dict, sep: float = 9.0):
        it = sorted(
            [(k, _ang(chart_obj["bodies"][k]["longitude"])) for k in w_mod.ALL_CHART_BODIES if k in chart_obj["bodies"]],
            key=lambda x: x[1],
        )
        angs = [a for _, a in it]
        n = len(it)
        for _ in range(18):
            moved = False
            for i in range(n):
                j = (i + 1) % n
                diff = (angs[j] - angs[i]) % 360.0
                if diff < sep and n > 1:
                    push = (sep - diff) * 0.5
                    angs[i] = (angs[i] - push) % 360.0
                    angs[j] = (angs[j] + push) % 360.0
                    moved = True
            if not moved:
                break
        return [(it[i][0], angs[i]) for i in range(n)]

    parts = [
        f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" '
        f'xmlns="http://www.w3.org/2000/svg" style="background:#fff;border:1px solid #cbd5e1;border-radius:6px;">'
    ]
    for s_idx in range(12):
        a0 = _ang(s_idx * 30.0)
        a1 = (a0 + 30.0) % 360.0
        x0_o, y0_o = _xy(r_out, a0)
        x1_o, y1_o = _xy(r_out, a1)
        x1_i, y1_i = _xy(r_zod, a1)
        x0_i, y0_i = _xy(r_zod, a0)
        elem = w_mod.SIGN_ELEMENTS[s_idx]
        parts.append(
            f'<path d="M {x0_o:.1f},{y0_o:.1f} A {r_out:.1f},{r_out:.1f} 0 0 0 {x1_o:.1f},{y1_o:.1f} '
            f'L {x1_i:.1f},{y1_i:.1f} A {r_zod:.1f},{r_zod:.1f} 0 0 1 {x0_i:.1f},{y0_i:.1f} Z" '
            f'fill="{w_mod.ELEMENT_BG[elem]}" stroke="#475569" stroke-width="1"/>'
        )
        gx, gy = _xy((r_out + r_zod) * 0.5, (a0 + 15.0) % 360.0)
        parts.append(f'<text x="{gx:.1f}" y="{gy+3.5:.1f}" text-anchor="middle" font-size="9" font-family="{efam},Arial" font-weight="bold" fill="{w_mod.ELEMENT_COLORS[elem]}">{w_mod.SIGN_SHORT[s_idx]}</text>')

    parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_zod:.1f}" fill="#ffffff" stroke="#334155" stroke-width="1.4"/>')
    if is_bi:
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_mid:.1f}" fill="#ffffff" stroke="#94a3b8" stroke-width="1.0"/>')

    for h_idx in range(12):
        c_lon = cusps[h_idx]
        a_c = _ang(c_lon)
        is_ax = h_idx in (0, 3, 6, 9)
        x_in, y_in = _xy(r_hin, a_c)
        x_out, y_out = _xy(r_out if is_ax else r_zod, a_c)
        dash = "" if is_ax else ' stroke-dasharray="3,2"'
        parts.append(f'<line x1="{x_in:.1f}" y1="{y_in:.1f}" x2="{x_out:.1f}" y2="{y_out:.1f}" stroke="{"#1e293b" if is_ax else "#94a3b8"}" stroke-width="{"1.8" if is_ax else "0.9"}"{dash}/>')
        span = (cusps[(h_idx + 1) % 12] - c_lon) % 360.0
        hx, hy = _xy(r_hin + (r_mid - r_hin) * 0.16, (a_c + span * 0.5) % 360.0)
        parts.append(f'<text x="{hx:.1f}" y="{hy+3:.1f}" text-anchor="middle" font-size="{8.2*w_scale:.1f}" font-family="{efam},Arial" font-weight="bold" fill="#64748b">{h_idx+1}</text>')

    parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_hin:.1f}" fill="#f8fafc" stroke="#475569" stroke-width="1.2"/>')

    asps = (
        w_mod.compute_aspects_between_sets(inner_chart["bodies"], outer_chart["bodies"], same_chart=False, include_minor=False, orb_scale=0.6)
        if is_bi else [a for a in inner_chart["aspects"] if a["major"]]
    )
    src_b = outer_chart["bodies"] if is_bi else inner_chart["bodies"]
    for asp in asps[:36]:
        b1 = inner_chart["bodies"].get(asp["body1"])
        b2 = src_b.get(asp["body2"])
        if b1 and b2:
            x1, y1 = _xy(r_hub, _ang(b1["longitude"]))
            x2, y2 = _xy(r_hub, _ang(b2["longitude"]))
            parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{asp["color"]}" stroke-width="{"1.4" if asp["orb"] < 2.0 else "0.85"}"/>')

    r_in_lbl = r_hin + (r_mid - r_hin) * 0.65
    r_in_deg = r_hin + (r_mid - r_hin) * 0.36
    for k, disp_a in _spread(inner_chart, 9.5 if is_bi else 8.5):
        bd = inner_chart["bodies"][k]
        col = w_mod.BODY_COLORS.get(k, "#111")
        gx, gy = _xy(r_in_lbl, disp_a)
        tag = f"{w_mod.BODY_SHORT_NAMES.get(k, k[:2])}{'(R)' if bd['retrograde'] else ''}"
        parts.append(f'<text x="{gx:.1f}" y="{gy+3:.1f}" text-anchor="middle" font-size="{8.8*w_scale:.1f}" font-family="{efam},Arial" font-weight="bold" fill="{col}">{html.escape(tag)}</text>')
        dx, dy = _xy(r_in_deg, disp_a)
        parts.append(f'<text x="{dx:.1f}" y="{dy+2.5:.1f}" text-anchor="middle" font-size="{7.2*w_scale:.1f}" font-family="{efam},Arial" fill="#475569">{int(bd["deg_in_sign"]):02d}°</text>')

    if is_bi and outer_chart:
        r_o_lbl = r_mid + (r_zod - r_mid) * 0.62
        for k, disp_a in _spread(outer_chart, 9.0):
            bd = outer_chart["bodies"][k]
            gx, gy = _xy(r_o_lbl, disp_a)
            tag = f"{w_mod.BODY_SHORT_NAMES.get(k, k[:2])}{'(R)' if bd['retrograde'] else ''}"
            parts.append(f'<text x="{gx:.1f}" y="{gy+3:.1f}" text-anchor="middle" font-size="{8.0*w_scale:.1f}" font-family="{efam},Arial" font-weight="bold" fill="#0f766e">{html.escape(tag)}</text>')

    parts.append("</svg>")
    return "\n".join(parts)


def _render_western_temperament_svg(w_mod, w_chart: dict, pal: dict, fam: str) -> str:
    w, h = 680, 175
    efam = html.escape(fam)
    elems = w_chart["elements"]
    mods = w_chart["modalities"]
    tot_e = max(1.0, sum(elems.values()))
    tot_m = max(1.0, sum(mods.values()))
    mod_cols = {"Cardinal": "#b91c1c", "Fixed": "#0f766e", "Mutable": "#6d28d9"}
    parts = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="background:#fff;border:1px solid #cbd5e1;border-radius:6px;">']
    parts.append(f'<text x="14" y="22" font-size="11" font-family="{efam},Arial" font-weight="bold" fill="{pal.get("primary", "#10345c")}">Elements Balance</text>')
    parts.append(f'<text x="360" y="22" font-size="11" font-family="{efam},Arial" font-weight="bold" fill="{pal.get("primary", "#10345c")}">Modalities Balance</text>')
    for i, el in enumerate(("Fire", "Earth", "Air", "Water")):
        y = 38 + i * 31
        val = elems[el]
        bw = (val / tot_e) * 190.0
        parts.append(f'<text x="14" y="{y+12}" font-size="10" font-family="{efam},Arial" font-weight="bold" fill="{w_mod.ELEMENT_COLORS[el]}">{el}</text>')
        parts.append(f'<rect x="74" y="{y}" width="190" height="16" fill="#f1f5f9" stroke="#cbd5e1"/>')
        parts.append(f'<rect x="74" y="{y}" width="{bw:.1f}" height="16" fill="{w_mod.ELEMENT_COLORS[el]}"/>')
        parts.append(f'<text x="272" y="{y+12}" font-size="9.5" font-family="{efam},Arial" fill="#334155">{val:.1f} ({int(round(val/tot_e*100))}%)</text>')
    for i, md in enumerate(("Cardinal", "Fixed", "Mutable")):
        y = 42 + i * 38
        val = mods[md]
        bw = (val / tot_m) * 175.0
        parts.append(f'<text x="360" y="{y+12}" font-size="10" font-family="{efam},Arial" font-weight="bold" fill="{mod_cols[md]}">{md}</text>')
        parts.append(f'<rect x="430" y="{y}" width="175" height="16" fill="#f1f5f9" stroke="#cbd5e1"/>')
        parts.append(f'<rect x="430" y="{y}" width="{bw:.1f}" height="16" fill="{mod_cols[md]}"/>')
        parts.append(f'<text x="612" y="{y+12}" font-size="9.5" font-family="{efam},Arial" fill="#334155">{val:.1f} ({int(round(val/tot_m*100))}%)</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def _render_western_aspect_grid_svg(w_mod, w_chart: dict, pal: dict, fam: str) -> str:
    grid_bodies = [
        "Sun", "Moon", "Mercury", "Venus", "Mars",
        "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto",
        "North Node", "Chiron", "Ascendant", "Midheaven",
    ]
    n = len(grid_bodies)
    cell = 40
    pad = 10
    size = n * cell + 2 * pad
    lookup = {}
    for a in w_chart["aspects"]:
        lookup[(a["body1"], a["body2"])] = a
        lookup[(a["body2"], a["body1"])] = a

    primary = pal.get("primary", "#10345c")
    efam = html.escape(fam)
    parts = [f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" xmlns="http://www.w3.org/2000/svg" style="background:#fff;border:1px solid #cbd5e1;">']
    for r in range(n):
        b_r = grid_bodies[r]
        y0 = pad + r * cell
        for c in range(r + 1):
            b_c = grid_bodies[c]
            x0 = pad + c * cell
            if r == c:
                parts.append(f'<rect x="{x0}" y="{y0}" width="{cell}" height="{cell}" fill="{primary}" stroke="#94a3b8"/>')
                parts.append(f'<text x="{x0+cell/2:.1f}" y="{y0+cell/2+3:.1f}" text-anchor="middle" font-size="10.5" font-family="{efam},Arial" font-weight="bold" fill="#fff">{w_mod.BODY_SHORT_NAMES[b_r]}</text>')
            else:
                bg = "#f8fafc" if (r + c) % 2 == 0 else "#ffffff"
                parts.append(f'<rect x="{x0}" y="{y0}" width="{cell}" height="{cell}" fill="{bg}" stroke="#cbd5e1"/>')
                asp = lookup.get((b_r, b_c))
                if asp:
                    mot = "A" if asp["motion"] == "Applying" else "S"
                    parts.append(f'<text x="{x0+cell/2:.1f}" y="{y0+13}" text-anchor="middle" font-size="8.5" font-family="{efam},Arial" font-weight="bold" fill="{asp["color"]}">{asp["short_aspect"]}</text>')
                    parts.append(f'<text x="{x0+cell/2:.1f}" y="{y0+25}" text-anchor="middle" font-size="8.2" font-family="{efam},Arial" fill="#475569">{int(round(asp["orb"]))}°{mot}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def _render_acg_world_map_svg(w_mod, w_chart: dict, acg_lines: dict, reloc_eval: dict) -> str:
    svg_w, svg_h = 900.0, 450.0
    mx0, my0, mx1, my1 = 28.0, 10.0, svg_w - 10.0, svg_h - 20.0
    lat_min, lat_max = -75.0, 82.0
    img_uri = ""
    lon_anchors = [(-180.0, 0.0), (0.0, 0.5), (180.0, 1.0)]
    lat_anchors = [(-90.0, 1.0), (0.0, 0.5), (90.0, 0.0)]
    try:
        map_fp = w_mod.discover_default_map_image()
        if map_fp and w_mod.HAS_PIL:
            with w_mod.Image.open(map_fp) as raw_im:
                rgba = raw_im.convert("RGBA")
                bg = w_mod.Image.new("RGBA", rgba.size, (207, 232, 250, 255))
                rgb = w_mod.Image.alpha_composite(bg, rgba).convert("RGB")
                cal = w_mod.detect_map_edge_ticks(rgb)
                lon_anchors = cal["lon_anchors"]
                lat_anchors = cal["lat_anchors"]
                ib = cal["inner_box"]
                lat_min, lat_max = -90.0, 90.0
                if rgb.width > 1200:
                    nh = max(1, int(round(rgb.height * (1200.0 / rgb.width))))
                    rgb = rgb.resize((1200, nh), w_mod._PIL_RESAMPLE)
                buf = io.BytesIO()
                rgb.save(buf, format="PNG", optimize=True)
                img_uri = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
                svg_h = round(svg_w * (rgb.height / max(1.0, rgb.width)), 1)
                mx0, my0 = 2.0 + ib[0] * (svg_w - 4.0), 2.0 + ib[1] * (svg_h - 4.0)
                mx1, my1 = 2.0 + ib[2] * (svg_w - 4.0), 2.0 + ib[3] * (svg_h - 4.0)
    except Exception:
        img_uri = ""

    def _xy(lon: float, lat: float) -> tuple[float, float]:
        if img_uri:
            u = w_mod._interp_piecewise(lon, lon_anchors)
            v = w_mod._interp_piecewise(lat, lat_anchors)
            return 2.0 + u * (svg_w - 4.0), 2.0 + v * (svg_h - 4.0)
        u = (lon + 180.0) / 360.0
        v = (lat_max - max(lat_min, min(lat_max, lat))) / max(1.0, (lat_max - lat_min))
        return mx0 + u * (mx1 - mx0), my0 + v * (my1 - my0)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {svg_w:.1f} {svg_h:.1f}" style="width:100%;height:auto;border:1px solid #cbd5e1;border-radius:6px;">',
        f'<defs><clipPath id="acg-clip"><rect x="{mx0:.1f}" y="{my0:.1f}" width="{mx1-mx0:.1f}" height="{my1-my0:.1f}"/></clipPath></defs>',
    ]
    if img_uri:
        parts.append(f'<image href="{img_uri}" x="2" y="2" width="{svg_w-4:.1f}" height="{svg_h-4:.1f}" preserveAspectRatio="none"/>')
    else:
        parts.append(f'<rect x="{mx0:.1f}" y="{my0:.1f}" width="{mx1-mx0:.1f}" height="{my1-my0:.1f}" fill="#e0f2fe" stroke="#64748b"/>')
        parts.append('<g clip-path="url(#acg-clip)">')
        for _, poly in w_mod.WORLD_CONTINENTS:
            pts_s = " ".join(f"{_xy(lo, la)[0]:.1f},{_xy(lo, la)[1]:.1f}" for lo, la in poly)
            parts.append(f'<polygon points="{pts_s}" fill="#f8fafc" stroke="#94a3b8" stroke-width="0.9"/>')
        parts.append("</g>")

    parts.append('<g clip-path="url(#acg-clip)">')
    ang_styles = {"MC": (1.8, ""), "IC": (1.4, "5,3"), "ASC": (1.8, ""), "DSC": (1.4, "3,3")}
    for b_name, info in acg_lines.items():
        col = info["color"]
        tag = w_mod.BODY_SHORT_NAMES.get(b_name, b_name[:2])
        for ang, (wd, dash) in ang_styles.items():
            da = f' stroke-dasharray="{dash}"' if dash else ""
            for seg in info.get(ang, []):
                pts = [_xy(lo, la) for lo, la in seg if lat_min <= la <= lat_max]
                if len(pts) >= 2:
                    ps = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
                    if img_uri:
                        parts.append(f'<polyline points="{ps}" fill="none" stroke="#fff" stroke-opacity="0.8" stroke-width="{wd+1.4:.1f}"{da}/>')
                    parts.append(f'<polyline points="{ps}" fill="none" stroke="{col}" stroke-width="{wd:.1f}"{da}/>')
                    mid_x, mid_y = pts[len(pts) // 2]
                    if mx0 + 18 <= mid_x <= mx1 - 18 and my0 + 10 <= mid_y <= my1 - 10:
                        parts.append(f'<rect x="{mid_x-16:.1f}" y="{mid_y-6:.1f}" width="32" height="12" rx="2" fill="#fff" stroke="{col}" stroke-width="0.8"/>')
                        parts.append(f'<text x="{mid_x:.1f}" y="{mid_y+3:.1f}" text-anchor="middle" font-size="7" font-family="Segoe UI,Arial" font-weight="bold" fill="{col}">{tag}-{ang}</text>')

    meta = w_chart["meta"]
    bx, by = _xy(meta.lon_deg, meta.lat_deg)
    parts.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="5" fill="#16a34a" stroke="#fff" stroke-width="1.8"/>')
    if reloc_eval:
        tx, ty = _xy(reloc_eval["lon"], reloc_eval["lat"])
        parts.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="5.5" fill="#dc2626" stroke="#fff" stroke-width="1.8"/>')
    parts.append("</g></svg>")
    return "\n".join(parts)


def render_western_sections_html(chart: dict, options: dict, lang: str, add_heading_fn) -> list[str]:
    flags = ("inc_west_natal", "inc_west_cusps_temp", "inc_west_aspects", "inc_west_progressions", "inc_west_acg")
    if not any(options.get(k, False) for k in flags):
        return []

    w_mod = _get_west_mod()
    if w_mod is None:
        _hdr = add_heading_fn("Western Astrology (Tropical)")
        return ([_hdr] if isinstance(_hdr, str) and _hdr else []) + ["<p class='warning'>Western-Astrology.py module is unavailable.</p>"]

    meta = chart.get("meta")
    if meta is None:
        return []

    pal, fam = _palette_and_font(options)
    calc_cfg = chart.get("calc_config", {}) or {}
    hsys = str(options.get("west_house_system") or "Placidus")
    true_node = "true" in str(calc_cfg.get("node_mode", "True")).lower()
    client_name = str(options.get("client_name") or getattr(meta, "name", "Native"))

    w_meta = w_mod.BirthChartMeta(
        name=client_name,
        year=int(meta.year), month=int(meta.month), day=int(meta.day),
        hour=int(meta.hour), minute=int(meta.minute), second=float(getattr(meta, "second", 0.0)),
        tz_hours=float(getattr(meta, "tz_hours", 5.5)),
        lat_deg=float(getattr(meta, "lat_deg", 16.3067)),
        lon_deg=float(getattr(meta, "lon_deg", 80.4365)),
        place=f"{getattr(meta, 'place', 'Birth Place')}, {getattr(meta, 'country', '')}".strip(", "),
    )
    try:
        w_chart = w_mod.compute_western_chart(w_meta, house_system=hsys, true_node=true_node)
    except Exception as exc:
        _hdr = add_heading_fn("Western Astrology (Tropical)")
        return ([_hdr] if isinstance(_hdr, str) and _hdr else []) + [f"<p class='warning'>Western chart calculation error: {html.escape(str(exc))}</p>"]

    out: list[str] = []

    if options.get("inc_west_natal", False):
        _v3_uh = add_heading_fn(f"Western Astrology — Tropical Natal Wheel & Planetary Positions ({hsys})")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        wheel_svg = _render_western_wheel_svg(w_mod, w_chart, pal, fam, outer_chart=None, size=520)
        pos_rows = []
        for key in w_mod.ALL_CHART_BODIES:
            bd = w_chart["bodies"][key]
            mot = "Retrograde" if bd["retrograde"] else ("Angle" if bd["is_angle"] else "Direct")
            cls = " class='strong'" if bd["dignity"] in ("Domicile", "Exaltation") else ""
            pos_rows.append(
                f"<tr{cls}><td><strong>{html.escape(key)}</strong></td>"
                f"<td>{html.escape(bd['sign'])}</td><td>{html.escape(bd['dms'])}</td>"
                f"<td>House {bd['house']}</td><td>{html.escape(mot)}</td><td>{html.escape(bd['dignity'])}</td></tr>"
            )
        block = (
            f"<div class='chart-card' style='margin:6px auto 10px auto;'>"
            f"<div class='chart-caption'>Tropical Natal Wheel — {html.escape(client_name)} ({html.escape(hsys)} Houses)</div>"
            f"{wheel_svg}</div>"
            "<table><thead><tr><th>Body</th><th>Tropical Sign</th><th>Degree</th><th>House</th><th>Motion</th><th>Essential Dignity</th></tr></thead>"
            f"<tbody>{''.join(pos_rows)}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    if options.get("inc_west_cusps_temp", False):
        _v3_uh = add_heading_fn(f"Western Astrology — 12 House Cusps & Temperament Balance ({hsys})")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        temp_svg = _render_western_temperament_svg(w_mod, w_chart, pal, fam)
        cusp_rows = []
        for idx, c_lon in enumerate(w_chart["cusps"], 1):
            s_i = int(c_lon // 30.0) % 12
            cusp_rows.append(
                f"<tr><td><strong>House {idx}</strong></td><td>{html.escape(w_mod.ZODIAC_SIGNS[s_i])}</td>"
                f"<td>{html.escape(w_mod.format_dms(c_lon % 30.0, False))}</td></tr>"
            )
        hm_str = " | ".join(f"{k}: {v}" for k, v in w_chart["hemispheres"].items())
        block = (
            f"<div style='text-align:center;margin:6px 0 10px 0;'>{temp_svg}</div>"
            "<div class='basic-grid'>"
            f"<div class='basic-item'><strong>Chart Rulers:</strong> Modern: {html.escape(w_chart['chart_ruler_modern'])} | Traditional: {html.escape(w_chart['chart_ruler_traditional'])}</div>"
            f"<div class='basic-item'><strong>Sect:</strong> {'Day Chart' if w_chart['is_day_chart'] else 'Night Chart'}</div>"
            f"<div class='basic-item' style='grid-column:span 2;'><strong>Hemispheres:</strong> {html.escape(hm_str)}</div>"
            "</div>"
            "<table><thead><tr><th>Western House</th><th>Cusp Sign</th><th>Cusp Degree</th></tr></thead>"
            f"<tbody>{''.join(cusp_rows)}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    if options.get("inc_west_aspects", False):
        _v3_uh = add_heading_fn("Western Astrology — Aspect Matrix Grid & Complete Aspectarian")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        grid_svg = _render_western_aspect_grid_svg(w_mod, w_chart, pal, fam)
        asp_rows = []
        for a in w_chart["aspects"]:
            cls = " class='highlight'" if (a["major"] and a["orb"] <= 2.0) else ""
            asp_rows.append(
                f"<tr{cls}><td><strong>{html.escape(a['body1'])}</strong></td>"
                f"<td><strong>{html.escape(a['aspect'])}</strong> ({int(a['angle'])}°)</td>"
                f"<td><strong>{html.escape(a['body2'])}</strong></td>"
                f"<td>{html.escape(a['orb_str'])}</td><td>{html.escape(a['motion'])}</td>"
                f"<td>{html.escape(a['nature'])}</td></tr>"
            )
        block = (
            f"<div class='chart-card' style='margin:6px auto 10px auto;'>{grid_svg}</div>"
            "<table><thead><tr><th>Planet 1</th><th>Aspect</th><th>Planet 2</th><th>Orb</th><th>Motion</th><th>Nature</th></tr></thead>"
            f"<tbody>{''.join(asp_rows)}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    if options.get("inc_west_progressions", False):
        now_dt = datetime.datetime.now()
        _v3_uh = add_heading_fn(f"Western Astrology — Secondary Progressions & Solar Arc Directions ({now_dt.strftime('%d-%m-%Y')})")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        sub_blocks = []
        empty_asp = "<tr><td colspan=5>No tight major aspects within orb.</td></tr>"
        for mode in ("Secondary Progressions", "Solar Arc Directions"):
            t_ch = w_mod.compute_timed_chart(w_chart, now_dt, mode=mode)
            bi_svg = _render_western_wheel_svg(w_mod, w_chart, pal, fam, outer_chart=t_ch, size=460)
            inter = w_mod.compute_aspects_between_sets(w_chart["bodies"], t_ch["bodies"], same_chart=False, include_minor=False, orb_scale=0.5)
            rows = []
            for a in inter[:25]:
                ob = t_ch["bodies"][a["body2"]]
                nb = w_chart["bodies"][a["body1"]]
                rows.append(
                    f"<tr><td><strong>{html.escape(a['body2'])}</strong> ({html.escape(ob['sign'])} {int(ob['deg_in_sign']):02d}°)</td>"
                    f"<td><strong>{html.escape(a['aspect'])}</strong></td>"
                    f"<td><strong>{html.escape(a['body1'])}</strong> (House {nb['house']})</td>"
                    f"<td>{html.escape(a['orb_str'])}</td><td>{html.escape(a['motion'])}</td></tr>"
                )
            sub_blocks.append(
                f"<h3>{html.escape(t_ch.get('mode_label', mode))}</h3>"
                f"<div class='chart-card' style='margin:6px auto 8px auto;'>{bi_svg}</div>"
                "<table><thead><tr><th>Progressed / Directed Body</th><th>Aspect</th><th>Natal Body</th><th>Orb</th><th>Motion</th></tr></thead>"
                f"<tbody>{''.join(rows) if rows else empty_asp}</tbody></table>"
            )
        out.append(_loc_html("".join(sub_blocks), lang))

    if options.get("inc_west_acg", False):
        city_choice = str(options.get("west_acg_city") or "Birth Location").strip()
        if options.get("west_acg_lat") is not None and options.get("west_acg_lon") is not None:
            t_lat, t_lon, t_lbl = float(options["west_acg_lat"]), float(options["west_acg_lon"]), city_choice
        elif city_choice in w_mod.CITY_PRESETS:
            t_lat, t_lon, _ = w_mod.CITY_PRESETS[city_choice]
            t_lbl = city_choice
        elif city_choice and city_choice != "Birth Location":
            t_lat, t_lon, t_lbl = w_meta.lat_deg, w_meta.lon_deg, w_meta.place
            try:
                import places_catalog_manager as _pcm_w
                _p_hit = _pcm_w.find_exact_place(city_choice.split(",")[0].strip(), country=(city_choice.rsplit(",", 1)[-1].strip() if "," in city_choice else ""), label=city_choice)
                if _p_hit is None:
                    _p_list = _pcm_w.search_places(city_choice.split(",")[0].strip(), limit=1, min_chars=2)
                    _p_hit = _p_list[0] if _p_list else None
                if _p_hit is not None:
                    t_lat, t_lon = float(_p_hit["latitude"]), float(_p_hit["longitude"])
                    t_lbl = _p_hit.get("label") or city_choice
            except Exception:
                pass
        else:
            t_lat, t_lon, t_lbl = w_meta.lat_deg, w_meta.lon_deg, w_meta.place

        _v3_uh = add_heading_fn(f"Western Astrology — Astrocartography (ACG) World Map & Relocation ({t_lbl})")
        if isinstance(_v3_uh, str) and _v3_uh: out.append(_v3_uh)
        acg_lines = w_mod.compute_astrocartography_lines(w_chart, w_mod.PRIMARY_PLANETS)
        ev = w_mod.evaluate_astrocartography_location(w_chart, t_lat, t_lon, location_label=t_lbl, orb_deg=4.0)
        reloc = ev["reloc_chart"]
        map_svg = _render_acg_world_map_svg(w_mod, w_chart, acg_lines, ev)

        hit_rows = [
            f"<tr><td><strong>{html.escape(h['line_name'])}</strong></td>"
            f"<td>{h['orb_deg']:.2f}° (~{h['dist_km']} km {html.escape(h['direction'])})</td>"
            f"<td class='left'>{html.escape(h['summary'])}</td></tr>"
            for h in ev.get("hits", [])
        ] or ["<tr><td colspan=3>No planetary ACG line within 4.0° (~400 km) of this coordinate.</td></tr>"]

        shift_rows = []
        for pn in w_mod.PRIMARY_PLANETS:
            nb = w_chart["bodies"][pn]
            rb = reloc["bodies"][pn]
            cls = " class='highlight'" if nb["house"] != rb["house"] else ""
            shift_rows.append(
                f"<tr{cls}><td><strong>{html.escape(pn)}</strong></td>"
                f"<td>{html.escape(rb['sign'])} {html.escape(rb['dms'])}</td>"
                f"<td>House {nb['house']}</td><td><strong>House {rb['house']}</strong></td></tr>"
            )
        block = (
            f"<div style='margin:6px 0 10px 0;'>{map_svg}</div>"
            "<div class='basic-grid'>"
            f"<div class='basic-item'><strong>Relocated Ascendant:</strong> {html.escape(reloc['bodies']['Ascendant']['sign'])} {html.escape(reloc['bodies']['Ascendant']['dms'])} "
            f"(Natal: {html.escape(w_chart['bodies']['Ascendant']['sign'])} {html.escape(w_chart['bodies']['Ascendant']['dms'])})</div>"
            f"<div class='basic-item'><strong>Relocated Midheaven (MC):</strong> {html.escape(reloc['bodies']['Midheaven']['sign'])} {html.escape(reloc['bodies']['Midheaven']['dms'])} "
            f"(Natal: {html.escape(w_chart['bodies']['Midheaven']['sign'])} {html.escape(w_chart['bodies']['Midheaven']['dms'])})</div>"
            "</div>"
            "<table><thead><tr><th>Active ACG Line</th><th>Orb &amp; Distance</th><th>Astrocartography Theme</th></tr></thead>"
            f"<tbody>{''.join(hit_rows)}</tbody></table>"
            "<table><thead><tr><th>Planet</th><th>Tropical Position</th><th>Natal House</th><th>Relocated House</th></tr></thead>"
            f"<tbody>{''.join(shift_rows)}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    return out


# =============================================================================
# 7. MASTER DISPATCHER (CALLED FROM print_manager.generate_printable_html_document)
# =============================================================================


# =============================================================================
# VEDIC_PRINT_PARITY_PUS_V1 — 6 MISSING VEDIC TAB PRINT MODULES
#   (Dosha & Lal Kitab, Bhava Chalit, Sudarshana Chakra SVG,
#    5-Level Running Vimshottari, 30-deg Running Chart, Tajaka Neelakanthi)
# =============================================================================

def _get_part2_core_for_print():
    import sys as _sys
    mod = _sys.modules.get("antharyaami_part2")
    if mod is not None:
        return mod
    return _load_sibling_module("2-Antharyaami.py", "antharyaami_part2_print", existing_sys_key="antharyaami_part2")


def _clean_inline_dict_text(text: str) -> str:
    """Convert inline Python dict literals like {'Lagna': 3, 'Moon': 9} into clean readable text."""
    import ast as _ast_d
    import re as _re_d
    s = str(text or "")
    if "{" not in s or "}" not in s:
        return s

    def _rep(m):
        raw = m.group(0)
        try:
            obj = _ast_d.literal_eval(raw)
            if isinstance(obj, dict) and obj:
                parts = []
                for k, v in obj.items():
                    v_str = f"H{v}" if isinstance(v, int) else str(v)
                    parts.append(f"{k}: {v_str}")
                return ", ".join(parts)
        except Exception:
            pass
        return raw

    return _re_d.sub(r"\{[^{}]+\}", _rep, s)


def _normalize_remedy_obj(r):
    """Return a dict if r is a dict or stringified dict; otherwise return clean text."""
    import ast as _ast_d
    if isinstance(r, dict):
        return r
    s = str(r or "").strip()
    if s.startswith("{") and s.endswith("}"):
        try:
            obj = _ast_d.literal_eval(s)
            if isinstance(obj, dict):
                return obj
        except Exception:
            pass
    return s


def _is_empty_val(val) -> bool:
    s = str(val or "").strip()
    return (not s) or s.lower() in ("-", "—", "none", "n/a", "na")


def _format_remedy_html(r, compact: bool = False) -> str:
    """Render a remedy dict or string into clean, layman-readable HTML (zero raw dict syntax)."""
    obj = _normalize_remedy_obj(r)
    if not isinstance(obj, dict):
        return html.escape(str(obj))

    r_type = str(obj.get("type") or "").strip()
    r_text = str(obj.get("remedy") or "").strip()
    if r_type.startswith("LK "):
        r_type = r_type[3:].strip()

    head = (
        f"<strong>[{html.escape(r_type)}]</strong> {html.escape(r_text)}"
        if (r_type and not _is_empty_val(r_type))
        else f"<strong>{html.escape(r_text)}</strong>"
    )

    meta_bits: list[str] = []
    mantra = str(obj.get("mantra") or "").strip()
    if not _is_empty_val(mantra):
        meta_bits.append(f"<em>Mantra:</em> {html.escape(mantra)}")

    deity = str(obj.get("deity") or "").strip()
    if not _is_empty_val(deity) and deity.lower() != "any":
        meta_bits.append(f"<b>Deity:</b> {html.escape(deity)}")

    day = str(obj.get("day") or "").strip()
    timing = str(obj.get("timing") or "").strip()
    if not _is_empty_val(day) and day.lower() != "any":
        day_str = day + (f" ({timing})" if (not _is_empty_val(timing) and timing.lower() != "any") else "")
        meta_bits.append(f"<b>Day:</b> {html.escape(day_str)}")

    count = str(obj.get("count") or "").strip()
    if not _is_empty_val(count):
        meta_bits.append(f"<b>Schedule:</b> {html.escape(count.replace(' | ', ', '))}")

    daan = str(obj.get("daan") or "").strip()
    if not _is_empty_val(daan) and not compact:
        meta_bits.append(f"<b>Items/Daan:</b> {html.escape(daan)}")

    gem = str(obj.get("gem") or "").strip()
    if not _is_empty_val(gem):
        meta_bits.append(f"<b>Gem:</b> {html.escape(gem)}")

    if not compact:
        direction = str(obj.get("direction") or "").strip()
        if not _is_empty_val(direction) and direction.lower() != "any":
            meta_bits.append(f"<b>Direction:</b> {html.escape(direction)}")

        avoid = str(obj.get("avoidances") or "").strip()
        if not _is_empty_val(avoid):
            meta_bits.append(f"<b>Avoid:</b> {html.escape(avoid)}")

        notes = str(obj.get("notes") or "").strip()
        if not _is_empty_val(notes) and not notes.lower().startswith("quick summary:"):
            meta_bits.append(f"<b>Note:</b> {html.escape(notes)}")

    if meta_bits:
        sep = "<br/>" if not compact else " — "
        return f"{head}{sep}<span style='font-size:0.86em;color:#475569;'>{' · '.join(meta_bits)}</span>"
    return head


def _remedy_dedup_key(r) -> str:
    obj = _normalize_remedy_obj(r)
    if isinstance(obj, dict):
        rid = str(obj.get("remedy_id") or "").strip()
        if rid:
            return rid.lower()
        return f"{str(obj.get('type', '')).strip().lower()}|{str(obj.get('remedy', '')).strip().lower()}"
    return str(obj).strip().lower()


def _is_lalkitab_dosha_item(item: dict) -> bool:
    src = str(item.get("source", "")).strip().lower().replace(" ", "").replace("-", "")
    cat = str(item.get("category", "")).strip().lower()
    nm = str(item.get("name", "")).strip()
    return src in ("lalkitab", "lk") or nm.startswith("[LK]") or ("lal kitab" in cat) or ("lalkitab" in cat)


def render_vedic_dosha_remedies_html(chart: dict, options: dict, lang: str, add_heading_fn) -> list[str]:
    # DOSHA_CLEAN_FORMAT_V2
    if not options.get("inc_vedic_dosha_remedies", False):
        return []
    out: list[str] = []
    _hdr = add_heading_fn("Vedic Dosha & Remedy Analysis (Classical Jyotisha + Lal Kitab)")
    if isinstance(_hdr, str) and _hdr:
        out.append(_hdr)
    info_mod = _load_sibling_module("Info.py", "info_tab_print_mod", existing_sys_key="info_tab_gui")
    if info_mod is None or not hasattr(info_mod, "detect_combined_doshas_and_lalkitab"):
        out.append("<p class='warning'>Info.py Dosha &amp; Remedy engine is unavailable.</p>")
        return out
    try:
        items = info_mod.detect_combined_doshas_and_lalkitab(chart) or []
    except Exception as exc:
        out.append(f"<p class='warning'>Dosha analysis error: {html.escape(str(exc))}</p>")
        return out

    if not items:
        out.append("<p><em>No major Vedic Doshas or Lal Kitab afflictions detected for this horoscope.</em></p>")
        return out

    vedic_items = [x for x in items if not _is_lalkitab_dosha_item(x)]
    lk_items = [x for x in items if _is_lalkitab_dosha_item(x)]

    parts: list[str] = [
        f"<p><strong>Total Findings:</strong> {len(items)} "
        f"(Classical Vedic Doshas: {len(vedic_items)} &nbsp;|&nbsp; Lal Kitab Findings: {len(lk_items)})</p>"
    ]

    if vedic_items:
        # Detect universal boilerplate remedies repeated across >= 3 classical doshas
        rem_freq: dict[str, int] = {}
        rem_sample: dict[str, object] = {}
        for it in vedic_items:
            seen_local = set()
            for r in (it.get("remedies") or []):
                k = _remedy_dedup_key(r)
                if k and k not in seen_local:
                    seen_local.add(k)
                    rem_freq[k] = rem_freq.get(k, 0) + 1
                    rem_sample.setdefault(k, r)
        universal_keys = {k for k, cnt in rem_freq.items() if len(vedic_items) >= 3 and cnt >= max(3, len(vedic_items) // 2)}

        parts.append("<h3>1. Classical Vedic Doshas &amp; Traditional Remedies</h3>")
        for idx, it in enumerate(vedic_items, 1):
            raw_rems = it.get("remedies") or []
            specific_rems = []
            seen_r = set()
            for r in raw_rems:
                k = _remedy_dedup_key(r)
                if k in universal_keys or k in seen_r:
                    continue
                seen_r.add(k)
                specific_rems.append(r)

            rem_li = "".join(
                f"<li style='margin:3px 0;line-height:1.4;'>{_format_remedy_html(r, compact=False)}</li>"
                for r in specific_rems[:6]
            )
            detail_clean = _clean_inline_dict_text(str(it.get("detail") or "-"))
            canc = _clean_inline_dict_text(str(it.get("cancellation") or "").strip())
            parts.append(
                "<div class='bphs-yoga'>"
                f"<h3>{idx}. {html.escape(str(it.get('name', 'Dosha')))} "
                f"<span style='font-weight:normal;font-size:0.88em;'>[{html.escape(str(it.get('severity', 'Variable')))} · {html.escape(str(it.get('category', '-')))}]</span></h3>"
                f"<p><strong>Chart Condition:</strong> {html.escape(detail_clean)}</p>"
                f"<p><strong>Classical Effects:</strong> {html.escape(str(it.get('effects', '-')))}</p>"
                + (f"<p><strong>Cancellation / Mitigation:</strong> {html.escape(canc)}</p>" if canc else "")
                + (f"<p><strong>Specific Remedies:</strong></p><ul style='margin:3px 0 4px 18px;padding-left:4px;'>{rem_li}</ul>" if rem_li else "")
                + "</div>"
            )

        if universal_keys:
            univ_li = "".join(
                f"<li style='margin:3px 0;line-height:1.4;'>{_format_remedy_html(rem_sample[k], compact=False)}</li>"
                for k in universal_keys
            )
            parts.append(
                "<div class='bphs-yoga' style='border-left-color:#15803d;background:#f8fafc;padding:8px 12px;'>"
                "<h3>Universal Protective Remedies (Recommended Across All Classical Doshas Above)</h3>"
                f"<ul style='margin:3px 0 4px 18px;padding-left:4px;'>{univ_li}</ul>"
                "</div>"
            )

    if lk_items:
        parts.append("<h3>2. Lal Kitab Predictions, Karmic Rules &amp; Upayas</h3>")
        rows = []
        for idx, it in enumerate(lk_items, 1):
            nm = str(it.get("name", "-")).strip()
            if nm.startswith("[LK]"):
                nm = nm[4:].strip()
            cat = str(it.get("sub_group") or it.get("category") or "-").replace("Lal Kitab - ", "").strip()
            sev = str(it.get("severity", "-")).strip()
            cond_txt = _clean_inline_dict_text(str(it.get("detail") or "").strip())
            eff_txt = str(it.get("effects") or it.get("practical_summary") or "").strip()
            ind_parts = []
            if eff_txt:
                ind_parts.append(html.escape(eff_txt))
            if cond_txt and cond_txt.lower() not in eff_txt.lower():
                ind_parts.append(f"<span style='font-size:0.86em;color:#475569;'><b>Condition:</b> {html.escape(cond_txt)}</span>")

            seen_lk = set()
            lk_rem_blocks = []
            for r in (it.get("remedies") or []):
                k = _remedy_dedup_key(r)
                if k in seen_lk:
                    continue
                seen_lk.add(k)
                lk_rem_blocks.append(f"<div style='margin:2px 0;'>• {_format_remedy_html(r, compact=True)}</div>")
                if len(lk_rem_blocks) >= 4:
                    break

            sev_low = sev.lower()
            cls = " class='highlight'" if "high" in sev_low else (" class='strong'" if "positive" in sev_low else "")
            rows.append(
                f"<tr{cls}><td>{idx}</td>"
                f"<td class='left'><strong>{html.escape(nm)}</strong><br/>"
                f"<span style='font-size:0.84em;color:#555;'>{html.escape(cat)}</span></td>"
                f"<td><strong>{html.escape(sev)}</strong></td>"
                f"<td class='left'>{'<br/>'.join(ind_parts) or '-'}</td>"
                f"<td class='left'>{''.join(lk_rem_blocks) or '-'}</td></tr>"
            )
        parts.append(
            "<table><thead><tr>"
            "<th style='width:4%;'>#</th>"
            "<th style='width:18%;'>Lal Kitab Rule</th>"
            "<th style='width:9%;'>Level</th>"
            "<th style='width:31%;'>Indication &amp; Chart Condition</th>"
            "<th style='width:38%;'>Lal Kitab Upayas (Remedies)</th>"
            f"</tr></thead><tbody>{''.join(rows)}</tbody></table>"
        )

    out.append(_loc_html("".join(parts), lang))
    return out


def render_bhava_chalit_section_html(chart: dict, options: dict, lang: str, style: str, add_heading_fn) -> list[str]:
    if not options.get("inc_bhava_chalit", False):
        return []
    planets = chart.get("planets") or {}
    if "Ascendant" not in planets:
        return []
    out: list[str] = []
    _hdr = add_heading_fn("Bhava Chalit (Cuspal ±15° Equal-House) Chart & Shifted Planets")
    if isinstance(_hdr, str) and _hdr:
        out.append(_hdr)

    asc_d = planets["Ascendant"]
    asc_lon = float(asc_d.get("longitude", (int(asc_d.get("sign_num", 1)) - 1) * 30.0 + float(asc_d.get("deg_in_sign", 0.0)))) % 360.0
    asc_sign = int(asc_d.get("sign_num", 1))
    b1_start = (asc_lon - 15.0) % 360.0

    import copy as _cp
    bc_chart = _cp.deepcopy(chart)
    rows = []
    shifted_list = []

    for body, d in planets.items():
        lon = float(d.get("longitude", (int(d.get("sign_num", 1)) - 1) * 30.0 + float(d.get("deg_in_sign", 0.0)))) % 360.0
        rashi_sign = int(d.get("sign_num", 1))
        rashi_house = int(d.get("house", ((rashi_sign - asc_sign) % 12) + 1))
        if body == "Ascendant":
            bh_house = 1
            bh_sign = asc_sign
        else:
            bh_house = int(((lon - b1_start) % 360.0) // 30.0) + 1
            bh_sign = ((asc_sign - 1 + (bh_house - 1)) % 12) + 1

        is_shift = (bh_house != rashi_house)
        if is_shift:
            shifted_list.append(f"{body} (H{rashi_house}→H{bh_house})")
        bc_p = bc_chart["planets"][body]
        bc_p["sign_num"] = bh_sign
        bc_p["sign"] = RASHIS[bh_sign - 1]
        bc_p["house"] = bh_house
        bc_p.setdefault("vargas", {})["D1"] = bh_sign

        cls = " class='highlight'" if is_shift else ""
        dms_s = str(d.get("dms") or f"{lon % 30.0:.2f}°")
        st_s = "<strong>SHIFTED</strong>" if is_shift else "Same"
        rows.append(
            f"<tr{cls}><td><strong>{html.escape(body)}</strong></td>"
            f"<td>{html.escape(RASHIS[rashi_sign - 1])} (H{rashi_house})</td>"
            f"<td>{html.escape(dms_s)}</td>"
            f"<td><strong>House {bh_house} ({html.escape(RASHIS[bh_sign - 1])})</strong></td>"
            f"<td>{st_s}</td></tr>"
        )

    from print_manager import render_varga_south_indian_svg, render_varga_north_indian_svg
    render_fn = render_varga_south_indian_svg if style == "South Indian" else render_varga_north_indian_svg
    client_name = str(options.get("client_name") or getattr(chart.get("meta"), "name", "Native"))
    svg_bc = render_fn(bc_chart, "D1", size=280, lang=lang, client_name=f"{client_name} — Bhava Chalit")

    block = (
        f"<p><strong>Ascendant Midpoint (Bhava Madhya):</strong> {html.escape(RASHIS[asc_sign - 1])} {asc_lon % 30.0:.2f}° "
        f"&nbsp;|&nbsp; <strong>House 1 Span:</strong> {b1_start:.2f}° – {(b1_start + 30.0) % 360.0:.2f}° "
        f"&nbsp;|&nbsp; <strong>Shifted Grahas:</strong> {html.escape(', '.join(shifted_list) or 'None')}</p>"
        f"<div class='chart-card' style='margin:6px auto 10px auto;'>"
        f"<div class='chart-caption'>Bhava Chalit Chart ({html.escape(style)})</div>{svg_bc}</div>"
        "<table><thead><tr><th>Planet</th><th>D1 Rashi (House)</th><th>Sidereal DMS</th>"
        "<th>Bhava Chalit Placement</th><th>Shift Status</th></tr></thead>"
        f"<tbody>{''.join(rows)}</tbody></table>"
    )
    out.append(_loc_html(block, lang))
    return out


def _render_sudarshana_svg_for_print(chart: dict, preset: str, pal: dict, fam: str, lang: str, size: int = 440) -> str:
    """Render a crisp 3-Ring Clockwise Vector SVG Sudarshana Chakra with functional planet colors."""
    import planet_hover_helper as _phh
    from print_manager import tr_planet_short
    planets = chart.get("planets") or {}
    asc_s = int(planets["Ascendant"]["sign_num"])
    moon_s = int(planets.get("Moon", planets["Ascendant"])["sign_num"])
    sun_s = int(planets.get("Sun", planets["Ascendant"])["sign_num"])

    def _build_ring_from_ref(c_obj: dict, varga: str, ref_sign: int, badge: str) -> dict:
        h_map: dict[int, list[tuple[str, str]]] = {h: [] for h in range(1, 13)}
        for body, d in (c_obj.get("planets") or {}).items():
            if body == "Ascendant":
                continue
            ps = int((d.get("vargas") or {}).get(varga, d.get("sign_num", 1)))
            hn = ((ps - ref_sign) % 12) + 1
            tok = tr_planet_short(body, bool(d.get("retrograde")), lang)
            h_map[hn].append((body, tok))
        return {"chart": c_obj, "asc_sign": ref_sign, "badge": badge, "houses": h_map}

    if "Transit" in preset:
        d9_asc = int((planets["Ascendant"].get("vargas") or {}).get("D9", planets["Ascendant"].get("d9_sign_num", asc_s)))
        tr_chart = chart
        try:
            from astro_engine import JHDData, compute_chart
            meta = chart.get("meta")
            now_dt = datetime.datetime.now()
            tj = JHDData(
                "Transit", now_dt.month, now_dt.day, now_dt.year, now_dt.hour, now_dt.minute, 0.0,
                float(getattr(meta, "tz_hours", 5.5)) if meta else 5.5,
                float(getattr(meta, "lon_deg", 80.4365)) if meta else 80.4365,
                float(getattr(meta, "lat_deg", 16.3067)) if meta else 16.3067,
                0.0, str(getattr(meta, "place", "")) if meta else "", str(getattr(meta, "country", "")) if meta else "",
            )
            tr_chart = compute_chart(tj)
        except Exception:
            pass
        rings = [
            _build_ring_from_ref(chart, "D1", asc_s, "D1"),
            _build_ring_from_ref(chart, "D9", d9_asc, "D9"),
            _build_ring_from_ref(tr_chart, "D1", asc_s, "Tr"),
        ]
    else:
        rings = [
            _build_ring_from_ref(chart, "D1", asc_s, "Lg"),
            _build_ring_from_ref(chart, "D1", moon_s, "Ch"),
            _build_ring_from_ref(chart, "D1", sun_s, "Su"),
        ]

    centers_norm = [
        {1:(0.0,0.338),2:(0.228,0.360),3:(0.360,0.228),4:(0.338,0.0),5:(0.360,-0.228),6:(0.228,-0.360),
         7:(0.0,-0.338),8:(-0.228,-0.360),9:(-0.360,-0.228),10:(-0.338,0.0),11:(-0.360,0.228),12:(-0.228,0.360)},
        {1:(0.0,0.650),2:(0.315,0.576),3:(0.576,0.315),4:(0.650,0.0),5:(0.576,-0.315),6:(0.315,-0.576),
         7:(0.0,-0.650),8:(-0.315,-0.576),9:(-0.576,-0.315),10:(-0.650,0.0),11:(-0.576,0.315),12:(-0.315,0.576)},
        {1:(0.0,0.882),2:(0.400,0.782),3:(0.782,0.400),4:(0.882,0.0),5:(0.782,-0.400),6:(0.400,-0.782),
         7:(0.0,-0.882),8:(-0.400,-0.782),9:(-0.782,-0.400),10:(-0.882,0.0),11:(-0.782,0.400),12:(-0.400,0.782)},
    ]
    ring_style = [
        ("#E67E22", "#C25700", "#FFFBF5"),
        ("#0F294D", "#0F294D", "#F8FAFC"),
        ("#DC2626", "#B91C1C", "#FFFFFF"),
    ]
    cx = cy = size / 2.0
    R = size / 2.0 - 22.0
    s_box = 0.145 * R
    r1, r2, r3 = 0.54 * R, 0.77 * R, R
    efam = html.escape(fam)
    primary = pal.get("primary", "#10345c")

    parts = [
        f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" xmlns="http://www.w3.org/2000/svg" '
        f'style="background:#fff;border:1px solid #cbd5e1;border-radius:6px;">'
    ]
    for idx, rad in ((2, r3), (1, r2), (0, r1)):
        bcol, _, tint = ring_style[idx]
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rad:.1f}" fill="{tint}" stroke="{bcol}" stroke-width="2.0"/>')

    span_hv = math.sqrt(max(1.0, r3 * r3 - s_box * s_box))
    parts.extend([
        f'<line x1="{cx-s_box:.1f}" y1="{cy-span_hv:.1f}" x2="{cx-s_box:.1f}" y2="{cy+span_hv:.1f}" stroke="#1E293B" stroke-width="1.0"/>',
        f'<line x1="{cx+s_box:.1f}" y1="{cy-span_hv:.1f}" x2="{cx+s_box:.1f}" y2="{cy+span_hv:.1f}" stroke="#1E293B" stroke-width="1.0"/>',
        f'<line x1="{cx-span_hv:.1f}" y1="{cy-s_box:.1f}" x2="{cx+span_hv:.1f}" y2="{cy-s_box:.1f}" stroke="#1E293B" stroke-width="1.0"/>',
        f'<line x1="{cx-span_hv:.1f}" y1="{cy+s_box:.1f}" x2="{cx+span_hv:.1f}" y2="{cy+s_box:.1f}" stroke="#1E293B" stroke-width="1.0"/>',
    ])
    diag_end = r3 / math.sqrt(2.0)
    for sx, sy in ((1, -1), (1, 1), (-1, 1), (-1, -1)):
        parts.append(
            f'<line x1="{cx+sx*s_box:.1f}" y1="{cy+sy*s_box:.1f}" '
            f'x2="{cx+sx*diag_end:.1f}" y2="{cy+sy*diag_end:.1f}" stroke="#1E293B" stroke-width="1.0"/>'
        )
    for idx, rad in ((2, r3), (1, r2), (0, r1)):
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rad:.1f}" fill="none" stroke="{ring_style[idx][0]}" stroke-width="2.2"/>')

    parts.append(f'<rect x="{cx-s_box:.1f}" y="{cy-s_box:.1f}" width="{2*s_box:.1f}" height="{2*s_box:.1f}" fill="#fff" stroke="#1E293B" stroke-width="1.2"/>')
    parts.append(f'<text x="{cx:.1f}" y="{cy-3:.1f}" text-anchor="middle" font-size="8.2" font-family="{efam},Nirmala UI,Arial" font-weight="bold" fill="{primary}">Sudarshana</text>')
    parts.append(f'<text x="{cx:.1f}" y="{cy+8:.1f}" text-anchor="middle" font-size="8.2" font-family="{efam},Nirmala UI,Arial" font-weight="bold" fill="{primary}">Chakra</text>')

    for h_num in range(1, 13):
        ang = math.radians(90.0 - (h_num - 1) * 30.0)
        tx = cx + (r3 + 11.0) * math.cos(ang)
        ty = cy - (r3 + 11.0) * math.sin(ang) + 3.0
        parts.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="middle" font-size="8.5" font-family="{efam},Arial" font-weight="bold" fill="#64748B">H{h_num}</text>')

    for r_idx, r_data in enumerate(rings):
        _, ncol, _ = ring_style[r_idx]
        r_ch = r_data["chart"]
        a_s = r_data["asc_sign"]
        badge = r_data["badge"]
        for h_num in range(1, 13):
            nx, ny = centers_norm[r_idx][h_num]
            px, py = cx + nx * R, cy - ny * R
            rashi_n = ((a_s + h_num - 2) % 12) + 1
            hdr = f"{rashi_n}·{badge}" if h_num == 1 else str(rashi_n)
            p_items = r_data["houses"].get(h_num, [])
            if not p_items:
                parts.append(f'<text x="{px:.1f}" y="{py+3:.1f}" text-anchor="middle" font-size="8.0" font-family="{efam},Arial" font-weight="bold" fill="{ncol}">{html.escape(hdr)}</text>')
                continue
            chunks = [p_items[i:i + 2] for i in range(0, len(p_items), 2)]
            fs = 7.8 if len(chunks) <= 2 else 6.6
            lh = fs + 1.8
            tot_h = 9.5 + len(chunks) * lh
            top_y = py - tot_h / 2.0 + 7.5
            parts.append(f'<text x="{px:.1f}" y="{top_y:.1f}" text-anchor="middle" font-size="7.6" font-family="{efam},Arial" font-weight="bold" fill="{ncol}">{html.escape(hdr)}</text>')
            for ci, grp in enumerate(chunks):
                tspans = []
                for gi, (bn, tok) in enumerate(grp):
                    col_p = _phh.get_planet_color_for_vedic_chart(r_ch, bn)
                    sep = " " if gi > 0 else ""
                    tspans.append(f'{sep}<tspan fill="{col_p}" font-weight="bold">{html.escape(tok)}</tspan>')
                parts.append(f'<text x="{px:.1f}" y="{top_y + 9.5 + ci * lh:.1f}" text-anchor="middle" font-size="{fs:.1f}" font-family="{efam},Nirmala UI,Arial">{"".join(tspans)}</text>')

    parts.append("</svg>")
    return "\n".join(parts)


def render_sudarshana_chakra_section_html(chart: dict, options: dict, lang: str, add_heading_fn) -> list[str]:
    if not options.get("inc_sudarshana_chakra", False):
        return []
    if "Ascendant" not in (chart.get("planets") or {}):
        return []
    out: list[str] = []
    preset = str(options.get("sudarshana_preset") or "Classic (Lagna / Chandra / Surya)")
    _hdr = add_heading_fn(f"Sudarshana Chakra — 3-Ring Clockwise Chart ({preset})")
    if isinstance(_hdr, str) and _hdr:
        out.append(_hdr)
    pal, fam = _palette_and_font(options)
    svg = _render_sudarshana_svg_for_print(chart, preset, pal, fam, lang, size=440)
    leg = (
        "Inner Ring (Saffron): Lagna (D1) · Middle Ring (Navy): Chandra Lagna (Moon) · Outer Ring (Crimson): Surya Lagna (Sun)"
        if "Classic" in preset
        else "Inner Ring (Saffron): Lagna (D1) · Middle Ring (Navy): Navamsa (D9) · Outer Ring (Crimson): Current Transit (Gochara)"
    )
    block = (
        f"<div class='chart-card' style='margin:6px auto 8px auto;'>{svg}"
        f"<div class='chart-caption' style='margin-top:6px;font-weight:normal;'>{html.escape(leg)}</div></div>"
    )
    out.append(_loc_html(block, lang))
    return out


def render_dasha_5level_section_html(chart: dict, options: dict, lang: str, add_heading_fn) -> list[str]:
    if not options.get("inc_dasha_5level", False):
        return []
    planets = chart.get("planets") or {}
    meta = chart.get("meta")
    if "Moon" not in planets or meta is None:
        return []

    out: list[str] = []
    now_dt = datetime.datetime.now()
    _hdr = add_heading_fn(f"Vimshottari 5-Level Active Dasha Stack — MD → AD → PD → Sookshma → Prana ({now_dt.strftime('%d-%m-%Y')})")
    if isinstance(_hdr, str) and _hdr:
        out.append(_hdr)

    lords_seq = ["Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"]
    yrs_map = {"Ketu": 7.0, "Venus": 20.0, "Sun": 6.0, "Moon": 10.0, "Mars": 7.0, "Rahu": 18.0, "Jupiter": 16.0, "Saturn": 19.0, "Mercury": 17.0}
    year_days = 365.2425
    moon_lon = float(planets["Moon"].get("longitude", 0.0)) % 360.0
    birth_dt = datetime.datetime(
        int(meta.year), int(meta.month), int(meta.day),
        int(meta.hour), int(meta.minute), min(59, max(0, int(round(float(getattr(meta, "second", 0.0)))))),
    )

    nak_span = 360.0 / 27.0
    nak_idx = int(moon_lon / nak_span)
    frac_rem = 1.0 - ((moon_lon % nak_span) / nak_span)
    start_idx = nak_idx % 9
    cur = birth_dt
    md_nodes = []
    for i in range(9):
        ld = lords_seq[(start_idx + i) % 9]
        tot_y = yrs_map[ld]
        act_y = tot_y * frac_rem if i == 0 else tot_y
        e_end = cur + datetime.timedelta(days=act_y * year_days)
        f_start = e_end - datetime.timedelta(days=tot_y * year_days)
        md_nodes.append({"level": 0, "lord": ld, "eff_start": cur, "eff_end": e_end, "full_start": f_start, "full_end": e_end})
        cur = e_end

    def _sub_nodes(parent: dict) -> list[dict]:
        lvl = parent["level"] + 1
        s_idx = lords_seq.index(parent["lord"])
        tot_d = (parent["full_end"] - parent["full_start"]).total_seconds() / 86400.0
        c = parent["full_start"]
        res = []
        for k in range(9):
            ld = lords_seq[(s_idx + k) % 9]
            sd = tot_d * (yrs_map[ld] / 120.0)
            nx = c + datetime.timedelta(days=sd)
            if nx > birth_dt:
                res.append({"level": lvl, "lord": ld, "eff_start": max(c, birth_dt), "eff_end": nx, "full_start": c, "full_end": nx})
            c = nx
        return res

    lvl_names = ["1. Maha Dasha (MD)", "2. Antar Dasha (AD)", "3. Pratyantar Dasha (PD)", "4. Sookshma Dasha (SD)", "5. Prana Dasha (PrD)"]
    chain = []
    scan = md_nodes
    sd_siblings, prd_siblings = [], []
    for lvl in range(5):
        hit = next((n for n in scan if n["eff_start"] <= now_dt < n["eff_end"]), None)
        if hit is None:
            break
        chain.append((lvl_names[lvl], hit))
        if lvl == 3:
            sd_siblings = list(scan)
        elif lvl == 4:
            prd_siblings = list(scan)
        if lvl < 4:
            scan = _sub_nodes(hit)

    def _fdt(dt_v: datetime.datetime, lvl: int) -> str:
        return dt_v.strftime("%Y-%m-%d %H:%M") if lvl >= 3 else dt_v.strftime("%Y-%m-%d")

    def _fdur(a: datetime.datetime, b: datetime.datetime) -> str:
        days = (b - a).total_seconds() / 86400.0
        if days >= 365.0:
            return f"{days / year_days:.2f} yrs"
        if days >= 30.0:
            return f"{days / 30.4375:.1f} mos"
        if days >= 1.0:
            return f"{days:.1f} days"
        return f"{days * 24.0:.1f} hrs"

    c_rows = [
        f"<tr class='highlight'><td class='left'><strong>{html.escape(lbl)}</strong></td>"
        f"<td><strong>{html.escape(nd['lord'])}</strong></td>"
        f"<td>{_fdt(nd['eff_start'], nd['level'])}</td>"
        f"<td>{_fdt(nd['eff_end'], nd['level'])}</td>"
        f"<td>{_fdur(nd['eff_start'], nd['eff_end'])}</td></tr>"
        for lbl, nd in chain
    ]
    sd_rows = "".join(
        f"<tr class='{'strong' if (n['eff_start'] <= now_dt < n['eff_end']) else ''}'>"
        f"<td><strong>{html.escape(n['lord'])}</strong></td>"
        f"<td>{_fdt(n['eff_start'], 3)}</td><td>{_fdt(n['eff_end'], 3)}</td>"
        f"<td>{_fdur(n['eff_start'], n['eff_end'])}</td></tr>"
        for n in sd_siblings
    )
    prd_rows = "".join(
        f"<tr class='{'highlight' if (n['eff_start'] <= now_dt < n['eff_end']) else ''}'>"
        f"<td><strong>{html.escape(n['lord'])}</strong></td>"
        f"<td>{_fdt(n['eff_start'], 4)}</td><td>{_fdt(n['eff_end'], 4)}</td>"
        f"<td>{_fdur(n['eff_start'], n['eff_end'])}</td></tr>"
        for n in prd_siblings
    )

    path_str = " → ".join(nd["lord"] for _, nd in chain) or "-"
    block = (
        f"<p><strong>Active 5-Level Path ({now_dt.strftime('%d-%b-%Y %H:%M')}):</strong> <strong>{html.escape(path_str)}</strong></p>"
        "<table><thead><tr><th>Level</th><th>Lord</th><th>Start</th><th>End</th><th>Duration</th></tr></thead>"
        f"<tbody>{''.join(c_rows)}</tbody></table>"
        + ("<h3>Sookshma Dasha (Level 4) Sequence in Current Pratyantar</h3>"
           "<table><thead><tr><th>Sookshma Lord</th><th>Start</th><th>End</th><th>Duration</th></tr></thead>"
           f"<tbody>{sd_rows}</tbody></table>" if sd_rows else "")
        + ("<h3>Prana Dasha (Level 5) Sequence in Current Sookshma</h3>"
           "<table><thead><tr><th>Prana Lord</th><th>Start</th><th>End</th><th>Duration</th></tr></thead>"
           f"<tbody>{prd_rows}</tbody></table>" if prd_rows else "")
    )
    out.append(_loc_html(block, lang))
    return out


def render_uniform_30_running_html(chart: dict, options: dict, lang: str, style: str, add_heading_fn) -> list[str]:
    if not options.get("inc_uniform_30_running", False):
        return []
    out: list[str] = []
    try:
        years = float(options.get("running_years", 1.0))
    except Exception:
        years = 1.0
    direction = str(options.get("node_direction") or "Forward")
    _hdr = add_heading_fn(f"30° Running Chart — Uniform Progression ({years:g} yr, Nodes {direction})")
    if isinstance(_hdr, str) and _hdr:
        out.append(_hdr)
    try:
        import advanced_methods as _am
        res = _am.compute_uniform_progression(chart, years, direction)
    except Exception as exc:
        out.append(f"<p class='warning'>30° Running Chart error: {html.escape(str(exc))}</p>")
        return out

    rows = []
    for body, pos in res["planets"].items():
        base_s = chart["planets"][body]["sign"]
        rows.append(
            f"<tr><td><strong>{html.escape(body)}</strong></td>"
            f"<td>{html.escape(base_s)}</td>"
            f"<td><strong>{html.escape(pos['sign'])}</strong></td>"
            f"<td>{pos['deg_in_sign']:.2f}°</td>"
            f"<td>{html.escape(pos['nakshatra'])} (P{pos['pada']})</td>"
            f"<td>{html.escape(pos['d9_sign'])}</td></tr>"
        )
    block = (
        f"<p><strong>Offset:</strong> {years:g} year(s) | Standard Bodies &amp; Ascendant: +{30.0 * years:g}° | "
        f"Rahu/Ketu: {'+' if direction == 'Forward' else '-'}{30.0 * years:g}°</p>"
        "<table><thead><tr><th>Body</th><th>Natal Sign</th><th>Progressed Sign</th>"
        "<th>Degree</th><th>Nakshatra (Pada)</th><th>D9 Sign</th></tr></thead>"
        f"<tbody>{''.join(rows)}</tbody></table>"
    )
    out.append(_loc_html(block, lang))
    return out


def render_tajaka_analysis_html(chart: dict, options: dict, lang: str, style: str, add_heading_fn) -> list[str]:
    if not options.get("inc_tajaka_analysis", False):
        return []
    out: list[str] = []
    yr = int(options.get("varshaphal_year") or datetime.datetime.now().year)
    _hdr = add_heading_fn(f"Tajaka Neelakanthi Annual Analysis — Varsheshwara, Pancha-Adhikaris & Yogas ({yr})")
    if isinstance(_hdr, str) and _hdr:
        out.append(_hdr)

    core = _get_part2_core_for_print()
    if core is None or not hasattr(core, "compute_tajaka_base_chart"):
        out.append("<p class='warning'>Tajaka analysis engine (2-Antharyaami.py) is unavailable.</p>")
        return out

    try:
        tj_chart = core.compute_tajaka_base_chart(chart, yr)
        tj = tj_chart.get("tajaka_analysis") or {}
    except Exception as exc:
        out.append(f"<p class='warning'>Tajaka calculation error ({yr}): {html.escape(str(exc))}</p>")
        return out

    from print_manager import render_varga_south_indian_svg, render_varga_north_indian_svg
    render_fn = render_varga_south_indian_svg if style == "South Indian" else render_varga_north_indian_svg
    svg_tj = render_fn(tj_chart, "D1", size=260, lang=lang, client_name=f"Tajaka {yr}")

    pa_rows = "".join(
        f"<tr class='{'strong' if pl == tj.get('varsheshwara') else ''}'>"
        f"<td class='left'><strong>{html.escape(role)}</strong></td>"
        f"<td><strong>{html.escape(pl)}</strong></td>"
        f"<td>{html.escape(tj_chart['planets'][pl]['sign'])} (H{tj_chart['planets'][pl]['house']})</td></tr>"
        for role, pl in (tj.get("pancha_adhikaris") or [])
    )
    yogas = tj.get("tajaka_yogas") or []
    y_txt = " | ".join(yogas) if yogas else "No tight Ithasala / Easarapha Yogas among Lagna, Muntha & Varsheshwara."

    block = (
        "<div class='basic-grid'>"
        f"<div class='basic-item'><strong>Target Year / Completed Years:</strong> {yr} ({tj.get('completed_years', '-')} yrs)</div>"
        f"<div class='basic-item'><strong>Varsheshwara (Lord of the Year):</strong> <strong>{html.escape(str(tj.get('varsheshwara', '-')))}</strong> ({html.escape(str(tj.get('varsheshwara_role', '-')))})</div>"
        f"<div class='basic-item'><strong>Muntha:</strong> {html.escape(str(tj.get('muntha_sign', '-')))} — House {tj.get('muntha_house', '-')} (Lord: {html.escape(str(tj.get('muntha_lord', '-')))})</div>"
        f"<div class='basic-item'><strong>Annual Birth Sect:</strong> {'Day Return' if tj.get('is_day_birth') else 'Night Return'}</div>"
        "</div>"
        f"<div class='chart-card' style='margin:6px auto 10px auto;'>"
        f"<div class='chart-caption'>Tajaka Solar Return Chart ({yr} · {html.escape(style)})</div>{svg_tj}</div>"
        "<h3>Pancha-Adhikaris (5 Annual Office-Bearers)</h3>"
        "<table><thead><tr><th>Office / Role</th><th>Planet</th><th>Tajaka Placement</th></tr></thead>"
        f"<tbody>{pa_rows}</tbody></table>"
        f"<p><strong>Active Tajaka Yogas (Ithasala / Easarapha):</strong> {html.escape(y_txt)}</p>"
    )
    out.append(_loc_html(block, lang))
    return out


# =============================================================================
# UNIFIED_PRINT_NUMEROLOGY_V1 — NUMEROLOGY UNIFIED PRINT RENDERER (4 SECTIONS)
# =============================================================================

def _get_numerology_mod():
    import sys as _sys
    for _k in ('Numerology', 'numerology_gui', 'numerology_print_mod'):
        if _sys.modules.get(_k) is not None:
            return _sys.modules[_k]
    try:
        import Numerology as _nm_direct
        return _nm_direct
    except Exception:
        pass
    return _load_sibling_module('Numerology.py', 'numerology_print_mod', existing_sys_key='numerology_gui')


def render_numerology_sections_html(chart: dict, options: dict, lang: str, add_heading_fn) -> list[str]:
    want_prof = bool(options.get('inc_num_profile', False))
    want_loshu = bool(options.get('inc_num_loshu', False))
    want_pyth = bool(options.get('inc_num_pythagorean', False))
    want_time = bool(options.get('inc_num_timing', False))
    if not (want_prof or want_loshu or want_pyth or want_time):
        return []

    out: list[str] = []
    n_mod = _get_numerology_mod()
    if n_mod is None or not hasattr(n_mod, 'compute_full_numerology_profile'):
        out.append("<p class='warning'>Numerology module (Numerology.py) is unavailable.</p>")
        return out

    meta = chart.get('meta')
    if meta is None:
        return []

    raw_name = str(options.get('client_name') or getattr(meta, 'name', 'Native') or 'Native').strip()
    call_name = raw_name.split()[0] if raw_name else 'Native'
    gender = str(options.get('bnn_gender') or getattr(meta, 'gender', 'Male') or 'Male')
    try:
        dob = datetime.date(int(meta.year), int(meta.month), int(meta.day))
    except Exception:
        dob = datetime.date(1990, 1, 1)

    f_str = str(options.get('num_forecast_date') or '').strip()
    try:
        t_date = datetime.datetime.strptime(f_str, '%Y-%m-%d').date() if f_str else datetime.date.today()
    except Exception:
        t_date = datetime.date.today()

    inc_dc = bool(options.get('num_inc_dc', True))
    inp = n_mod.NumerologyInput(
        full_name=raw_name, calling_name=call_name, birth_date=dob,
        gender=gender, target_date=t_date,
    )
    prof = n_mod.compute_full_numerology_profile(inp, include_dc_loshu=inc_dc, include_kua_loshu=False)
    PI = n_mod.PLANET_INFO
    dc = prof['dc_pair']
    cf = prof['chaldean_full']
    cc = prof['chaldean_calling']
    ls = prof['loshu']
    py = prof['pythagorean']
    tm = prof['timing']

    if want_prof:
        _h = add_heading_fn('Numerology 1 — Vedic (Driver / Conductor / Kua) & Chaldean Name Profile')
        if isinstance(_h, str) and _h:
            out.append(_h)
        block = (
            "<div class='basic-grid'>"
            f"<div class='basic-item'><strong>Driver / Mulank (Psychic):</strong> <strong>{prof['driver']}</strong> — {html.escape(PI[prof['driver']]['planet'])}</div>"
            f"<div class='basic-item'><strong>Conductor / Bhagyank (Destiny):</strong> <strong>{prof['conductor']}</strong> — {html.escape(PI[prof['conductor']]['planet'])}</div>"
            f"<div class='basic-item'><strong>Driver–Conductor Harmony:</strong> {html.escape(dc['harmony'])} ({dc['score']}/100)</div>"
            f"<div class='basic-item'><strong>Kua Number:</strong> <strong>{prof['kua']}</strong> ({html.escape(PI[prof['kua']]['direction'])})</div>"
            f"<div class='basic-item'><strong>Chaldean Calling Name ({html.escape(cc['name'])}):</strong> <strong>{cc['compound']} → {cc['root']}</strong> ({html.escape(cc['compound_title'])} · {html.escape(prof['harmony_calling']['status'])})</div>"
            f"<div class='basic-item'><strong>Chaldean Full Name ({html.escape(cf['name'])}):</strong> <strong>{cf['compound']} → {cf['root']}</strong> ({html.escape(cf['compound_title'])} · {html.escape(prof['harmony_full']['status'])})</div>"
            f"<div class='basic-item'><strong>Lucky Numbers:</strong> {', '.join(map(str, dc['lucky_numbers']))}</div>"
            f"<div class='basic-item'><strong>Caution / Avoid Numbers:</strong> {', '.join(map(str, dc['avoid_numbers'])) or 'None'}</div>"
            f"<div class='basic-item'><strong>Favorable Colors &amp; Day:</strong> {html.escape(PI[prof['driver']]['color'])} · {html.escape(PI[prof['driver']]['day'])}</div>"
            f"<div class='basic-item'><strong>Recommended Metal &amp; Gem:</strong> {html.escape(PI[prof['driver']]['metal'])} · {html.escape(PI[prof['driver']]['gem'])}</div>"
            "</div>"
            f"<p><strong>Driver–Conductor Synthesis:</strong> {html.escape(dc['summary'])}</p>"
            f"<p><strong>Calling Name Interpretation ({cc['compound']} — {html.escape(cc['compound_title'])}):</strong> {html.escape(cc['compound_desc'])}</p>"
            f"<p><strong>Vedic Remedy (Driver {prof['driver']}):</strong> {html.escape(PI[prof['driver']]['mantra'])} — {html.escape(PI[prof['driver']]['remedy'])}</p>"
        )
        out.append(_loc_html(block, lang))

    if want_loshu:
        _h = add_heading_fn('Numerology 2 — Lo Shu Grid (SVG), 8 Planes / Raj Yogas & Remedies')
        if isinstance(_h, str) and _h:
            out.append(_h)
        svg_ls = n_mod.render_loshu_svg(ls, size=240)
        plane_rows = ''.join(
            f"<tr class='{'strong' if pl['hit_count']==3 else ''}'>"
            f"<td class='left'><strong>{html.escape(pl['name'])}</strong></td>"
            f"<td>{'-'.join(map(str, pl['numbers']))}</td>"
            f"<td>{html.escape(pl['status'])}</td>"
            f"<td class='left'>{html.escape(pl['meaning'])}</td></tr>"
            for pl in ls['planes']
        )
        miss_rows = ''.join(
            f"<tr><td><strong>{d}</strong></td><td>{html.escape(PI[d]['planet'])}</td>"
            f"<td class='left'>{html.escape(PI[d]['keywords'])}</td>"
            f"<td class='left'>{html.escape(PI[d]['remedy'])}</td></tr>"
            for d in ls['missing']
        ) or "<tr><td colspan='4'>All 9 numbers (1–9) are present in the Lo Shu Grid.</td></tr>"
        rep_str = ', '.join(f'{d} (×{c})' for d, c in ls['repetitive']) or 'None'
        block = (
            f"<div class='chart-card' style='margin:6px auto 10px auto;'>{svg_ls}"
            f"<div class='chart-caption' style='margin-top:4px;font-weight:normal;'>Present: {', '.join(map(str, ls['present']))} | Missing: {', '.join(map(str, ls['missing'])) or 'None'} | Repetitive: {html.escape(rep_str)}</div></div>"
            "<table><thead><tr><th>Plane / Raj Yoga</th><th>Numbers</th><th>Status</th><th>Significance</th></tr></thead>"
            f"<tbody>{plane_rows}</tbody></table>"
            "<h3>Missing Numbers &amp; Practical Remedies</h3>"
            "<table><thead><tr><th>#</th><th>Planet</th><th>Energy Needed</th><th>Vedic / Lo Shu Remedy</th></tr></thead>"
            f"<tbody>{miss_rows}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    if want_pyth:
        _h = add_heading_fn('Numerology 3 — Pythagorean Profile, Master/Karmic Numbers & 4 Life Pinnacles')
        if isinstance(_h, str) and _h:
            out.append(_h)
        pin_rows = ''.join(
            f"<tr class='{'highlight' if (pn['start_age'] <= prof['age'] <= pn['end_age']) else ''}'>"
            f"<td class='left'><strong>{html.escape(pn['phase'])}</strong></td>"
            f"<td>{pn['start_age']}–{pn['end_age']}</td>"
            f"<td>{html.escape(pn['years'])}</td>"
            f"<td><strong>{pn['pinnacle']}</strong></td>"
            f"<td>{pn['challenge']}</td></tr>"
            for pn in prof['pinnacles']
        )
        kd_html = ''
        if prof['karmic_debts']:
            kd_li = ''.join(f"<li><strong>{html.escape(src_l)} ({num}):</strong> {html.escape(n_mod.KARMIC_DEBT_MEANINGS.get(num, ''))}</li>" for src_l, num in prof['karmic_debts'])
            kd_html = f"<h3>Karmic Debt Numbers</h3><ul style='margin:3px 0 8px 18px;'>{kd_li}</ul>"
        block = (
            "<div class='basic-grid'>"
            f"<div class='basic-item'><strong>Life Path (DOB):</strong> <strong>{prof['life_path']}</strong> ({' → '.join(map(str, prof['life_path_chain']))})</div>"
            f"<div class='basic-item'><strong>Expression (Destiny):</strong> <strong>{py['expression']}</strong> ({' → '.join(map(str, py['expression_chain']))})</div>"
            f"<div class='basic-item'><strong>Soul Urge (Vowels):</strong> <strong>{py['soul_urge']}</strong> ({' → '.join(map(str, py['soul_chain']))})</div>"
            f"<div class='basic-item'><strong>Personality (Consonants):</strong> <strong>{py['personality']}</strong> ({' → '.join(map(str, py['personality_chain']))})</div>"
            f"<div class='basic-item'><strong>Maturity / Balance:</strong> {prof['maturity']} / {py['balance']}</div>"
            f"<div class='basic-item'><strong>Karmic Lessons (Missing in Name):</strong> {', '.join(map(str, py['karmic_lessons'])) or 'None'}</div>"
            "</div>"
            + kd_html +
            "<h3>4 Life Pinnacles &amp; 4 Challenges</h3>"
            "<table><thead><tr><th>Life Phase</th><th>Age Span</th><th>Calendar Years</th><th>Pinnacle</th><th>Challenge</th></tr></thead>"
            f"<tbody>{pin_rows}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    if want_time:
        _h = add_heading_fn(f"Numerology 4 — Personal Timing, 9-Year Epicycle & 12-Month Forecast ({t_date.strftime('%d-%b-%Y')})")
        if isinstance(_h, str) and _h:
            out.append(_h)
        yr_rows = ''.join(
            f"<tr class='{'highlight' if y['is_current'] else ''}'>"
            f"<td><strong>{y['year']}</strong></td><td><strong>{y['number']}</strong></td>"
            f"<td>{html.escape(y['planet'])}</td>"
            f"<td class='left'><strong>{html.escape(y['theme'])}</strong> — {html.escape(y['advice'])}</td></tr>"
            for y in tm['nine_year_cycle']
        )
        mo_rows = ''.join(
            f"<tr class='{'strong' if m['month_num'] == t_date.month else ''}'>"
            f"<td class='left'><strong>{html.escape(m['month_name'])}</strong></td><td><strong>{m['number']}</strong></td>"
            f"<td>{html.escape(m['planet'])}</td>"
            f"<td class='left'><strong>{html.escape(m['theme'])}</strong> — {html.escape(m['advice'])}</td></tr>"
            for m in tm['months']
        )
        block = (
            f"<p><strong>Forecast Date ({t_date.strftime('%d-%b-%Y')}):</strong> Universal Year <strong>{tm['universal_year']}</strong> &nbsp;|&nbsp; "
            f"Personal Year <strong>{tm['personal_year']}</strong> ({html.escape(tm['personal_year_theme'])}) &nbsp;|&nbsp; "
            f"Personal Month <strong>{tm['personal_month']}</strong> &nbsp;|&nbsp; Personal Day <strong>{tm['personal_day']}</strong></p>"
            "<h3>9-Year Personal Epicycle</h3>"
            "<table><thead><tr><th>Year</th><th>PY #</th><th>Planet</th><th>Annual Theme &amp; Guidance</th></tr></thead>"
            f"<tbody>{yr_rows}</tbody></table>"
            f"<h3>12-Month Forecast ({t_date.year})</h3>"
            "<table><thead><tr><th>Month</th><th>PM #</th><th>Planet</th><th>Monthly Focus</th></tr></thead>"
            f"<tbody>{mo_rows}</tbody></table>"
        )
        out.append(_loc_html(block, lang))

    return out

def render_all_unified_sections_html(chart: dict, options: dict, lang: str, style: str, add_heading_fn) -> list[str]:
    out: list[str] = []
    runners = (
        ("Vedic Dosha & Remedies", lambda: render_vedic_dosha_remedies_html(chart, options, lang, add_heading_fn)),
        ("Bhava Chalit", lambda: render_bhava_chalit_section_html(chart, options, lang, style, add_heading_fn)),
        ("Sudarshana Chakra", lambda: render_sudarshana_chakra_section_html(chart, options, lang, add_heading_fn)),
        ("5-Level Vimshottari Dasha", lambda: render_dasha_5level_section_html(chart, options, lang, add_heading_fn)),
        ("30° Running Chart", lambda: render_uniform_30_running_html(chart, options, lang, style, add_heading_fn)),
        ("Tajaka Neelakanthi", lambda: render_tajaka_analysis_html(chart, options, lang, style, add_heading_fn)),
        ("Ashtakavarga Interpretation", lambda: render_ashtakavarga_interp_html(chart, options, lang, add_heading_fn)),
        ("Research Yogas", lambda: render_research_yogas_section_html(chart, options, lang, add_heading_fn)),
        ("KP Extra Reports", lambda: render_kp_extra_strong_sections_html(chart, options, lang, add_heading_fn)),
        ("BNN Reports", lambda: render_bnn_sections_html(chart, options, lang, style, add_heading_fn)),
        ("Western Reports", lambda: render_western_sections_html(chart, options, lang, add_heading_fn)),
        ("Numerology Reports", lambda: render_numerology_sections_html(chart, options, lang, add_heading_fn)),
        ("Panchang & Muhurta", lambda: __import__("panchang_print").render_unified_panchang_sections_html(chart, options, lang, add_heading_fn)),
    )
    for label, fn in runners:
        try:
            res = fn()
            if res:
                out.extend(res)
        except Exception as exc:
            import traceback as _tb
            print(f"[print_unified_systems] {label} error: {exc}\n{_tb.format_exc()}")
            out.append(f"<p class='warning'>{html.escape(label)} print error: {html.escape(str(exc))}</p>")
    return out

