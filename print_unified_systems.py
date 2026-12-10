#!/usr/bin/env python3
"""
port_v12_dosha_formatter.py
Ports the clean `DOSHA_CLEAN_FORMAT_V2` block from KP-PDF - V12 into the
headless V14 `print_unified_systems.py` in Antharyaami-Cloud-Upload without
adding any `tkinter` imports.
"""
from pathlib import Path
import re
import shutil
import datetime

v12_path = Path(r"D:\Ganesh Software Solutions\AstroApp\KP-PDF - V12\print_unified_systems.py")
v14_path = Path(r"D:\Ganesh Software Solutions\AstroApp\Antharyaami-Cloud-Upload\print_unified_systems.py")

v12_src = v12_path.read_text(encoding="utf-8")
v14_src = v14_path.read_text(encoding="utf-8")

# Extract `_clean_inline_dict_text` through `render_vedic_dosha_remedies_html` from V12
m_v12 = re.search(
    r"(def _clean_inline_dict_text\(.*?)(?=\ndef render_bhava_chalit_section_html\()",
    v12_src,
    flags=re.DOTALL,
)
if not m_v12:
    raise RuntimeError("Could not extract DOSHA_CLEAN_FORMAT_V2 block from V12 file.")
v12_dosha_block = m_v12.group(1).strip() + "\n\n"

# Replace `render_vedic_dosha_remedies_html` (and any earlier patch helpers) in V14
m_v14 = re.search(
    r"(?:# SURGICAL_DOSHA_REMEDY_DICT_FIX_V1.*?|def _pus_format_dosha_remedy_text.*?|def render_vedic_dosha_remedies_html\()(.*?)(?=\ndef render_bhava_chalit_section_html\()",
    v14_src,
    flags=re.DOTALL,
)
if not m_v14:
    raise RuntimeError("Could not locate target Dosha block in V14 file.")

patched_v14 = v14_src[:m_v14.start()] + v12_dosha_block + v14_src[m_v14.end():]

# Verify zero top-level tkinter imports and valid syntax
if re.search(r"^\s*(?:import|from)\s+tkinter\b", patched_v14, flags=re.MULTILINE):
    raise RuntimeError("Aborted: top-level tkinter import detected.")
compile(patched_v14, str(v14_path), "exec")

bak = v14_path.with_name(f"{v14_path.name}.{datetime.datetime.now():%Y%m%d_%H%M%S}.bak")
shutil.copy2(v14_path, bak)
v14_path.write_text(patched_v14, encoding="utf-8")
print(f"[OK] Ported V12 DOSHA_CLEAN_FORMAT_V2 into {v14_path}")
print(f"[OK] Backup saved: {bak}")