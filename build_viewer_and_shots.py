#!/usr/bin/env python3
"""
Build the Offline CSP-Safe Interactive Three.js 3D CAD Inspector for Rev D2 Eco-Collet Shoe Stand
and capture headless Playwright verification screenshots (Assembled, Exploded, Packed Plate 1, Fit-Test).
"""

import json
import math
import os
import subprocess
from playwright.sync_api import sync_playwright

OUT_ROOT = "/home/antigravity/shoe-stand-eco-collet"
ART_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/11dfefe9-9331-4108-ad80-25d5b16f4f5f"
BUNDLER = "/home/antigravity/cad-engineering-skill/scripts/bundle_threejs_viewer.py"
TEMPLATE = "/home/antigravity/cad-engineering-skill/assets/threejs_cad_viewer_template.html"
VENDOR_DIR = "/home/antigravity/modular-pegboard/vendor/three"
STL_DIR = os.path.join(OUT_ROOT, "current", "stl")
CFG_PATH = os.path.join(OUT_ROOT, "viewer_config.json")
HTML_ART = os.path.join(ART_DIR, "shoe_stand_eco_collet_inspector.html")
HTML_LOCAL = os.path.join(OUT_ROOT, "shoe_stand_eco_collet_inspector.html")

PI2 = math.pi / 2.0
L, D = 711.2, 248.9
RODS = [(38.0, 54.0), (210.9, 54.0), (38.0, 278.0), (210.9, 278.0)]

# Full 16-body Assembled Minimalist Shoe Stand (2x Lower + 2x Upper + 8x Twist-Lock Nuts + 4x 3/4" Steel EMT Rods)
asm_items = [
    {"stl": "end_frame_lower", "color": "steelBlue", "pos": [0.0, 0.0, 0.0],     "rot": [PI2, PI2, 0.0],  "explode": [-90.0, 0.0, -35.0]},
    {"stl": "end_frame_upper", "color": "steelBlue", "pos": [0.0, 0.0, 180.0],   "rot": [PI2, PI2, 0.0],  "explode": [-90.0, 0.0, 55.0]},
    {"stl": "end_frame_lower", "color": "steelBlue", "pos": [L, D, 0.0],         "rot": [PI2, -PI2, 0.0], "explode": [90.0, 0.0, -35.0]},
    {"stl": "end_frame_upper", "color": "steelBlue", "pos": [L, D, 180.0],       "rot": [PI2, -PI2, 0.0], "explode": [90.0, 0.0, 55.0]},
]
for yr, zr in RODS:
    # Left twist-lock nut
    asm_items.append({"stl": "twist_lock_nut", "color": "sageTeal", "pos": [17.5, yr, zr], "rot": [PI2, PI2, 0.0], "explode": [-32.0, 0.0, 0.0]})
    # Right twist-lock nut
    asm_items.append({"stl": "twist_lock_nut", "color": "sageTeal", "pos": [L - 17.5, yr, zr], "rot": [PI2, -PI2, 0.0], "explode": [32.0, 0.0, 0.0]})
    # Reference 3/4" Steel EMT Conduit rod (696 mm cut length)
    asm_items.append({"stl": "steel_emt_rod_ref", "color": "#94a3b8", "pos": [7.6, yr, zr], "rot": [0.0, 0.0, 0.0], "explode": [0.0, 0.0, 0.0]})

# Packed Bambu Lab A1 Plate 1 (Lower End Frame + 4 Nested Twist-Lock Nuts inside window above T2 knee struts!)
plate1_items = [{"stl": "end_frame_lower", "color": "steelBlue", "pos": [0.0, 0.0, 0.0], "rot": [0.0, 0.0, 0.0]}]
for nx in (55.0, 101.0, 147.0, 193.0):
    plate1_items.append({"stl": "twist_lock_nut", "color": "sageTeal", "pos": [nx, 142.0, 0.0], "rot": [0.0, 0.0, 0.0]})

viewer_cfg = {
    "title": "Minimalist Shoe Stand · Rev F (Corner Knee-Truss T2)",
    "footer": "Bambu Lab A1 · Open T2 Corner Knee-Truss (-47.5% compliance, -52.1% stress) · 6-DOF Dovetail · 717 g PLA · 13.2 hrs · $29.10",
    "catalog": [
        {
            "id": "assembled_stand",
            "label": "Full Stand Assembly (16 pcs)",
            "tag": "ASM",
            "explodable": True,
            "defaultIso": [0.95, -1.35, 0.72],
            "summary": '28.00" × 9.80" × 14.00" · Open Corner Knee-Truss T2 (SF > 10×) + 6-DOF Blind Dovetail',
            "note": "4 diagonal Corner Knee-Truss T2 struts with 2-stage Minkowski fillets (R=14 mm base / R=5.5 mm truss nodes), 6-DOF blind stopped dovetail, 0 screws, 0 supports.",
            "items": asm_items,
        },
        {
            "id": "plate1_packed",
            "label": "A1 Plate 1: Lower + 4 Nuts (×2)",
            "tag": "3MF",
            "explodable": False,
            "defaultIso": [0.65, -1.15, 1.05],
            "summary": "248.9 × 194.0 × 37.8 mm · 187.2 g PLA · ~3.58 hrs/plate · 0.00 mm² overhang",
            "note": "Open lower Corner Knee-Truss T2 triangles + 4 nested twist-lock nuts at Y=142 mm (7.28 mm exact min gap to struts/fillets, 5.10 mm nut-to-nut).",
            "items": plate1_items,
        },
        {
            "id": "end_frame_upper",
            "label": "A1 Plate 2: Upper Frame (×2)",
            "tag": "STL",
            "explodable": False,
            "defaultIso": [0.65, -1.15, 1.05],
            "summary": "248.9 × 175.6 × 37.8 mm · 171.4 g PLA · ~3.02 hrs/plate · 0.00 mm² overhang",
            "note": "Includes open upper Corner Knee-Truss T2 triangles + 6-DOF blind stopped dovetail mortises (2.88 mm solid inner stop wall + 41-deg vaulted roof).",
            "items": [{"stl": "end_frame_upper", "color": "steelBlue"}],
        },
        {
            "id": "twist_lock_nut",
            "label": "Twist-Lock Collet Nut (×8)",
            "tag": "STL",
            "explodable": False,
            "defaultIso": [1.0, -1.0, 0.9],
            "summary": "Ø40.9 × 20.0 mm · 9.9 g PLA each · M34×3.0 41.7° thread + 10.1° squeeze cone",
            "note": "Ergonomic 12-flute grip ring. Hand-twist 1/2 turn to compress all 4 collet fingers uniformly (360°) onto 3/4\" steel EMT (335 N / 75 lbf grip/rod).",
            "items": [{"stl": "twist_lock_nut", "color": "sageTeal"}],
        },
        {
            "id": "emt_collet_fit_test",
            "label": "Test 1: EMT Collet + Nut",
            "tag": "TEST",
            "explodable": False,
            "defaultIso": [0.8, -1.15, 0.95],
            "summary": "89.0 × 41.0 × 31.0 mm · 29.7 g PLA · ~49 min · Verify EMT fit & thread spin",
            "note": "Print this compact test coupon first to verify smooth hand-spin on the M34×3.0 thread and rock-solid clamping on your exact 3/4\" steel EMT stick.",
            "items": [{"stl": "emt_collet_fit_test", "color": "warmOchre"}],
        },
        {
            "id": "dovetail_fit_test",
            "label": "Test 2: 6-DOF Dovetail Pair",
            "tag": "TEST",
            "explodable": False,
            "defaultIso": [0.85, -1.25, 0.75],
            "summary": "54.0 × 42.0 × 16.8 mm · 15.3 g PLA · ~22 min · Verify 41° gable roof & +0.70 mm droop relief",
            "note": "Exact 22 × 16.8 mm post stub pair with +0.22 mm/side slip clearance and +0.70 mm vertical gable-roof headroom so 0.28 mm draft overhang droop never binds full seating.",
            "items": [{"stl": "dovetail_fit_test", "color": "warmOchre"}],
        },
    ],
}

with open(CFG_PATH, "w", encoding="utf-8") as f:
    json.dump(viewer_cfg, f, indent=2)

# Bundle offline CSP-safe Three.js viewer HTML (0 external CDN calls!)
for out_html in (HTML_ART, HTML_LOCAL):
    subprocess.run([
        "python3", BUNDLER,
        "--vendor-dir", VENDOR_DIR,
        "--stl-dir", STL_DIR,
        "--template", TEMPLATE,
        "--config", CFG_PATH,
        "--out", out_html,
    ], check=True)

# Capture Playwright verification screenshots (Assembled + Exploded + Plate 1 + Plate 2 + Test 1 Collet + Test 2 Dovetail)
shots = [
    ("shoe_stand_3d_assembled.png", None, 0, False),
    ("shoe_stand_3d_exploded.png", None, 85, False),
    ("shoe_stand_3d_plate1.png", "A1 Plate 1", 0, True),
    ("shoe_stand_3d_plate2.png", "A1 Plate 2", 0, True),
    ("shoe_stand_3d_fittest.png", "Test 1: EMT Collet", 0, False),
    ("shoe_stand_3d_dovetail_test.png", "Test 2: 6-DOF Dovetail", 0, False),
]
with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    page = b.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
    page.goto(f"file://{HTML_ART}", wait_until="load")
    page.wait_for_timeout(1200)

    bed_on = False
    for fname, item_txt, exp_val, show_bed in shots:
        if item_txt:
            page.locator(".part-item", has_text=item_txt).click()
            page.wait_for_timeout(700)
        if show_bed != bed_on:
            page.locator("#btnBed").click()
            bed_on = show_bed
            page.wait_for_timeout(300)
        if exp_val > 0:
            page.locator("#explodeSlider").evaluate(f"el => {{ el.value = {exp_val}; el.dispatchEvent(new Event('input')); }}")
            page.wait_for_timeout(400)
        out_png = os.path.join(ART_DIR, fname)
        page.screenshot(path=out_png)
        print(f"Captured {out_png} ({os.path.getsize(out_png)/1024:.1f} KB)")
    b.close()
