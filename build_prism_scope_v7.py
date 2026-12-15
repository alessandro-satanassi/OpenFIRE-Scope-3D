# -*- coding: utf-8 -*-
r"""
OpenFIRE Prism Scope v7 (Final LPVO Sleek Tactical Edition) — FreeCAD 26.3
==========================================================================
Evolution from v6 (keeping v6 untouched, exact same 163.5 mm length & internal electronics):
1. Front Objective Bell (`02_Scope_Front_Bell` — Proposta B "LPVO Sleek 28"):
   - Slender Ø30.0 mm front tube -> 4-scallop sleek taper -> 18-flute AO ring Ø38.0 mm
     -> hooded front rim Ø36.0 mm (replaces v6's Ø45.2 / Ø42.4 mm bell for a much sleeker,
     faster LPVO tactical silhouette!).
   - 100% HOLLOW unobstructed Ø24.8 mm through-bore (no closed internal cone!): improves
     ESP32-C5 heat dissipation, removes plastic right in front of the 5 GHz Wi-Fi 6 antenna,
     eliminates internal print overhangs, and keeps clean stepped inner optical rings
     (Ø31.3 mm front lip) ready for any future snap-in cap, tinted lens, or killflash.
2. Rear Ocular (`01_Scope_Main_Body` — Proposta 2 "Sniper Slanciato"):
   - Zoom ring + knurled Nightforce-PTL 45° throw lever shifted +3.0 mm toward the eye
     (X = 38.0..47.0 mm) for cleaner visual breathing room around the central billet.
   - Drops cleanly after the zoom ring to a slender Ø34.8 mm waist (R = 17.4 mm) -> sculpted
     conical sniper flare (Ø34.8 -> Ø40.6 mm over 16.0 mm) ending at X = 66.0 mm!
   - Rear accent ring groove shifted toward the eye (X = 67.2 mm) in crisp symmetry with the
     front rim, preserving >= 2.0 mm solid wall everywhere & zero vignetting on GC9A01.
   - Optional standard Ø34.0 mm rear glass lens seat & `04_Scope_Rear_Diopter_Ring` unchanged.
3. Elastic Spring-Fit Snap-In Accent Rings (`10_Accent_Ring_Front`, `11_Accent_Ring_Rear`):
   - Undersized by -0.60 mm on inner diameter (-0.30 mm radial elastic preload) with 1.05–1.10 mm
     radial thickness and 1.2 mm unloaded split gap -> snaps smoothly over the rim (0.36% strain,
     safe in PLA/PETG), grips the groove tightly without slipping off, and expands flush on mount!
4. Full v6 real-hardware internals preserved:
   - Ultra-short 39.0 mm Picatinny base (30.0 mm 3-slot M4 pitch + 4-pin magnetic pogo bay).
   - 6-axis glue-free mechanical lock bay for SS12D00G3/G4 micro slide power switch.
   - Full Ø38.6 mm slide-in chamber + 23.8 mm header bay for real GC9A01 with factory-soldered
     straight 7-pin male header + DuPont prototyping clearance + ESP32-C5-Zero spacer (`09`).

Run with FreeCAD 26.3:
  "C:\Program Files\FreeCAD 26.3\bin\FreeCADCmd.exe" build_prism_scope_v7.py
"""

import math
import os
import FreeCAD as App
import Part
import MeshPart

V = App.Vector

# ===========================================================================
# PARAMETRIC DIMENSIONS (mm) — Centered on X = 0.0 mm (Turret Axis)
# ===========================================================================
TOL            = 0.25   # FDM fit clearance for Anycubic Kobra S1 (0.4 mm nozzle)
M3_INSERT_DIA  = 4.10   # Pilot hole for M3x4 / M3x5 brass heat-set inserts (OD 4.5-5.0 mm) in 02_Scope_Front_Bell
M3_CLEAR_DIA   = 3.40   # M3 clearance through-hole in 01_Scope_Main_Body
M3_SCREW_X     = -13.30 # Centered inside the 6.5 mm spigot (-16.5..-10.0) for thick walls around hot inserts
M3_SCREW_Z     = -12.60 # Clean wall margin below Ø24.8 bore & above lower DuPont clearance bay

DISP_DIA        = 38.0
DISP_ACTIVE_DIA = 32.4
DISP_THICK      = 3.2
DISP_TAB_W      = 23.0
DISP_TAB_DROP   = 7.5
DISP_FACE_X     = 10.5
# Real factory-soldered 7-pin 2.54 mm male header protruding straight out the back (-X) of GC9A01
HDR_WIDTH       = 17.8
HDR_SHROUD_H    =  2.54
HDR_SHROUD_L    =  2.54
HDR_PIN_L       =  6.00  # Total projection behind PCB = 8.54 mm

C5_W            = 18.0
C5_H            = 28.0
C5_THICK        = 5.2
C5_X            =  1.2   # Centers real USB-C port (X=-1.2) inside Ø16 top turret shaft -> 0.000 mm3 even for 12x6.6 mm USB-C plugs + 5.1 mm rear wiring bay!

MAG_BODY_L      = 17.54
MAG_FLANGE_L    = 19.54
MAG_W           = 4.00
MAG_BODY_H      = 4.00
MAG_FLANGE_H    = 1.00
MAG_FLANGE_OFF  = 2.00

# SS12D00G3 / G4 Micro Slide Power Switch (0.5 A @ 50 V DC) — Proposta 1 U-Slot Drop-In + L-Lock!
SW_BODY_Y       =  8.60  # Real SS12D00G3 body width 8.5-8.65 mm (snug cradle = 9.00 mm)
SW_BODY_Z       =  4.50  # Body height (cradle floor = -33.70, top clearance under cap = -28.85)
SW_BODY_X       =  3.60  # Real SS12D00G3 body depth 3.5-3.7 mm (snug cradle = 3.90 mm!)
SW_PIN_X        =  3.80  # Rear solder pins projecting backward (+X)
SW_KNOB_L       =  3.50  # G3 (3 mm) / G4 (4 mm) actuator knob
SW_CENTER_Z     = -31.40 # Sits cleanly on -33.70 floor; rear pins clear magnetic connector (-31.80) completely!

OPTIC_Z         = 0.0
RAIL_TOP_Z      = -35.8
PIC_BOLT_Z      = RAIL_TOP_Z - 1.35  # -37.15 mm: M3x25 cross-bolts pass cleanly inside 2.85-3.00 mm MIL-STD-1913 slots!

# 100% Symmetric CNC-Chamfered Central Saddle (33.0 mm x 43.2 mm)
SADDLE_CX       =  0.0
SADDLE_X_FRONT  = -16.5
SADDLE_X_REAR   =  16.5
SADDLE_LEN      = SADDLE_X_REAR - SADDLE_X_FRONT   # 33.0 mm
SADDLE_HALF_W   =  21.6                            # 43.2 mm width
SADDLE_TOP_Z    =  22.0
SADDLE_CHAMF    =  1.8

# 100% Coaxial Ultra-Short MIL-STD-1913 Picatinny Base (39.0 mm, exact 3-slot pitch)
BASE_CX         =  0.0
BASE_X_FRONT    = -19.5
BASE_X_REAR     =  19.5
BASE_LEN        = BASE_X_REAR - BASE_X_FRONT       # 39.0 mm
BOLT_F_X        = -15.0                            # Front M4 clamp bolt + recoil lug
BOLT_R_X        =  15.0                            # Rear M4 clamp bolt (30.0 mm = 3 slots)
STEM_HALF_W     =  15.6                            # 31.2 mm pedestal

# Exact same 163.5 mm overall length (83.5 mm Front vs 80.0 mm Rear = 1.04:1)
FRONT_TIP_X     = -83.5
REAR_BODY_END_X =  74.5   # +5.5 mm diopter lip -> +80.0 mm
FRONT_TUBE_R    =  15.0   # True Ø30.0 mm front scope main tube

# v7 Front Bell B ("LPVO Sleek 28") parameters
FRONT_BELL_R    =  18.4   # Base radius
FRONT_AO_R      =  19.0   # Ø38.0 mm 18-flute AO ring
FRONT_RIM_R     =  18.0   # Ø36.0 mm front hooded rim
FRONT_NECK_R    =  16.9   # Ø33.8 mm sleek taper shoulder
FRONT_BORE_R    =  12.4   # Ø24.8 mm unobstructed hollow through-bore
FRONT_GROOVE_R  =  17.0   # 1.00 mm deep front accent ring groove (solid wall >= 1.35 mm!)
FRONT_ACC_X     =  FRONT_TIP_X + 4.4  # -79.1 mm

# v7 Rear Ocular ("Proposta 2 — Sniper Slanciato") parameters
REAR_TUBE_R     =  17.2   # Slim Ø34.4 mm rear main tube
REAR_ZR_X       =  38.0   # Shifted +3.0 mm toward eye for cleaner billet balance
REAR_ZR_W       =   9.0   # 9.0 mm knurled zoom ring
REAR_ZR_R       =  20.7   # Ø41.4 mm zoom ring outer diameter
REAR_WAIST_R    =  17.4   # Ø34.8 mm sleek post-zoom waist
REAR_FLARE_END  =  66.0   # End of 16.0 mm sculpted sniper cone (reaches Ø40.6 mm!)
REAR_EYE_R      =  20.3   # Ø40.6 mm rear ocular rim
REAR_GROOVE_R   =  19.20  # 1.10 mm deep rear accent ring groove (solid wall >= 2.02 mm!)
REAR_ACC_X      =  67.2   # Shifted +5.6 mm toward eye to mirror front accent ring!
LENS_DIA        =  34.0   # Standard Ø34.0 mm optional aesthetic glass lens (bore = 34.35 mm)

# Elastic snap-in ring spring preload (undersized inner radius so rings grip tightly!)
RING_PRELOAD_R  =   0.30  # -0.30 mm radial (-0.60 mm diameter) elastic clamping interference!
RING_SPLIT_GAP  =   1.20  # 1.20 mm unloaded split gap (clean on 0.4 mm nozzle, ~3.0 mm when mounted)

CHAMBER_R       = (DISP_DIA + TOL * 2.4) / 2.0     # 19.30 mm (Ø38.6 mm full slide-in chamber)


# ===========================================================================
# Geometry Helpers
# ===========================================================================
def box(lx, ly, lz, x=0.0, y=0.0, z=0.0):
    return Part.makeBox(lx, ly, lz, V(x, y - ly / 2.0, z))

def cyl_x(r, length, x=0.0, y=0.0, z=0.0):
    return Part.makeCylinder(r, length, V(x, y, z), V(1, 0, 0))

def cyl_y(r, length, x=0.0, y=0.0, z=0.0):
    return Part.makeCylinder(r, length, V(x, y, z), V(0, 1, 0))

def cyl_z(r, length, x=0.0, y=0.0, z=0.0):
    return Part.makeCylinder(r, length, V(x, y, z), V(0, 0, 1))

def cone_x(r1, r2, length, x=0.0, y=0.0, z=0.0):
    return Part.makeCone(r1, r2, length, V(x, y, z), V(1, 0, 0))

def hex_prism_z(cx, cy, z_start, height, r_outer):
    pts = [V(cx + r_outer * math.cos(math.radians(60 * k)),
             cy + r_outer * math.sin(math.radians(60 * k)), z_start) for k in range(6)]
    pts.append(pts[0])
    return Part.Face(Part.makePolygon(pts)).extrude(V(0, 0, height))

def hex_prism_y(cx, y_start, cz, length_y, r_outer):
    pts = [V(cx + r_outer * math.cos(math.radians(60 * k)),
             y_start,
             cz + r_outer * math.sin(math.radians(60 * k))) for k in range(6)]
    pts.append(pts[0])
    return Part.Face(Part.makePolygon(pts)).extrude(V(0, length_y, 0))

def extrude_xz(pts_xz, thickness, y_center=0.0):
    pts = [V(x, y_center - thickness / 2.0, z) for (x, z) in pts_xz]
    pts.append(pts[0])
    return Part.Face(Part.makePolygon(pts)).extrude(V(0, thickness, 0))

def extrude_yz(pts_yz, length, x_start=0.0):
    pts = [V(x_start, y, z) for (y, z) in pts_yz]
    pts.append(pts[0])
    return Part.Face(Part.makePolygon(pts)).extrude(V(length, 0, 0))

def wire_yz(pts_yz, x_pos):
    pts = [V(x_pos, y, z) for (y, z) in pts_yz]
    pts.append(pts[0])
    return Part.makePolygon(pts)

def inset_yz(pts_yz, delta):
    out = []
    for (y, z) in pts_yz:
        sy = 1.0 if y >= 0 else -1.0
        sz = 1.0 if z >= 0 else -1.0
        ny = sy * max(0.5, abs(y) - delta * (0.95 if abs(y) > 16.0 else 0.75))
        nz = sz * max(0.5, abs(z) - delta * (0.95 if abs(z) > 16.0 else 0.75))
        out.append((ny, nz))
    return out

def make_stadium_z(cx, cy, length_x, width_y, z_start, height_z):
    r = width_y / 2.0
    dx = max(0.2, length_x - width_y)
    b = Part.makeBox(dx, width_y, height_z, V(cx - dx / 2.0, cy - r, z_start))
    c1 = cyl_z(r, height_z, cx - dx / 2.0, cy, z_start)
    c2 = cyl_z(r, height_z, cx + dx / 2.0, cy, z_start)
    return b.fuse(c1).fuse(c2)

def safe_fuse(shapes):
    res = shapes[0]
    for s in shapes[1:]:
        res = res.fuse(s)
    try:
        res = res.removeSplitter()
    except Exception:
        pass
    return res

def safe_cut(base, tools):
    res = base
    for t in tools:
        res = res.cut(t)
    return res

def make_magnetic_pocket(cx, z_mating_face, facing_down=True):
    w = MAG_W + TOL * 1.2
    bl = MAG_BODY_L + TOL * 1.4
    fl = MAG_FLANGE_L + TOL * 1.4
    if facing_down:
        body_cut   = make_stadium_z(cx, 0.0, bl, w, z_mating_face - 0.5, MAG_BODY_H + 1.0)
        flange_cut = make_stadium_z(cx, 0.0, fl, w, z_mating_face + MAG_FLANGE_OFF, 6.5)
        # Bayonet drop-and-slide retainer pocket for `12_Mag_Connector_Lock` (stroke dx = -2.5 -> 0.0 mm):
        # Starts at X = -11.80 -> preserves 1.70 mm solid rear shoulders behind SS12D00G3 switch (-13.50)!
        well_cut   = box(22.0,  8.4, 10.0, cx - 11.80, 0.0, -31.85)
        rail_cut   = box(15.2, 11.5,  2.20, cx -  9.00, 0.0, -31.85)  # 2.25 mm solid roof above Z = -29.65!
        notch_f    = box( 2.9, 11.5,  8.00, cx -  8.65, 0.0, -31.85)  # drop-in entry notch (front tabs at dx=-2.5)
        notch_r    = box( 2.9, 11.5,  8.00, cx +  0.55, 0.0, -31.85)  # drop-in entry notch (rear tabs at dx=-2.5)
        return safe_fuse([body_cut, flange_cut, well_cut, rail_cut, notch_f, notch_r])
    else:
        body_cut = make_stadium_z(cx, 0.0, bl, w, z_mating_face - MAG_BODY_H - 0.5, MAG_BODY_H + 1.0)
        flange_cut = make_stadium_z(cx, 0.0, fl, w, z_mating_face - MAG_BODY_H - 2.0, MAG_BODY_H - MAG_FLANGE_OFF + 2.0)
        wire_cut = box(12.0, 5.5, 10.0, cx - 6.0, 0.0, z_mating_face - MAG_BODY_H - 9.0)
        return safe_fuse([body_cut, flange_cut, wire_cut])


# ===========================================================================
# 1. CNC MONOBLOCK BODY + SLEEK SNIPER TAPERED OCULAR (PROPOSTA 2)
# ===========================================================================
def build_scope_main_body():
    hw = SADDLE_HALF_W   # 21.6 mm
    tz = SADDLE_TOP_Z    # +22.0 mm
    c  = SADDLE_CHAMF    # 1.8 mm
    saddle_full = [
        (-13.0, -21.5), (-18.6, -18.6), (-hw, -14.8), (-hw, 11.8),
        (-18.2,  18.2), (-12.6,  tz),   ( 12.6, tz),  ( 18.2, 18.2),
        ( hw,    11.8), ( hw,   -14.8), ( 18.6, -18.6), (13.0, -21.5),
    ]
    saddle_inset = inset_yz(saddle_full, c)
    w_f0 = wire_yz(saddle_inset, SADDLE_X_FRONT)
    w_f1 = wire_yz(saddle_full,  SADDLE_X_FRONT + c)
    w_r1 = wire_yz(saddle_full,  SADDLE_X_REAR - c)
    w_r0 = wire_yz(saddle_inset, SADDLE_X_REAR)
    saddle_block = safe_fuse([
        Part.makeLoft([w_f0, w_f1], True, True),
        extrude_yz(saddle_full, SADDLE_LEN - 2.0 * c, SADDLE_X_FRONT + c),
        Part.makeLoft([w_r1, w_r0], True, True),
    ])

    # Chamfered Billet Collars anchoring ALL 3 Turrets (Top, Left, Right)
    turret_top_collar   = Part.makeCone(11.8, 10.2, 1.8, V(SADDLE_CX, 0.0, SADDLE_TOP_Z - 0.2), V(0, 0, 1))
    turret_top_boss     = cyl_z(10.2, 2.95, SADDLE_CX, 0.0, SADDLE_TOP_Z + 1.2)  # Top at Z=26.15 -> 0.05 mm clean gap below 03 skirt!
    turret_left_collar  = Part.makeCone(11.6, 10.0, 1.6, V(SADDLE_CX, SADDLE_HALF_W - 0.2, OPTIC_Z), V(0,  1, 0))
    turret_right_collar = Part.makeCone(11.6, 10.0, 1.6, V(SADDLE_CX, -SADDLE_HALF_W + 0.2, OPTIC_Z), V(0, -1, 0))

    # v7 Proposta 2 ("Sniper Slanciato"): extended Ø34.4 mm rear tube + shifted zoom ring
    # + slender Ø34.8 mm post-zoom waist + 16.0 mm sculpted conical sniper flare to Ø40.6 mm!
    zr_x, zr_w, zr_r = REAR_ZR_X, REAR_ZR_W, REAR_ZR_R
    rear_collar = cone_x(18.6, REAR_TUBE_R, 2.2, SADDLE_X_REAR - 0.2, 0.0, OPTIC_Z)
    rear_tube   = cyl_x(REAR_TUBE_R, (zr_x - 2.0) - (SADDLE_X_REAR + 1.5) + 2.0, SADDLE_X_REAR + 1.5, 0.0, OPTIC_Z)

    z_lead     = cone_x(REAR_TUBE_R, zr_r, 3.0, zr_x - 3.0, 0.0, OPTIC_Z)
    z_ring     = cyl_x(zr_r, zr_w, zr_x, 0.0, OPTIC_Z)
    x_after_zr = zr_x + zr_w                              # 47.0 mm
    z_step     = cone_x(zr_r, REAR_WAIST_R, 2.0, x_after_zr, 0.0, OPTIC_Z)
    x_neck0    = x_after_zr + 2.0                         # 49.0 mm
    neck_len   = 1.0
    eye_neck   = cyl_x(REAR_WAIST_R, neck_len + 0.6, x_neck0 - 0.3, 0.0, OPTIC_Z)
    x_flare0   = x_neck0 + neck_len                       # 50.0 mm
    eye_flare  = cone_x(REAR_WAIST_R, REAR_EYE_R, REAR_FLARE_END - x_flare0, x_flare0, 0.0, OPTIC_Z)
    eye_body   = cyl_x(REAR_EYE_R, (REAR_BODY_END_X - 1.5) - (REAR_FLARE_END - 0.3), REAR_FLARE_END - 0.3, 0.0, OPTIC_Z)
    eye_bevel  = cone_x(REAR_EYE_R, 19.2, 1.5, REAR_BODY_END_X - 1.5, 0.0, OPTIC_Z)

    # Knurled Round Nightforce-PTL Style 45° Throw Lever Peg (centered on shifted zoom ring)
    tl_ang_deg = 40.0
    tl_ang = math.radians(90.0 - tl_ang_deg)
    tl_x = zr_x + zr_w / 2.0
    peg_stem   = cyl_z(2.25, 4.0, tl_x, 0.0, 19.0)
    peg_gusset = Part.makeCone(4.0, 2.0, 5.4, V(tl_x + 1.8, 0.0, 19.2), V(-0.45, 0.0, 1.0))
    peg_head   = cyl_z(2.85, 4.4, tl_x, 0.0, 22.6)
    peg_tip    = Part.makeCone(2.85, 2.15, 0.9, V(tl_x, 0.0, 27.0), V(0, 0, 1))
    throw_ptl  = safe_fuse([peg_stem, peg_gusset, peg_head, peg_tip])
    ptl_cuts = [
        cyl_z(3.4, 0.7, tl_x, 0.0, 22.2).cut(cyl_z(2.15, 0.7, tl_x, 0.0, 22.2)),
        cyl_z(1.2, 0.8, tl_x, 0.0, 27.3),
    ]
    for k in range(10):
        a = k * (2.0 * math.pi / 10.0)
        ptl_cuts.append(cyl_z(0.45, 4.0, tl_x + 2.95 * math.cos(a), 2.95 * math.sin(a), 22.8))
    throw_ptl = safe_cut(throw_ptl, ptl_cuts)
    throw_ptl.rotate(V(0, 0, 0), V(1, 0, 0), -tl_ang_deg)

    # 100% Symmetric Coaxial 39 mm CNC Picatinny Stem (45° swept tactical buttress shoulders front & rear!)
    stem_xz = [
        (SADDLE_X_FRONT + 0.2, -14.0),
        (SADDLE_X_REAR  - 0.2, -14.0),
        (SADDLE_X_REAR  - 0.2, -24.4),
        (BASE_X_REAR,          -27.6),
        (BASE_X_REAR,          RAIL_TOP_Z),
        (BASE_X_FRONT,         RAIL_TOP_Z),
        (BASE_X_FRONT,         -27.6),
        (SADDLE_X_FRONT + 0.2, -24.4),
    ]
    stem = extrude_xz(stem_xz, STEM_HALF_W * 2.0, 0.0)

    # 100% Mirrored Z = -30.8 mm (RAIL_TOP_Z + 5.0) horizontal rail-bar step on RIGHT (-Y) side
    # Matches the exact top height of 05_Picatinny_Clamp_Jaw on the LEFT (+Y) side!
    right_step_cut = extrude_yz([
        (-14.5, RAIL_TOP_Z - 0.5),
        (-16.5, RAIL_TOP_Z - 0.5),
        (-16.5, RAIL_TOP_Z + 5.0),
        (-14.5, RAIL_TOP_Z + 5.0),
    ], BASE_LEN + 2.0, BASE_X_FRONT - 1.0)
    stem = safe_cut(stem, [right_step_cut])

    jaw_yz = [
        (-14.5, RAIL_TOP_Z + 1.0), (-14.5, RAIL_TOP_Z - 6.2),
        (-8.2,  RAIL_TOP_Z - 6.2), (-8.2,  RAIL_TOP_Z - 5.3),
        (-10.9, RAIL_TOP_Z - 2.6), (-8.2,  RAIL_TOP_Z),
        ( 8.2,  RAIL_TOP_Z),       ( 8.2,  RAIL_TOP_Z + 1.0),
    ]
    fixed_jaw = extrude_yz(jaw_yz, BASE_LEN, BASE_X_FRONT)

    # Crisp 45° CNC vertical deburring chamfers on front & rear corners of base & rail bar
    def corner_bevel_z(xc, yc, sx, sy, csz, z0, h):
        p1 = V(xc + sx * 0.5, yc + sy * 0.5, z0)
        p2 = V(xc - sx * csz, yc + sy * 0.5, z0)
        p3 = V(xc + sx * 0.5, yc - sy * csz, z0)
        return Part.Face(Part.makePolygon([p1, p2, p3, p1])).extrude(V(0, 0, h))

    base_corner_bevels = [
        corner_bevel_z(BASE_X_FRONT, -14.5, -1, -1, 1.2, RAIL_TOP_Z - 6.5, 13.0),
        corner_bevel_z(BASE_X_REAR,  -14.5,  1, -1, 1.2, RAIL_TOP_Z - 6.5, 13.0),
        corner_bevel_z(BASE_X_FRONT, -15.6, -1, -1, 1.0, RAIL_TOP_Z + 4.8,  9.0),
        corner_bevel_z(BASE_X_REAR,  -15.6,  1, -1, 1.0, RAIL_TOP_Z + 4.8,  9.0),
        corner_bevel_z(BASE_X_FRONT,  15.6, -1,  1, 1.0, RAIL_TOP_Z + 4.8,  9.0),
        corner_bevel_z(BASE_X_REAR,   15.6,  1,  1, 1.0, RAIL_TOP_Z + 4.8,  9.0),
    ]
    stem = safe_cut(stem, base_corner_bevels)
    fixed_jaw = safe_cut(fixed_jaw, base_corner_bevels[:2])
    # Matching Tactical Bolt Collars on RIGHT (-Y) fixed jaw — 100% mirror of 05_Picatinny_Clamp_Jaw!
    bz = PIC_BOLT_Z
    rboss_f     = cyl_y(4.10, 2.30, BOLT_F_X, -15.80, bz)
    rboss_f_bev = Part.makeCone(4.10, 3.70, 0.55, V(BOLT_F_X, -15.80, bz), V(0, -1, 0))
    rboss_r     = cyl_y(4.10, 2.30, BOLT_R_X, -15.80, bz)
    rboss_r_bev = Part.makeCone(4.10, 3.70, 0.55, V(BOLT_R_X, -15.80, bz), V(0, -1, 0))
    # Note: both steel M3x25 cross-bolts pass directly through the Picatinny cross-slots (double steel recoil lugs!)

    shape = safe_fuse([
        saddle_block, turret_top_collar, turret_top_boss, turret_left_collar, turret_right_collar,
        rear_collar, rear_tube,
        z_lead, z_ring, z_step, eye_neck, eye_flare, eye_body, eye_bevel,
        throw_ptl,
        stem, fixed_jaw, rboss_f, rboss_f_bev, rboss_r, rboss_r_bev
    ])

    # Internal viewing bore matched to keep >= 2.2 mm wall at Ø34.8 mm waist & zero vignetting
    inner_waist_r = min(15.3, REAR_WAIST_R - 2.2)   # 15.20 mm (Ø30.4 mm bore)
    cuts = [
        # 1. Optical Rear Viewing Tunnel + Standard Ø34.0 mm Optional Lens Seat
        cone_x(16.3, inner_waist_r, 7.5, DISP_FACE_X - 0.5, 0.0, OPTIC_Z),
        cyl_x(inner_waist_r, (x_flare0 + 1.0) - (DISP_FACE_X + 6.5), DISP_FACE_X + 6.5, 0.0, OPTIC_Z),
        cone_x(inner_waist_r, 16.6, (REAR_FLARE_END - x_flare0) + 1.0, x_flare0, 0.0, OPTIC_Z),
        cyl_x(16.6, (REAR_BODY_END_X - 9.0) - (REAR_FLARE_END - 1.0) + 2.0, REAR_FLARE_END - 1.0, 0.0, OPTIC_Z),
        cyl_x((LENS_DIA + 0.35) / 2.0, 11.0, REAR_BODY_END_X - 10.0, 0.0, OPTIC_Z),
        cyl_x(18.0, 5.2, REAR_BODY_END_X - 4.8, 0.0, OPTIC_Z),

        # 2. FULL SLIDE-IN Ø38.6 mm CHAMBER + CONTINUOUS 23.8 mm TAB & 7-PIN HEADER BAY
        cyl_x(CHAMBER_R, (DISP_FACE_X + 0.2) - (SADDLE_X_FRONT - 1.0), SADDLE_X_FRONT - 1.0, 0.0, OPTIC_Z),
        box((DISP_FACE_X + 0.2) - (SADDLE_X_FRONT - 1.0), DISP_TAB_W + 0.8, 13.5,
            SADDLE_X_FRONT - 1.0, 0.0, -(DISP_DIA / 2.0) - DISP_TAB_DROP - 0.9),
        # Forward GC9A01 + 02 tab_plug slide-in clearance deck (Z >= -27.40, |Y| <= 11.9 -> 0.0000 mm3 slide-in!)
        box(5.0, DISP_TAB_W + 0.8, 10.0, BASE_X_FRONT - 0.5, 0.0, -27.40),

        # 3. ESP32-C5-Zero Guide Slot + Top USB-C Shaft (centered directly over real USB-C port at X = C5_X - 2.4!)
        box(C5_THICK + 1.4, C5_W + 0.6, C5_H + 1.5, C5_X - (C5_THICK + 1.4) / 2.0, 0.0, -14.2),
        cyl_z(8.0, 17.0, SADDLE_CX, 0.0, 13.0),
        make_stadium_z(C5_X - 2.4, 0.0, 9.2, 13.8, 13.5, 9.2),  # Lower throat centered on USB-C -> 0.000 mm3 for 12x6.6 mm plugs!

        # 4. 4-Pin Magnetic Pogo-Pin Connector Pocket + vertical wire duct
        make_magnetic_pocket(BASE_CX, RAIL_TOP_Z, facing_down=True),

        # 4b. SS12D00G3 / G4 Power Switch Bay (Proposta 1: U-Slot Top Drop-In + 6-Axis L-Lock on Bell 02!)
        # Front U-slot OPEN ALL THE WAY THROUGH 45° front buttress (6.4 mm wide, Z = -32.7 .. -23.7) -> knob drops straight down!
        box(2.2, 6.4, 9.0, BASE_X_FRONT - 0.3, 0.0, -32.70),
        # Snug drop-in body cradle (9.0 mm wide x 3.9 mm deep, OPEN TO TOP!) eliminates front-back & side wobble on real SS12D00G3!
        box(3.9, 9.0, 9.8, BASE_X_FRONT + 1.2, 0.0, -33.70),
        # Rear solder-pin drop-in zone (6.8 mm wide -> leaves 1.1 mm solid back-stop shoulders on BOTH sides at X = -14.40!):
        #   - Immediately behind switch (X = -14.4 .. -10.0, ahead of magnetic flange at -9.77): floor at Z = -33.20
        #   - Continuing backward above magnetic connector (X = -10.2 .. -5.0): floor at Z = -31.50 (clears -31.80!)
        box(4.4, 6.8, 7.2, BASE_X_FRONT + 5.1, 0.0, -33.20),
        box(5.4, 6.8, 5.5, BASE_X_FRONT + 9.3, 0.0, -31.50),

        # 5. Side Turret Sockets
        cyl_y(5.6, 6.0, SADDLE_CX,  SADDLE_HALF_W - 4.0, OPTIC_Z),
        cyl_y(5.6, 6.0, SADDLE_CX, -SADDLE_HALF_W - 2.0, OPTIC_Z),

        # 6. TRUE MIL-STD-1913 Double-Wedge +Y Dovetail Pocket + M3x25 Cross-Bolt Bores + Captive M3 Hex Nut Pockets
        extrude_yz([
            (10.0, RAIL_TOP_Z - 0.5), (10.0, RAIL_TOP_Z), (12.2, RAIL_TOP_Z + 1.6),
            (10.0, RAIL_TOP_Z + 3.8), (10.0, RAIL_TOP_Z + 5.2),
            (17.0, RAIL_TOP_Z + 5.2), (17.0, RAIL_TOP_Z - 0.5),
        ], BASE_LEN + 2.0, BASE_X_FRONT - 1.0),
        cyl_y(1.70, 34.0, BOLT_F_X, -17.0, PIC_BOLT_Z),
        hex_prism_y(BOLT_F_X, -17.0, PIC_BOLT_Z, 6.0, 3.32),
        cyl_y(3.05,  6.5, BOLT_F_X,  11.0, PIC_BOLT_Z),  # Clean M3 DIN 912 head clearance past +Y dovetail!
        cyl_y(1.70, 34.0, BOLT_R_X, -17.0, PIC_BOLT_Z),
        hex_prism_y(BOLT_R_X, -17.0, PIC_BOLT_Z, 6.0, 3.32),
        cyl_y(3.05,  6.5, BOLT_R_X,  11.0, PIC_BOLT_Z),  # Clean M3 DIN 912 head clearance past +Y dovetail!
        # Matching CNC horizontal flute between right tactical collars (100% mirror of 05!)
        extrude_xz([(-8.5, PIC_BOLT_Z - 1.4), (8.5, PIC_BOLT_Z - 1.4), (9.8, PIC_BOLT_Z),
                    (8.5, PIC_BOLT_Z + 1.4), (-8.5, PIC_BOLT_Z + 1.4), (-9.8, PIC_BOLT_Z)], 1.6, -14.2),

        # 7. 2x Flush Radial M3 Clearance Holes + Counterbores (for M3x10 / M3x8 screws into brass inserts in 02!)
        cyl_y(M3_CLEAR_DIA / 2.0, 12.0, M3_SCREW_X, -SADDLE_HALF_W - 0.5, M3_SCREW_Z),
        cyl_y(2.95,  2.6,               M3_SCREW_X, -SADDLE_HALF_W - 0.2, M3_SCREW_Z),
        cyl_y(M3_CLEAR_DIA / 2.0, 12.0, M3_SCREW_X,  SADDLE_HALF_W - 11.5, M3_SCREW_Z),
        cyl_y(2.95,  2.6,               M3_SCREW_X,  SADDLE_HALF_W - 2.4,  M3_SCREW_Z),

        # 8. 100% Symmetric Two-Step Aerospace Spuhr-style 45° CNC Side Relief Windows
        #    Centered cleanly between +Y clamp dovetail (-30.6) and central saddle bevel (-20.15):
        #    Outer Z = -29.40..-22.80 (H=6.60 mm), Inner Z = -28.05..-24.15 (uniform ~1.35 mm stepped frame!)
        extrude_xz([(-8.2, -29.40), (8.2, -29.40), (11.2, -26.10), (8.2, -22.80), (-8.2, -22.80), (-11.2, -26.10)], 1.8,  STEM_HALF_W - 0.1),
        extrude_xz([(-8.2, -29.40), (8.2, -29.40), (11.2, -26.10), (8.2, -22.80), (-8.2, -22.80), (-11.2, -26.10)], 1.8, -STEM_HALF_W + 0.1),
        extrude_xz([(-7.4, -28.05), (7.4, -28.05), ( 9.3, -26.10), (7.4, -24.15), (-7.4, -24.15), ( -9.3, -26.10)], 1.6,  STEM_HALF_W - 0.8),
        extrude_xz([(-7.4, -28.05), (7.4, -28.05), ( 9.3, -26.10), (7.4, -24.15), (-7.4, -24.15), ( -9.3, -26.10)], 1.6, -STEM_HALF_W + 0.8),

        # 9. Crisp CNC Cheek Accent Flutes & Top Turret Index Mark on Central Billet
        extrude_xz([(-13.2, 2.0), (-11.6, 2.0), (-11.6, 10.5), (-13.2, 10.5)], 1.6,  SADDLE_HALF_W - 0.1),
        extrude_xz([( 11.6, 2.0), ( 13.2, 2.0), ( 13.2, 10.5), ( 11.6, 10.5)], 1.6,  SADDLE_HALF_W - 0.1),
        extrude_xz([(-13.2, 2.0), (-11.6, 2.0), (-11.6, 10.5), (-13.2, 10.5)], 1.6, -SADDLE_HALF_W + 0.1),
        extrude_xz([( 11.6, 2.0), ( 13.2, 2.0), ( 13.2, 10.5), ( 11.6, 10.5)], 1.6, -SADDLE_HALF_W + 0.1),
        box(2.4, 1.3, 1.2, 11.6, 0.0, SADDLE_TOP_Z - 0.6),

        # 10. Rear Signature Accent Ring Seat (1.10 mm deep groove at X = 67.2 mm, wall >= 2.02 mm!)
        cyl_x(21.5, 2.0, REAR_ACC_X, 0.0, OPTIC_Z).cut(cyl_x(REAR_GROOVE_R, 2.0, REAR_ACC_X, 0.0, OPTIC_Z)),
        cyl_x(REAR_TUBE_R + 1.0, 1.0, SADDLE_X_REAR + 4.2, 0.0, OPTIC_Z).cut(cyl_x(REAR_TUBE_R - 0.5, 1.0, SADDLE_X_REAR + 4.2, 0.0, OPTIC_Z)),
        box(3.8, 1.3, 1.8, zr_x - 8.5, 0.0, REAR_TUBE_R - 0.8),
    ]

    # Triple 45° CNC Tech Cooling Slots on BOTH upper diagonal shoulders
    for sx in (-6.0, 0.0, 6.0):
        for side_sign in (1.0, -1.0):
            slot = Part.makeBox(2.2, 4.0, 5.2, V(sx - 1.1, -2.0, -2.6))
            slot.rotate(V(0, 0, 0), V(1, 0, 0), side_sign * 42.0)
            slot.translate(V(0.0, side_sign * 19.8, 16.4))
            cuts.append(slot)

    # 3 Safe Internal Anti-Glare Optical Baffle Grooves (always >= 1.8 mm wall!)
    for bx, br in ((24.0, inner_waist_r + 0.55), (33.0, inner_waist_r + 0.55), (58.0, 16.4)):
        cuts.append(cyl_x(br, 1.1, bx, 0.0, OPTIC_Z))

    # 24 Knurling flutes around Rear Magnification Ring (skipping knurled PTL throw lever)
    for i in range(24):
        ang = i * (2.0 * math.pi / 24.0)
        if abs(ang - tl_ang) < 0.30:
            continue
        cuts.append(cyl_x(0.82, zr_w - 1.2, zr_x + 0.6, (zr_r + 0.2) * math.cos(ang), (zr_r + 0.2) * math.sin(ang)))

    return safe_cut(shape, cuts)


# ===========================================================================
# 2. LPVO SLEEK 28 HOLLOW FRONT BELL (PROPOSTA B — Ø38.0 AO / Ø36.0 RIM)
# ===========================================================================
def build_front_bell():
    ao_r   = FRONT_AO_R     # 19.0 mm (Ø38.0 mm AO ring)
    rim_r  = FRONT_RIM_R    # 18.0 mm (Ø36.0 mm front hooded rim)
    neck_r = FRONT_NECK_R   # 16.9 mm (Ø33.8 mm taper shoulder)

    # Precision zero-wobble snug-fit spigot inside Ø38.60 mm chamber:
    # - Core Ø38.44 mm (R=19.22, only 0.08 mm radial clearance vs old 0.12 mm!) + 45° rear lead-in chamfer
    # - 7 tapered axial crush/centering micro-ribs wrapping upper + lower-side arcs (peak Ø38.68 mm = +0.04 mm
    #   gentle interference on 7 contact points -> slides in smoothly, ZERO play/rocking even before M3 screws!)
    # - Snug 23.62 mm tab plug (0.09 mm/side inside 23.80 mm bay) for crisp anti-rotation lock
    spigot       = cyl_x(CHAMBER_R - 0.08, 5.95, SADDLE_X_FRONT, 0.0, OPTIC_Z)
    spigot_lead  = cone_x(CHAMBER_R - 0.08, CHAMBER_R - 0.55, 0.55, SADDLE_X_FRONT + 5.95, 0.0, OPTIC_Z)
    tab_plug     = box(5.5, DISP_TAB_W + 0.62, 11.2, SADDLE_X_FRONT, 0.0, -(DISP_DIA / 2.0) - DISP_TAB_DROP - 0.8)
    # Proposta 1: Integrated L-shaped Switch Lock-Down Cap on 02_Scope_Front_Bell!
    #   ALL 3 sections are 5.90 mm wide -> glides effortlessly STRAIGHT THROUGH the 6.40 mm front U-slot
    #   during horizontal slide-in (0.0000 mm3 collision at EVERY step!), locks switch on +Z & -X!
    sw_cap_stem  = box(2.75, 5.9, 2.35, SADDLE_X_FRONT,     0.0, -28.85)
    sw_cap_top   = box(1.95, 5.9, 1.25, BASE_X_FRONT + 1.25, 0.0, -28.85)
    sw_cap_front = box(1.30, 5.9, 2.25, BASE_X_FRONT,       0.0, -29.85)
    sw_lock_foot = safe_fuse([sw_cap_stem, sw_cap_top, sw_cap_front])
    collar_taper = cone_x(FRONT_TUBE_R, CHAMBER_R - 0.08, 4.2, SADDLE_X_FRONT - 4.2, 0.0, OPTIC_Z)

    spigot_ribs = []
    for ang_deg in (-18.0, 16.0, 52.0, 90.0, 128.0, 164.0, 198.0):
        ang = math.radians(ang_deg)
        rc = (CHAMBER_R + 0.04) - 0.55   # rc + 0.55 = 19.34 mm peak (Ø38.68 mm inside Ø38.60 mm chamber!)
        ry, rz = rc * math.cos(ang), rc * math.sin(ang)
        spigot_ribs.append(cyl_x(0.55, 5.15, SADDLE_X_FRONT, ry, rz))
        spigot_ribs.append(cone_x(0.55, 0.18, 0.80, SADDLE_X_FRONT + 5.15, ry, rz))

    # Sleek LPVO Tactical AO exterior
    main_tube    = cyl_x(FRONT_TUBE_R, 21.0, -41.0, 0.0, OPTIC_Z)
    taper1       = cone_x(neck_r, FRONT_TUBE_R, 14.0, -55.0, 0.0, OPTIC_Z)
    step_neck    = cyl_x(neck_r, 3.6, -58.6, 0.0, OPTIC_Z)
    ao_lead      = cone_x(ao_r, neck_r, 2.0, -60.6, 0.0, OPTIC_Z)
    ao_ring      = cyl_x(ao_r, 10.8, -71.4, 0.0, OPTIC_Z)
    ao_drop      = cone_x(rim_r, ao_r, 1.5, -72.9, 0.0, OPTIC_Z)
    front_rim    = cyl_x(rim_r, 9.5, FRONT_TIP_X + 1.5, 0.0, OPTIC_Z)
    front_bevel  = cone_x(rim_r - 1.3, rim_r, 1.5, FRONT_TIP_X, 0.0, OPTIC_Z)

    shape = safe_fuse([
        spigot, spigot_lead, tab_plug, sw_lock_foot, collar_taper, main_tube, taper1, step_neck,
        ao_lead, ao_ring, ao_drop, front_rim, front_bevel
    ] + spigot_ribs)

    # 100% OPEN HOLLOW INTERIOR (no closed cone!) -> thermal ventilation + 5 GHz Wi-Fi + zero internal overhangs!
    # inner_step1 = 15.65 mm (Ø31.3 mm) leaves a rock-solid 1.35 mm wall behind the 1.00 mm front accent groove!
    inner_step1 = 15.65
    inner_step2 = 15.05
    inner_step3 = 14.45

    cuts = [
        # Continuous unobstructed Ø24.8 mm open main through-bore
        cyl_x(FRONT_BORE_R, 56.0, -64.0, 0.0, OPTIC_Z),
        # Smooth self-supporting internal cone flaring from Ø24.8 mm bore to stepped optical front bezel
        cone_x(inner_step3, FRONT_BORE_R, 14.0, -68.0, 0.0, OPTIC_Z),
        # Multi-step inner optical bezel rings (ready for future push-fit cap, tinted glass, or killflash!)
        cyl_x(inner_step3, 6.0, -73.0, 0.0, OPTIC_Z),
        cyl_x(inner_step2, 6.0, -78.5, 0.0, OPTIC_Z),
        cyl_x(inner_step1, 7.5, FRONT_TIP_X - 1.5, 0.0, OPTIC_Z),

        # Generous lower clearance pocket inside spigot for DuPont test jumpers (kept below Z=-16.5 -> 1.85 mm wall under M3 inserts!)
        box(4.5, 19.6, 9.5, SADDLE_X_FRONT + 2.0, 0.0, -(DISP_DIA / 2.0) - DISP_TAB_DROP + 0.5),

        # Front Signature Accent Ring Seat (1.00 mm deep groove at X = -79.1 mm, wall = 1.35 mm!)
        cyl_x(ao_r + 2.0, 2.0, FRONT_ACC_X, 0.0, OPTIC_Z).cut(
            cyl_x(FRONT_GROOVE_R, 2.0, FRONT_ACC_X, 0.0, OPTIC_Z)
        ),
        cyl_x(FRONT_TUBE_R + 1.0, 1.2, SADDLE_X_FRONT - 7.0, 0.0, OPTIC_Z).cut(
            cyl_x(FRONT_TUBE_R - 0.55, 1.2, SADDLE_X_FRONT - 7.0, 0.0, OPTIC_Z)
        ),

        # 2x M3 Brass Heat-Set Insert Bores (Ø4.10 mm x 5.5 mm deep + entry lead-in chamfer for M3x4 / M3x5 inserts!)
        cyl_y(M3_INSERT_DIA / 2.0, 10.7, M3_SCREW_X, -19.5, M3_SCREW_Z),
        Part.makeCone(M3_INSERT_DIA / 2.0 + 0.25, M3_INSERT_DIA / 2.0, 0.55, V(M3_SCREW_X, -14.55, M3_SCREW_Z), V(0,  1, 0)),
        cyl_y(M3_INSERT_DIA / 2.0, 10.7, M3_SCREW_X,   8.8, M3_SCREW_Z),
        Part.makeCone(M3_INSERT_DIA / 2.0 + 0.25, M3_INSERT_DIA / 2.0, 0.55, V(M3_SCREW_X,  14.55, M3_SCREW_Z), V(0, -1, 0)),
    ]

    # 18 aggressive AO ring flutes
    for i in range(18):
        ang = i * (2.0 * math.pi / 18.0)
        cuts.append(cyl_x(1.05, 9.0, -70.5, (ao_r + 0.25) * math.cos(ang), (ao_r + 0.25) * math.sin(ang)))

    # 4 tactical taper scallops
    mid_r = 0.5 * (FRONT_TUBE_R + neck_r) + 1.5
    for ang_deg in (0, 90, 180, 270):
        cuts.append(cyl_x(1.45, 8.5, -53.5, mid_r * math.cos(math.radians(ang_deg)), mid_r * math.sin(math.radians(ang_deg))))

    return safe_cut(shape, cuts)


# ===========================================================================
# 3. TWO-TIER CNC TOP ELEVATION TURRET CAP (24 MIL TICKS + ZERO-STOP HEX)
#    (Snug removable press-fit: Ø15.80 mm core + 6 micro-ribs to Ø16.06 mm!)
# ===========================================================================
def build_top_turret_cap():
    cx = SADDLE_CX
    z_tip = SADDLE_TOP_Z - 0.5
    lead        = Part.makeCone(7.50, 7.90, 0.50, V(cx, 0.0, z_tip), V(0, 0, 1))
    plug        = cyl_z(7.90, 5.00, cx, 0.0, z_tip + 0.50)
    skirt       = cyl_z(10.5, 2.4, cx, 0.0, SADDLE_TOP_Z + 4.2)
    neck_step   = cyl_z(9.9,  1.2, cx, 0.0, SADDLE_TOP_Z + 6.4)
    crown_lead  = Part.makeCone(10.3, 11.4, 0.8, V(cx, 0.0, SADDLE_TOP_Z + 7.2), V(0, 0, 1))
    crown       = cyl_z(11.4, 4.8, cx, 0.0, SADDLE_TOP_Z + 8.0)
    top_bevel   = Part.makeCone(11.4, 10.0, 1.4, V(cx, 0.0, SADDLE_TOP_Z + 12.8), V(0, 0, 1))
    center_boss = cyl_z(3.6,  1.1, cx, 0.0, SADDLE_TOP_Z + 12.9)

    parts = [lead, plug, skirt, neck_step, crown_lead, crown, top_bevel, center_boss]
    # 6 gentle friction ribs (peak Ø16.06 mm in Ø16.00 mm socket -> stays put, still hand-removable for USB-C!)
    for i in range(6):
        ang = i * (2.0 * math.pi / 6.0)
        rc = 7.53   # rc + 0.50 = 8.03 mm peak (Ø16.06 mm)
        rx, ry = cx + rc * math.cos(ang), rc * math.sin(ang)
        parts.append(Part.makeCone(0.20, 0.50, 0.55, V(rx, ry, z_tip + 0.50), V(0, 0, 1)))
        parts.append(cyl_z(0.50, 4.00, rx, ry, z_tip + 1.05))
    shape = safe_fuse(parts)
    cuts = [
        cyl_z(6.2, 6.5, cx, 0.0, SADDLE_TOP_Z - 1.0),
        cyl_z(7.2, 1.6, cx, 0.0, SADDLE_TOP_Z + 13.0).cut(cyl_z(3.6, 2.0, cx, 0.0, SADDLE_TOP_Z + 12.8)),
        hex_prism_z(cx, 0.0, SADDLE_TOP_Z + 12.8, 2.0, 1.9),
    ]
    for i in range(18):
        ang = i * (2.0 * math.pi / 18.0)
        cuts.append(cyl_z(0.92, 5.2, cx + 11.65 * math.cos(ang), 11.65 * math.sin(ang), SADDLE_TOP_Z + 7.8))
    for i in range(24):
        ang = i * (2.0 * math.pi / 24.0)
        tick_h = 1.6 if (i % 4 == 0) else 1.0
        cuts.append(cyl_z(0.32, tick_h, cx + 10.55 * math.cos(ang), 10.55 * math.sin(ang), SADDLE_TOP_Z + 4.4))
    return safe_cut(shape, cuts)


# ===========================================================================
# 4. FINE-KNURLED REAR DIOPTER RING & OPTIONAL Ø34 MM LENS RETAINER
#    (Snug press-fit: Ø35.84 mm core + 6 axial crush/retention ribs to Ø36.08 mm!)
# ===========================================================================
def build_rear_lens_retainer():
    x0 = REAR_BODY_END_X - 4.8   # +69.7 mm
    # Chamfered lead-in tip + snug Ø35.84 mm plug core (was Ø35.60 mm) inside Ø36.00 mm ocular socket
    lead = cone_x(17.50, 17.92, 0.55, x0, 0.0, OPTIC_Z)
    plug = cyl_x(17.92, 4.45, x0 + 0.55, 0.0, OPTIC_Z)
    ring = cyl_x(20.2, 3.8, x0 + 4.8, 0.0, OPTIC_Z)
    lip  = cone_x(20.2, 19.0, 1.7, x0 + 8.6, 0.0, OPTIC_Z)
    parts = [lead, plug, ring, lip]
    # 6 axial friction retention micro-ribs (peak Ø36.08 mm, +0.04 mm gentle interference on 6 contact points,
    # tapered smoothly at the tip -> easy hand insertion, zero wiggle, zero supports when printed flat!)
    for i in range(6):
        ang = i * (2.0 * math.pi / 6.0)
        rc = 17.34   # rc + 0.70 = 18.04 mm peak radius (Ø36.08 mm)
        ry, rz = rc * math.cos(ang), rc * math.sin(ang)
        parts.append(cone_x(0.25, 0.70, 0.65, x0 + 0.55, ry, rz))
        parts.append(cyl_x(0.70, 3.80, x0 + 1.20, ry, rz))
    shape = safe_fuse(parts)
    cuts = [cyl_x(16.4, 13.0, x0 - 1.0, 0.0, OPTIC_Z)]
    for i in range(36):
        ang = i * (2.0 * math.pi / 36.0)
        cuts.append(cyl_x(0.55, 4.2, x0 + 4.6, 20.35 * math.cos(ang), 20.35 * math.sin(ang)))
    return safe_cut(shape, cuts)


# ===========================================================================
# 5. TRUE MIL-STD-1913 DOUBLE-WEDGE CLAMP JAW (2x M3x25 THROUGH RAIL SLOTS!)
# ===========================================================================
def build_picatinny_clamp_jaw():
    bz = PIC_BOLT_Z   # RAIL_TOP_Z - 1.45 mm (-37.25 mm)
    # Double 45° V-jaw:
    # - Lower 45° V-hook grips UNDER the +Y Picatinny rail bevel (Z = RAIL_TOP_Z - 5.3 .. RAIL_TOP_Z)
    # - Upper 45° V-hook grips OVER 01's +Y anti-lift dovetail flange (Z = RAIL_TOP_Z + 1.6 .. RAIL_TOP_Z + 5.0)
    jaw_yz = [
        ( 8.2,  RAIL_TOP_Z - 6.2), ( 8.2,  RAIL_TOP_Z - 5.3),
        (10.9,  RAIL_TOP_Z - 2.6), ( 8.3,  RAIL_TOP_Z),
        (10.30, RAIL_TOP_Z),       (12.50, RAIL_TOP_Z + 1.6),
        (10.30, RAIL_TOP_Z + 3.8), (10.30, RAIL_TOP_Z + 5.0),
        (14.5,  RAIL_TOP_Z + 5.0), (14.5,  RAIL_TOP_Z - 6.2),
    ]
    jaw = extrude_yz(jaw_yz, BASE_LEN, BASE_X_FRONT)
    # Matching 1.2 mm 45° vertical corner chamfers on front & rear of movable jaw 05 (100% mirror of 01!)
    def cb_z(xc, yc, sx, sy, csz, z0, h):
        p1 = V(xc + sx * 0.5, yc + sy * 0.5, z0)
        p2 = V(xc - sx * csz, yc + sy * 0.5, z0)
        p3 = V(xc + sx * 0.5, yc - sy * csz, z0)
        return Part.Face(Part.makePolygon([p1, p2, p3, p1])).extrude(V(0, 0, h))
    jaw = safe_cut(jaw, [
        cb_z(BASE_X_FRONT, 14.5, -1, 1, 1.2, RAIL_TOP_Z - 6.5, 13.0),
        cb_z(BASE_X_REAR,  14.5,  1, 1, 1.2, RAIL_TOP_Z - 6.5, 13.0),
    ])
    boss_f     = cyl_y(4.10, 2.30, BOLT_F_X, 13.50, bz)
    boss_f_bev = Part.makeCone(4.10, 3.70, 0.55, V(BOLT_F_X, 15.80, bz), V(0, 1, 0))
    boss_r     = cyl_y(4.10, 2.30, BOLT_R_X, 13.50, bz)
    boss_r_bev = Part.makeCone(4.10, 3.70, 0.55, V(BOLT_R_X, 15.80, bz), V(0, 1, 0))

    shape = safe_fuse([jaw, boss_f, boss_f_bev, boss_r, boss_r_bev])
    cuts = [
        # M3x25 through-holes (Ø3.4 mm) + recessed DIN 912 M3 head counterbores (floor at Y=+11.4 -> M3x25 fits flush!)
        cyl_y(1.70, 22.0, BOLT_F_X,  6.0, bz),
        cyl_y(3.05,  6.0, BOLT_F_X, 11.4, bz),
        cyl_y(1.70, 22.0, BOLT_R_X,  6.0, bz),
        cyl_y(3.05,  6.0, BOLT_R_X, 11.4, bz),
        extrude_xz([(-8.5, bz - 1.4), (8.5, bz - 1.4), (9.8, bz),
                    (8.5, bz + 1.4), (-8.5, bz + 1.4), (-9.8, bz)], 1.6, 14.2),
    ]
    return safe_cut(shape, cuts)


# ===========================================================================
# 6. COMPACT PRINTABLE TEST PICATINNY RAIL DOCK (60 mm — 6 CM TEST RAIL!)
# ===========================================================================
def build_test_rail_dock():
    z_top = RAIL_TOP_Z
    pts_yz = [
        (-8.0, z_top - 10.5), (-8.0, z_top - 5.3), (-10.6, z_top - 2.6),
        (-7.8, z_top),        ( 7.8, z_top),       ( 10.6, z_top - 2.6),
        ( 8.0, z_top - 5.3),  ( 8.0, z_top - 10.5),
    ]
    rail = extrude_yz(pts_yz, 60.0, -30.0)
    cuts = [box(5.25, 24.0, 3.2, sx - 2.625, 0.0, z_top - 3.0)
            for sx in (BOLT_F_X - 10.0, BOLT_F_X, BOLT_R_X, BOLT_R_X + 10.0)]
    cuts.append(make_magnetic_pocket(BASE_CX, z_top, facing_down=False))
    return safe_cut(rail, cuts)


# ===========================================================================
# 7 & 8. TWO-TIER CNC TACTICAL SIDE TURRETS (24 MIL TICKS ON RIGHT!)
#        (Firm press-fit: Ø11.04 mm core + 6 crush ribs to Ø11.32 mm in Ø11.20 mm socket,
#         plug stops at Y = ±19.45 mm -> +0.15 mm CLEAR of Ø38.6 chamber & +0.50 mm CLEAR of spacer 09!)
# ===========================================================================
def build_turret_left_dial():
    y0    = SADDLE_HALF_W + 1.45  # +23.05 mm (0.05 mm clean gap off billet collar!)
    y_tip = CHAMBER_R + 0.15      # +19.45 mm (3.60 mm solid engagement, ZERO protrusion into chamber!)
    lead_tip = Part.makeCone(5.10, 5.52, 0.45, V(SADDLE_CX, y_tip, OPTIC_Z), V(0, 1, 0))
    plug     = cyl_y(5.52, (y0 - y_tip) - 0.45 + 0.2, SADDLE_CX, y_tip + 0.45, OPTIC_Z)
    skirt    = cyl_y(10.0, 1.6, SADDLE_CX, y0, OPTIC_Z)
    lead     = Part.makeCone(10.0, 11.4, 0.8, V(SADDLE_CX, y0 + 1.55, OPTIC_Z), V(0, 1, 0))
    cap      = cyl_y(11.4, 4.6, SADDLE_CX, y0 + 2.35, OPTIC_Z)
    bev      = Part.makeCone(11.4, 10.0, 1.2, V(SADDLE_CX, y0 + 6.95, OPTIC_Z), V(0, 1, 0))
    parts = [lead_tip, plug, skirt, lead, cap, bev]
    # 6 firm axial retention crush-ribs (peak Ø11.32 mm in Ø11.20 mm socket -> locked tight!)
    rib_len = (y0 - y_tip) - 0.90
    for i in range(6):
        ang = i * (2.0 * math.pi / 6.0)
        rc = 5.21   # rc + 0.45 = 5.66 mm peak (Ø11.32 mm)
        rx, rz = SADDLE_CX + rc * math.cos(ang), OPTIC_Z + rc * math.sin(ang)
        parts.append(Part.makeCone(0.18, 0.45, 0.45, V(rx, y_tip + 0.45, rz), V(0, 1, 0)))
        parts.append(cyl_y(0.45, rib_len, rx, y_tip + 0.90, rz))
    shape = safe_fuse(parts)
    cuts = [
        cyl_y(8.4, 1.2, SADDLE_CX, y0 + 7.25, OPTIC_Z),
        Part.makeBox(2.2, 2.4, 14.5, V(SADDLE_CX - 1.1, y0 + 6.15, -7.25)),
    ]
    for i in range(18):
        ang = i * (2.0 * math.pi / 18.0)
        cuts.append(cyl_y(0.90, 5.0, SADDLE_CX + 11.65 * math.cos(ang), y0 + 2.15, 11.65 * math.sin(ang)))
    return safe_cut(shape, cuts)

def build_turret_right_windage():
    y0    = -SADDLE_HALF_W - 1.45 # -23.05 mm (0.05 mm clean gap off billet collar!)
    y_tip = -CHAMBER_R - 0.15     # -19.45 mm (3.60 mm solid engagement, ZERO protrusion into chamber!)
    lead_tip = Part.makeCone(5.10, 5.52, 0.45, V(SADDLE_CX, y_tip, OPTIC_Z), V(0, -1, 0))
    plug     = cyl_y(5.52, (abs(y0) - abs(y_tip)) - 0.45 + 0.2, SADDLE_CX, y0 - 0.2, OPTIC_Z)
    skirt    = cyl_y(9.6,  1.6, SADDLE_CX, y0 - 1.6, OPTIC_Z)
    lead     = Part.makeCone(10.8, 9.6, 0.8, V(SADDLE_CX, y0 - 2.35, OPTIC_Z), V(0, 1, 0))
    cap      = cyl_y(10.8, 4.6, SADDLE_CX, y0 - 6.95, OPTIC_Z)
    bev      = Part.makeCone(9.5, 10.8, 1.2, V(SADDLE_CX, y0 - 8.15, OPTIC_Z), V(0, 1, 0))
    boss     = cyl_y(3.5,  1.1, SADDLE_CX, y0 - 8.05, OPTIC_Z)
    parts = [lead_tip, plug, skirt, lead, cap, bev, boss]
    # 6 firm axial retention crush-ribs (peak Ø11.32 mm in Ø11.20 mm socket -> locked tight!)
    rib_len = (abs(y0) - abs(y_tip)) - 0.90
    for i in range(6):
        ang = i * (2.0 * math.pi / 6.0)
        rc = 5.21   # rc + 0.45 = 5.66 mm peak (Ø11.32 mm)
        rx, rz = SADDLE_CX + rc * math.cos(ang), OPTIC_Z + rc * math.sin(ang)
        parts.append(Part.makeCone(0.18, 0.45, 0.45, V(rx, y_tip - 0.45, rz), V(0, -1, 0)))
        parts.append(cyl_y(0.45, rib_len, rx, y0, rz))
    shape = safe_fuse(parts)
    cuts = [
        cyl_y(6.8, 1.6, SADDLE_CX, y0 - 8.55, OPTIC_Z).cut(cyl_y(3.5, 2.0, SADDLE_CX, y0 - 8.75, OPTIC_Z)),
        hex_prism_y(SADDLE_CX, y0 - 8.55, OPTIC_Z, 2.0, 1.8),
    ]
    for i in range(18):
        ang = i * (2.0 * math.pi / 18.0)
        cuts.append(cyl_y(0.86, 5.0, SADDLE_CX + 11.05 * math.cos(ang), y0 - 7.15, 11.05 * math.sin(ang)))
    for i in range(24):
        ang = i * (2.0 * math.pi / 24.0)
        tick_l = 1.4 if (i % 4 == 0) else 0.9
        cuts.append(cyl_y(0.30, tick_l, SADDLE_CX + 9.65 * math.cos(ang), y0 - tick_l - 0.1, 9.65 * math.sin(ang)))
    return safe_cut(shape, cuts)


# ===========================================================================
# 9. MONOLITHIC GLUE-FREE ESP32-C5-ZERO CRADLE (EXACT WAVESHARE 28x18 MM!)
#    - Zero plastic near BOOT/RST buttons, RGB LED, RF module, or ANY of the 9+9 pins!
#    - Grips ONLY the 1.4 mm protruding USB-C tip (Z=+14.55..+15.70) + 0.55 mm bare PCB top corners!
#    - Anti-rotation vertical keyway rails engage 01's 23.80 mm lower slot -> dead-vertical USB-C!
# ===========================================================================
def build_internal_spacer():
    sp_start = SADDLE_X_FRONT + 6.7            # -9.8 mm (front face -> flat on bed when printed -X down!)
    sp_end   = DISP_FACE_X - DISP_THICK - 0.2  # +7.1 mm (presses gently against back outer rim of GC9A01)
    sp_len   = sp_end - sp_start               # 16.9 mm
    r_out    = CHAMBER_R - 0.35                # 18.95 mm (Ø37.9 mm)

    outer  = cyl_x(r_out, sp_len, sp_start, 0.0, OPTIC_Z)
    inner  = cyl_x(16.0,  sp_len + 2.0, sp_start - 1.0, 0.0, OPTIC_Z)
    sleeve = outer.cut(inner)

    x_pcb_f = C5_X - 1.10   # -2.60 mm (front of 2.20 mm snug PCB groove)
    x_pcb_r = C5_X + 1.10   # -0.40 mm (rear of 2.20 mm snug PCB groove for 1.60 mm PCB)
    x_back  = C5_X + 2.50   # +1.00 mm (rear backing plane -> 6.1 mm wide-open rear wiring bay!)

    # 1. Proven lower cradle (Z = -15.80 .. -10.20 mm -> 3.4 mm lips, 1.9 mm clear below GP5/GP6 at -8.31 mm!)
    cheek_r_low = Part.makeBox(x_back - sp_start, 9.5, 5.6, V(sp_start,   9.25, -15.8))
    cheek_l_low = Part.makeBox(x_back - sp_start, 9.5, 5.6, V(sp_start, -18.75, -15.8))
    f_r_bot = Part.makeBox(x_pcb_f - sp_start, 1.8, 3.4, V(sp_start,  8.0, -13.6))
    f_l_bot = Part.makeBox(x_pcb_f - sp_start, 1.8, 3.4, V(sp_start, -9.8, -13.6))
    r_r_bot = Part.makeBox(x_back - x_pcb_r,   2.0, 3.4, V(x_pcb_r,   7.8, -13.6))
    r_l_bot = Part.makeBox(x_back - x_pcb_r,   2.0, 3.4, V(x_pcb_r,  -9.8, -13.6))
    bot_r   = Part.makeBox(x_back - sp_start,  3.2, 2.2, V(sp_start,  6.8, -15.8))
    bot_l   = Part.makeBox(x_back - sp_start,  3.2, 2.2, V(sp_start, -10.0, -15.8))

    # 2. Minimalist top USB-C tip collar (STRICTLY Z >= +14.55 mm -> 0.15 mm ABOVE 28.00 mm PCB, zero SMD contact!)
    #    + flat central rear backing strip on the component-free back of PCB (Y = ±5.2 mm, clear of 5V/TX pads!)
    top_usb_roof = Part.makeBox(x_back - sp_start, 16.0, 4.5, V(sp_start, -8.0, 14.55))
    rear_top_pad = Part.makeBox(x_back - x_pcb_r,  10.4, 2.5, V(x_pcb_r,  -5.2, 13.00))

    cradle = safe_fuse([
        cheek_r_low, cheek_l_low,
        f_r_bot, f_l_bot, r_r_bot, r_l_bot, bot_r, bot_l,
        top_usb_roof, rear_top_pad
    ]).common(outer)

    # Anti-rotation vertical keyway rails engaging 01's existing 23.80 mm lower slot (Y = ±11.90 mm):
    # - Outer span = 23.44 mm (0.18 mm/side smooth slip-fit -> locks ESP32-C5 dead-vertical, USB-C centered!)
    # - 18.80 mm wide open center channel + stops at Z=-19.20 -> full clearance for 7-pin header & all 10 wires!
    # - Runs flush from sp_start to sp_end -> prints 100% flat on bed with ZERO overhangs / ZERO supports!
    key_r = Part.makeBox(sp_len, 2.32, 5.2, V(sp_start,   9.40, -19.20))
    key_l = Part.makeBox(sp_len, 2.32, 5.2, V(sp_start, -11.72, -19.20))

    shape = safe_fuse([sleeve, cradle, key_r, key_l])

    cuts = [
        # 1. Top USB-C cable plug access window centered on real USB-C port (X=C5_X-2.4, 8.2x12.8 mm, Z>=+15.70 -> 0.000 mm3!)
        box(8.2, 12.8, 8.0, (C5_X - 2.4) - 4.1, 0.0, 15.70),
        # 2. Precision USB-C protruding TIP pocket ONLY (Z=+14.55..+15.70, 9.45 x 3.80 mm ahead of PCB!)
        box(4.8, 9.45, 2.2, C5_X - 4.50, 0.0, 14.40),
        # 3. PCB slot (2.20 mm thick x 18.50 mm wide, Z=-13.60..+14.65 -> grips ONLY 0.55 mm top bare PCB corners!)
        box(x_pcb_r - x_pcb_f, C5_W + 0.50, 28.25, x_pcb_f, 0.0, -13.60),
        # 4. Side relief across 5V/TX top pads (Z=+11.65..+13.85) so ALL 9+9 pads stay 100% uncovered!
        box(sp_len + 2.0, 19.6, 2.2, sp_start - 1.0, 0.0, 11.65),
        # 5. Open bottom cable passage (18.8 mm wide between anti-rotation key rails, 13.6 mm between bottom stops)
        box(sp_len + 2.0, 18.8, 10.0, sp_start - 1.0, 0.0, -25.8),
        box(sp_len + 2.0, 13.6,  8.0, sp_start - 1.0, 0.0, -17.0),
    ]
    return safe_cut(shape, cuts)


# ===========================================================================
# 10 & 11. ELASTIC SPRING-FIT SNAP-IN SIGNATURE ACCENT RINGS (-0.60 mm ID!)
# ===========================================================================
def build_accent_ring_front():
    """
    Front groove floor = R 17.00 mm (Ø34.00 mm), outer rim = R 18.00 mm (Ø36.00 mm).
    Unloaded ring ID = 2*(17.00 - 0.30) = Ø33.40 mm (-0.60 mm elastic preload!),
    wall thickness = 1.05 mm -> when snapped into groove, expands to R_out = 18.05 mm (flush!).
    """
    x0 = FRONT_ACC_X + 0.125
    r_in  = FRONT_GROOVE_R - RING_PRELOAD_R   # 16.70 mm (Ø33.40 mm)
    r_out = r_in + 1.05                       # 17.75 mm unloaded -> 18.05 mm mounted!
    ring = cyl_x(r_out, 1.75, x0, 0.0, OPTIC_Z).cut(cyl_x(r_in, 2.5, x0 - 0.4, 0.0, OPTIC_Z))
    split = box(3.0, RING_SPLIT_GAP, 5.0, x0 - 0.5, 0.0, -r_out - 1.0)
    return ring.cut(split)

def build_accent_ring_rear():
    """
    Rear groove floor = R 19.20 mm (Ø38.40 mm), outer rim = R 20.30 mm (Ø40.60 mm).
    Unloaded ring ID = 2*(19.20 - 0.30) = Ø37.80 mm (-0.60 mm elastic preload!),
    wall thickness = 1.15 mm -> when snapped into groove, expands to R_out = 20.35 mm (flush!).
    """
    x0 = REAR_ACC_X + 0.125
    r_in  = REAR_GROOVE_R - RING_PRELOAD_R    # 18.90 mm (Ø37.80 mm)
    r_out = r_in + 1.15                       # 20.05 mm unloaded -> 20.35 mm mounted!
    ring = cyl_x(r_out, 1.75, x0, 0.0, OPTIC_Z).cut(cyl_x(r_in, 2.5, x0 - 0.4, 0.0, OPTIC_Z))
    split = box(3.0, RING_SPLIT_GAP, 5.0, x0 - 0.5, 0.0, -r_out - 1.0)
    return ring.cut(split)


# ===========================================================================
# 12. BAYONET DROP-AND-SLIDE MAGNETIC CONNECTOR LOCK (ZERO GLUE, ZERO SUPPORTS!)
# ===========================================================================
def build_mag_connector_lock():
    """
    100% flat-bottom bayonet retainer (prints flat in ~2 min, 0.00 mm2 overhangs!):
    - Drop vertically into the 4 entry notches at dx = -2.5 mm (all 4 wires pass up through center 12.8 x 4.8 mm window)
    - Slide backward +2.5 mm to lock all 4 side tabs solidly under 2.25 mm-thick roofs of 01_Scope_Main_Body!
    - Prevents the 4-pin magnetic connector from EVER lifting upward against pogo-pin spring force!
    """
    plate    = box(18.8,  7.8, 1.80, -9.0, 0.0, -31.70)  # Z = -31.70 .. -29.90 (0.10 mm above connector top!)
    tab_f    = box( 2.4, 10.8, 1.80, -5.9, 0.0, -31.70)  # front left+right bayonet tabs (Y = ±5.4)
    tab_r    = box( 2.4, 10.8, 1.80,  3.3, 0.0, -31.70)  # rear left+right bayonet tabs (Y = ±5.4)
    push_lip = box( 1.4,  7.8, 1.30, -9.0, 0.0, -29.90)  # fingertip / screwdriver push tab (top Z = -28.6)
    shape = safe_fuse([plate, tab_f, tab_r, push_lip])
    center_win = box(12.8, 4.8, 6.0, -6.4, 0.0, -33.0)
    return shape.cut(center_win)


# ===========================================================================
# 99. REFERENCE ELECTRONICS DUMMIES (REAL 7-PIN HEADER + SS12D00G3 SWITCH)
# ===========================================================================
def build_dummy_gc9a01():
    pcb_back_x = DISP_FACE_X - DISP_THICK   # +7.3 mm
    pcb_circle = cyl_x(DISP_DIA / 2.0, DISP_THICK, pcb_back_x, 0.0, OPTIC_Z)
    pcb_tab    = box(1.6, DISP_TAB_W, DISP_TAB_DROP + 4.0, pcb_back_x, 0.0, -(DISP_DIA / 2.0) - DISP_TAB_DROP)
    hdr_z      = -(DISP_DIA / 2.0) - DISP_TAB_DROP + 2.0
    hdr_shroud = box(HDR_SHROUD_L, HDR_WIDTH, HDR_SHROUD_H, pcb_back_x - HDR_SHROUD_L, 0.0, hdr_z - HDR_SHROUD_H / 2.0)
    pins = [
        box(HDR_PIN_L, 0.64, 0.64, pcb_back_x - HDR_SHROUD_L - HDR_PIN_L, (k - 3) * 2.54, hdr_z - 0.32)
        for k in range(7)
    ]
    return safe_fuse([pcb_circle, pcb_tab, hdr_shroud] + pins)

def build_dummy_esp32_c5():
    # Exact Waveshare ESP32-C5-Zero (official drawing: 28.00x18.00 mm PCB, 8.96 mm USB-C protruding +1.4 mm,
    # BOOT/RST buttons beside USB-C, 12x12 RF shield, IPEX-1 & ceramic 5 GHz antenna at bottom!)
    z0 = -13.60
    z_top = z0 + C5_H  # +14.40 mm
    pcb  = box(1.6, C5_W, C5_H, C5_X - 0.8, 0.0, z0)
    usbc = box(3.2, 8.96, 7.30, C5_X - 0.8 - 3.2, 0.0, z_top - 5.90)  # Z=+8.50..+15.80 mm
    mod  = box(2.4, 12.0, 12.0, C5_X - 0.8 - 2.4, 0.0, z_top - 19.5)
    b_l  = box(1.6,  2.0,  2.8, C5_X - 0.8 - 1.6, -5.85, z_top - 3.00)
    b_r  = box(1.6,  2.0,  2.8, C5_X - 0.8 - 1.6,  5.85, z_top - 3.00)
    ipex = box(1.3,  2.6,  2.6, C5_X - 0.8 - 1.3, -4.0, z0 + 0.8)
    ant  = box(1.4,  3.2,  1.6, C5_X - 0.8 - 1.4,  3.2, z0 + 0.6)
    return safe_fuse([pcb, usbc, mod, b_l, b_r, ipex, ant])

def build_dummy_mag_connector():
    body   = make_stadium_z(BASE_CX, 0.0, MAG_BODY_L, MAG_W, RAIL_TOP_Z, MAG_BODY_H)
    flange = make_stadium_z(BASE_CX, 0.0, MAG_FLANGE_L, MAG_W, RAIL_TOP_Z + MAG_FLANGE_OFF, MAG_FLANGE_H)
    return safe_fuse([body, flange])

def build_dummy_power_switch():
    x0 = BASE_X_FRONT + 1.35
    body = box(SW_BODY_X, SW_BODY_Y, SW_BODY_Z, x0, 0.0, SW_CENTER_Z - SW_BODY_Z / 2.0)
    knob = box(SW_KNOB_L, 2.0, 2.0, x0 - SW_KNOB_L, -1.0, SW_CENTER_Z - 1.0)
    pins = [
        box(SW_PIN_X, 0.6, 0.4, x0 + SW_BODY_X, (k - 1) * 2.54, SW_CENTER_Z - 0.2)
        for k in range(3)
    ]
    return safe_fuse([body, knob] + pins)


def main():
    out_dir = os.path.dirname(os.path.abspath(__file__))
    out_fcstd = os.path.join(out_dir, "OpenFIRE_Prism_Scope_v7_PrintReady.FCStd")
    stl_dir = os.path.join(out_dir, "prism_scope_v7_stls")
    os.makedirs(stl_dir, exist_ok=True)

    doc = App.newDocument("OpenFIRE_Prism_Scope_v7_PrintReady")
    grp_print = doc.addObject("App::DocumentObjectGroup", "Printable_Parts")
    grp_ref   = doc.addObject("App::DocumentObjectGroup", "Reference_Electronics")

    printable = [
        ("01_Scope_Main_Body",          build_scope_main_body),
        ("02_Scope_Front_Bell",         build_front_bell),
        ("03_Scope_Top_Turret_Cap",     build_top_turret_cap),
        ("04_Scope_Rear_Diopter_Ring",  build_rear_lens_retainer),
        ("05_Picatinny_Clamp_Jaw",      build_picatinny_clamp_jaw),
        ("06_Picatinny_Rail_Test",      build_test_rail_dock),
        ("07_Turret_Left_Dial",         build_turret_left_dial),
        ("08_Turret_Right_Windage",     build_turret_right_windage),
        ("09_Internal_Spacer_Lock",     build_internal_spacer),
        ("10_Accent_Ring_Front",        build_accent_ring_front),
        ("11_Accent_Ring_Rear",         build_accent_ring_rear),
        ("12_Mag_Connector_Lock",       build_mag_connector_lock),
    ]
    refs = [
        ("REF_GC9A01_Display",          build_dummy_gc9a01),
        ("REF_ESP32_C5_Zero",           build_dummy_esp32_c5),
        ("REF_Magnetic_4Pin_Pogo",      build_dummy_mag_connector),
        ("REF_Power_Switch_SS12D00G3",  build_dummy_power_switch),
    ]

    print("=== Building OpenFIRE Prism Scope v7 Final (LPVO Sleek + Sniper Ocular + Elastic Rings) ===")
    all_ok = True
    cut_box = Part.makeBox(300, 120, 160, V(-140, -120, -70))

    for name, fn in printable:
        sh = fn()
        obj = doc.addObject("Part::Feature", name)
        obj.Label = name
        obj.Shape = sh
        grp_print.addObject(obj)
        bb = sh.BoundBox
        ok = (len(sh.Solids) == 1 and sh.isValid())
        all_ok = all_ok and ok
        print(f"  [PRINT] {name:28s} | {bb.XLength:5.1f} x {bb.YLength:5.1f} x {bb.ZLength:5.1f} mm | solids={len(sh.Solids)} | valid={sh.isValid()}")
        mesh = MeshPart.meshFromShape(Shape=sh, LinearDeflection=0.04, AngularDeflection=0.20, Relative=False)
        mesh.write(os.path.join(stl_dir, f"{name}.stl"))

        # Export Y>=0 cutaway half for internal inspection renders
        cut_sh = sh.cut(cut_box)
        if cut_sh.Volume > 1e-3:
            cmesh = MeshPart.meshFromShape(Shape=cut_sh, LinearDeflection=0.05, AngularDeflection=0.22, Relative=False)
            cmesh.write(os.path.join(stl_dir, f"CUT_{name}.stl"))

    for name, fn in refs:
        sh = fn()
        obj = doc.addObject("Part::Feature", name)
        obj.Label = name
        obj.Shape = sh
        grp_ref.addObject(obj)
        ok = (len(sh.Solids) == 1 and sh.isValid())
        all_ok = all_ok and ok
        print(f"  [REF]   {name:28s} | solids={len(sh.Solids)} | valid={sh.isValid()}")
        mesh = MeshPart.meshFromShape(Shape=sh, LinearDeflection=0.05, AngularDeflection=0.22, Relative=False)
        mesh.write(os.path.join(stl_dir, f"{name}.stl"))

    doc.recompute()
    doc.saveAs(out_fcstd)
    print(f"Saved: {out_fcstd} (all_ok={all_ok})")
    if not all_ok:
        raise RuntimeError("Geometry validation failed on one or more v7 parts!")


if __name__ in ("__main__", "build_prism_scope_v7"):
    main()
