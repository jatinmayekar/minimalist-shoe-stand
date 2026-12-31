<div align="center">

# Minimalist Shoe Stand

Zero-screw, zero-support 2-tier shoe stand for Bambu Lab A1 and 3/4" steel EMT conduit.

[Visual Gallery](#visual-gallery) · [Print Plates](#print-plates) · [Fit-Test First](#fit-test-first) · [Verification](#verification) · [Repository Layout](#repository-layout)

<br />

![Rev F Assembled 16-Piece Shoe Stand](docs/images/00_assembled_stand.png)

<sub>Rev F Corner Knee-Truss T2 — 28.00 × 9.80 × 14.00 in, 717 g PLA, 13.2 hrs across 4 plates, $29.10 total build cost.</sub>

</div>

---

## Overview

This repository contains the parametric CAD generator, watertight print plates, finite element studies, and Lean 4 formal proofs for a minimalist 2-tier shoe rack engineered for the Bambu Lab A1 (256 × 256 × 256 mm build plate) in standard PLA. Four 27.40 in lengths cut from a single 10 ft stick of 3/4" steel EMT conduit lock directly into integral 4-slot twist-lock collets—eliminating screws, metal dowel pins, glue, and middle supports.

- **Envelope & Capacity:** 28.00 in L × 9.80 in D × 14.00 in H (711.2 × 248.9 × 355.6 mm), holds 4–8 pairs of shoes.
- **Structural Frame (Rev F):** Open Corner Knee-Truss T2 geometry with 2-stage Minkowski rolling-ball fillets (R 14.0 mm main frame, R 5.5 mm truss nodes), cutting FEA compliance by 65.5% and raising local notch safety factor to 10.2×.
- **Vertical Split Joint:** 6-DOF blind stopped dovetail at Z = 180 mm with a 41° vaulted gable roof, 2.43 mm solid inner stop wall, and +0.70 mm vertical roof droop relief so unsupported draft layers never bind full seating.
- **Included CAD Formats:** Watertight binary STLs, packed Bambu Studio 3MF plates, analytical STEP AP214, 2D DXF, SolidWorks equations, Onshape variables, and a self-contained offline Three.js 3D CAD inspector.

---

## Visual Gallery

<table>
  <tr>
    <td width="50%" align="center">
      <img src="docs/images/01_exploded_assembly.png" alt="Exploded 16-Piece Assembly" />
      <br />
      <b>Exploded 16-Piece Assembly</b><br />
      <sub>Shows 6-DOF blind dovetail splits, integral 4-slot collets, 8 twist-lock nuts, and 4 steel EMT rails.</sub>
    </td>
    <td width="50%" align="center">
      <img src="docs/images/02_plate1_packed.png" alt="Packed Bambu Lab A1 Plate 1" />
      <br />
      <b>Packed Bambu Lab A1 Plate 1</b><br />
      <sub>4 twist-lock nuts nest inside the lower window with 7.28 mm min strut clearance and 0.00 mm² overhangs.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="docs/images/05_plate2_upper.png" alt="Bambu Lab A1 Plate 2 Upper Frame" />
      <br />
      <b>Bambu Lab A1 Plate 2 (Upper Frame)</b><br />
      <sub>Upper Corner Knee-Truss T2 frame with 6-DOF blind stopped dovetail mortises and +0.70 mm roof relief.</sub>
    </td>
    <td width="50%" align="center">
      <img src="docs/images/shoe_stand_simp_topo_fea.png" alt="2D SIMP Topology Optimization and Von Mises FEA" />
      <br />
      <b>SIMP Topology &amp; Von Mises FEA</b><br />
      <sub>2D Q4 plane-stress optimization eliminating sharp-corner stress spikes (38.6 MPa down to 4.4 MPa).</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="docs/images/04_collet_fit_test.png" alt="Test 1 EMT Collet and Twist-Lock Nut Fit-Test" />
      <br />
      <b>Test 1 — EMT Collet &amp; Nut Fit-Test</b><br />
      <sub>49-minute coupon verifying smooth M34×3.0 thread spin and 360° grip on 3/4" steel EMT conduit.</sub>
    </td>
    <td width="50%" align="center">
      <img src="docs/images/03_dovetail_fit_test.png" alt="Test 2 6-DOF Dovetail Overhang Fit-Test Pair" />
      <br />
      <b>Test 2 — 6-DOF Dovetail Fit-Test</b><br />
      <sub>22-minute test pair matching the exact 41° vaulted gable roof and +0.70 mm overhang droop relief.</sub>
    </td>
  </tr>
</table>

---

## Fit-Test First

Print both compact calibration plates on your Bambu Lab A1 before starting the 4 full frame plates:

| Calibration Plate | 3MF File | Mass | Time | What It Verifies |
|---|---|---:|---:|---|
| **Test 1 — EMT Collet &amp; Nut** | [`fit_test_plate.3mf`](current/3mf/fit_test_plate.3mf) | 29.7 g | ~49 min | Smooth M34×3.0 thread spin and 360° grip on your 3/4" steel EMT stick |
| **Test 2 — 6-DOF Dovetail Pair** | [`dovetail_fit_test_plate.3mf`](current/3mf/dovetail_fit_test_plate.3mf) | 15.3 g | ~22 min | Clean 41° gable roof overhang, +0.22 mm/side slip feel, and full seating |

---

## Print Plates

All 12 printed stand components pack onto 4 plates with zero supports (0.00 mm² steep overhang across every STL):

| Plate | 3MF File | Qty | Layer | Mass | Time |
|---|---|---:|---:|---:|---:|
| **Plate 1** — Lower + 4 Nuts | [`plate1_lower_plus_4nuts_print2x.3mf`](current/3mf/plate1_lower_plus_4nuts_print2x.3mf) | 2× | 0.28 mm | 187.2 g | ~3.58 hrs |
| **Plate 2** — Upper Frame | [`plate2_upper_frame_print2x.3mf`](current/3mf/plate2_upper_frame_print2x.3mf) | 2× | 0.28 mm | 171.4 g | ~3.02 hrs |
| **Total Stand** | 4 plates on Bambu Lab A1 | 12 pcs | 0.28 mm | **717.4 g** | **~13.2 hrs** |

**Recommended Slicer Settings (0.4 mm nozzle, Textured PEI, PLA/PLA+):** 4 wall loops (1.68 mm), 15% Gyroid infill, supports off, 65 °C bed, 220 °C nozzle.

**Bill of Materials ($29.10 total):** 717 g PLA ($14.34 at $19.99/kg) + 1× 10 ft stick of 3/4" steel EMT conduit cut into four 27.40 in lengths ($14.50) + electricity ($0.26) + zero screws or glue.

---

## Verification

Every release is checked by both an automated CAD geometry gate and machine-checked Lean 4.37.1 proofs:

- **Watertight &amp; DfAM Gate (`verify_eco_collet_cad.py`):** 0 open or non-manifold edges across all 5 printed STLs, 0.00 mm² steep overhang (> 48°), valid analytical STEP AP214 B-Rep (0 dangling references), and 7.28 mm minimum Plate 1 nut clearance.
- **Formal Proofs (`proofs/revF_truss_proofs.lean`):** 12/12 theorems proved with 0 axioms and 0 `sorry`—covering EMT beam sag (< L/1800), collet racking safety factor (≥ 80×), blind dovetail shear &amp; stop-wall bearing (≥ 110×), T2 compliance drop (> 45%), Von Mises drop (> 50%), and local notch safety factor (≥ 10×).

```bash
# Regenerate all STLs, 3MFs, STEP, DXF, and parametric tables
python3 build_shoe_stand_cad.py

# Run watertight, overhang, STEP topology, clearance, and cost audit
python3 verify_eco_collet_cad.py

# Re-check all 12 formal structural theorems in Lean 4
lean proofs/revF_truss_proofs.lean
```

---

## Repository Layout

```text
minimalist-shoe-stand/
├── current/
│   ├── 3mf/                             # Packed A1 + 2 fit-test plates
│   ├── stl/                             # Watertight binary STLs (0 ovh)
│   ├── step/                            # Analytical STEP AP214 profile
│   └── dxf/                             # 2D master sketch (SW/Onshape)
├── cad_params/                          # SolidWorks eqs & Onshape CSV
├── docs/images/                         # 3D renders & SIMP FEA plots
├── proofs/revF_truss_proofs.lean        # Lean 4.37.1 proofs (12/12)
├── build_shoe_stand_cad.py              # Parametric manifold3d builder
├── verify_eco_collet_cad.py             # Mesh, overhang & cost gate
├── run_simp_topo_opt.py                 # 2D Q4 SIMP FEA solver
├── verify_truss_and_tension.py          # Corner truss & collet FEA
└── shoe_stand_eco_collet_inspector.html # Offline Three.js 3D viewer
```
