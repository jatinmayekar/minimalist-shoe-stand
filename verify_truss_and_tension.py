#!/usr/bin/env python3
"""
Exact Mechanics & 2D Q4 FEA Evaluation:
  1. Collet Nut Tightening Axial Pull-In Force (Shigley Eq. 8-1 Power Screw) & Cap Punching/Bending Check
  2. Hollow-EMT Internal Tie-Rod Tension Option (true end-plate clamping compression)
  3. 2D Plane-Stress Q4 FEA Comparison:
       - Rev E (Open Organic Frame, R=18 mm fillets)
       - Candidate T2 (Corner Knee-Truss Portal — keeps open window & 2-post split!)
       - Candidate T1 (Full SIMP X-Truss — diagonals connecting all 4 sockets!)
"""

import math
import numpy as np
from run_simp_topo_opt import (
    W_MM, H_MM, T_MM, SOCKETS, element_centers_mm, eval_fea_design,
    build_revE_organic_sdf, smooth_min_smin, sd_segment, sd_box
)

print("=" * 94)
print("1. COLLET TIGHTENING AXIAL TENSION / PULL-IN FORCE (Shigley Eq. 8-1 & Roark Table 11.2)")
print("=" * 94)
# Hand torque on Ø41 mm 12-flute twist nut: T_hand = 2.5 to 3.5 N·m (use 3.0 N·m nominal)
T_hand = 3000.0   # N·mm
r_m = 16.4        # mm mean pitch radius of M34x3.0 thread
pitch = 3.0       # mm
mu_pla = 0.25     # PLA-on-PLA thread friction
lam = math.atan(pitch / (2.0 * math.pi * r_m))  # lead angle = 1.67 deg
# Shigley Eq. 8-1 (raising load / tightening nut):
F_axial_nut = T_hand / (r_m * math.tan(lam + math.atan(mu_pla)))
# Cone radial normal force (10.08 deg half-angle):
alpha_c = math.radians(10.08)
F_radial_clamp = F_axial_nut / (math.tan(alpha_c) + mu_pla)
F_rod_grip = 0.22 * F_radial_clamp  # steel-on-PLA friction mu=0.22 -> axial pull-out grip!
# Outer closed cap (t = 3.60 mm, bore D = 23.80 mm) punching shear under full axial seat load:
A_punch = math.pi * 23.80 * 3.60
tau_cap = F_axial_nut / A_punch
# Roark Table 11.2 fixed circular plate (r=11.9 mm, t=3.60 mm) under uniform edge/annular load:
# Conservative center-point worst case: sigma_cap ~ 0.75 * F_axial / t^2 (for annular contact at r=11.7 mm -> lever arm ~0.5 mm -> much lower!)
# True annular bending moment M_r ~ (F_axial / (2*pi*11.9)) * 0.5 mm -> sigma = 6*M_r / t^2
M_r_ann = (F_axial_nut / (2.0 * math.pi * 11.9)) * 1.2  # 1.2 mm effective eccentric lip
sig_cap_bend = 6.0 * M_r_ann / (3.60**2)
print(f"  Hand torque T = 3.0 N·m on M34×3.0 nut -> Axial nut force F_a = {F_axial_nut:.0f} N ({F_axial_nut*0.2248:.0f} lbf)")
print(f"  10.1° cone radial clamp force F_r = {F_radial_clamp:.0f} N -> Axial steel-rod grip = {F_rod_grip:.0f} N ({F_rod_grip*0.2248:.0f} lbf/rod!)")
print(f"  3.6 mm outer cap check under {F_axial_nut:.0f} N seating push: shear = {tau_cap:.2f} MPa (SF={15/tau_cap:.1f}x) | bend = {sig_cap_bend:.2f} MPa (SF={45/sig_cap_bend:.1f}x)")
print(f"  CRITICAL STATICS FACT: Collet draw pulls rod OUTWARD into blind socket (puts rod in COMPRESSION against cap,")
print(f"  seating frames flush to 0.0 mm slack). True AXIAL TENSION pulling end plates inward requires an internal")
print(f"  M6 / 1/4\"-20 tie-rod running through the hollow EMT tube (EMT = spacer, tie-rod = tension!).")

print("\n" + "=" * 94)
print("2. 2D Q4 PLANE-STRESS FEA: REV E (OPEN) vs. KNEE-TRUSS vs. FULL X-TRUSS")
print("=" * 94)
YY, ZZ = element_centers_mm()
sdf_e = build_revE_organic_sdf(YY, ZZ)
mask_e = sdf_e <= 0.0

# Candidate T2: Corner Knee-Truss Portal (4 diagonal corner gusset struts near hubs, keeps center window open!)
sdf_t2 = sdf_e.copy()
knee_struts = [
    ((38.0, 54.0), (88.0, 54.0), 7.0),     # already tie
    ((22.0, 118.0), (76.0, 62.0), 6.0),    # lower-left knee brace
    ((226.9, 118.0), (172.9, 62.0), 6.0),  # lower-right knee brace
    ((22.0, 214.0), (76.0, 270.0), 6.0),   # upper-left knee brace
    ((226.9, 214.0), (172.9, 270.0), 6.0), # upper-right knee brace
]
for (a, b, r) in knee_struts[1:]:
    ds = sd_segment(YY, ZZ, a[0], a[1], b[0], b[1], r)
    sdf_t2 = smooth_min_smin(sdf_t2, ds, 10.0)
for (sy, sz) in SOCKETS:
    sdf_t2 = np.maximum(sdf_t2, 11.9 - np.hypot(YY - sy, ZZ - sz))
mask_t2 = sdf_t2 <= 0.0

# Candidate T1: Full SIMP X-Truss (two 12 mm thick diagonal trusses connecting all 4 sockets across center!)
sdf_t1 = sdf_e.copy()
d_diag1 = sd_segment(YY, ZZ, 38.0, 54.0, 210.9, 278.0, 6.5)
d_diag2 = sd_segment(YY, ZZ, 210.9, 54.0, 38.0, 278.0, 6.5)
sdf_t1 = smooth_min_smin(sdf_t1, d_diag1, 14.0)
sdf_t1 = smooth_min_smin(sdf_t1, d_diag2, 14.0)
for (sy, sz) in SOCKETS:
    sdf_t1 = np.maximum(sdf_t1, 11.9 - np.hypot(YY - sy, ZZ - sz))
mask_t1 = sdf_t1 <= 0.0

_, c_e, vm_e, p99_e, a_e = eval_fea_design(mask_e,  "Rev E  (Open Organic, 4 plates)")
_, c_t2, vm_t2, p99_t2, a_t2 = eval_fea_design(mask_t2, "Opt T2 (Corner Knee-Truss, 4 pl)")
_, c_t1, vm_t1, p99_t1, a_t1 = eval_fea_design(mask_t1, "Opt T1 (Full X-Truss, 5 plates!)")

print(f"\n  COMPARISON vs. Rev E:")
print(f"    • Corner Knee-Truss (T2): Compliance {100*(c_t2-c_e)/c_e:+5.1f}% | Peak σ_vM {100*(vm_t2-vm_e)/vm_e:+5.1f}% | Mass {100*(a_t2-a_e)/a_e:+4.1f}% | Keeps 4 plates & 2-post split!")
print(f"    • Full X-Truss      (T1): Compliance {100*(c_t1-c_e)/c_e:+5.1f}% | Peak σ_vM {100*(vm_t1-vm_e)/vm_e:+5.1f}% | Mass {100*(a_t1-a_e)/a_e:+4.1f}% | Cuts Z=180 split + blocks nested nuts (+1 plate!)")
