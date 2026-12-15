# -*- coding: utf-8 -*-
r"""
OpenFIRE Prism Scope v6 (Final Collector's Pro CNC Edition — Real Header Ready) — FreeCAD 26.3
==============================================================================================
Final approved configuration (11 printable parts, all solids=1, valid=True):
1. Real-scope balanced proportions (163.5 mm total length; turret-center ratio 83.5:80 = 1.04:1)
   with true diameter hierarchy: Front Objective Ø45.2 mm AO Ring > Rear Ocular Ø40.6 mm.
2. CNC-chamfered 100% symmetric central turret saddle (33.0 mm x 43.2 mm) with continuous
   1.8 mm 45° front/rear perimeter chamfers, chamfered billet collars on all 3 turrets,
   vertical cheek flutes, top index notch, and triple 45° CNC tech cooling slots on both
   upper diagonal shoulders.
3. Two-tier CNC Tactical Turrets: stepped graduated indicator skirt (24 MIL/MOA micro-ticks
   on Top & Right!) + 18-flute crown + recessed zero-stop center dish with hexagonal Allen
   socket on Top (USB-C) & Right Windage, and sculpted beveled coin-slot dial on Left.
4. Ultra-short 39.0 mm MIL-STD-1913 coaxial Picatinny base (exact 30.0 mm 3-slot pitch
   wrapping the 20 mm 4-pin magnetic pogo-pin connector) with two-step 45° Spuhr-style
   architectural CNC pedestal windows and tactical Clamp Jaw with concentric M4 bolt bosses.
5. True slender real-scope tubes on BOTH sides + Twin Snap-In Signature Accent Rings:
   - Front (Spec-Ops Tactical AO, hollow): Ø30.0 mm main tube -> 4-scallop flare -> aggressive
     18-flute Adjustable Objective (AO) ring (Ø45.2 mm) -> hooded front rim (Ø42.4 mm) with
     multi-step inner optical bezel rings, support-free conical light-blocker, flush radial
     M3 spigot lock, integrated front tab-slot plug, and snap-in ring (`10_Accent_Ring_Front.stl`).
   - Rear (Tactical Sniper): Ø34.4 mm rear tube -> 24-flute zoom ring with knurled round
     Nightforce-PTL style 45° self-supporting Throw Lever -> sleek stepped Ø40.6 mm eyepiece
     with snap-in ring (`11_Accent_Ring_Rear.stl`) -> 36-flute fast-focus diopter ring with
     optional standard Ø34.0 mm aesthetic glass lens seat and 4 internal anti-glare baffles.
6. REAL-HARDWARE-VERIFIED INTERNAL ELECTRONICS BAY:
   - Full Ø38.6 mm slide-in front chamber + continuous 23.8 mm bottom tab & 7-pin header bay
     extending all the way forward (17+ mm clear depth behind the GC9A01 PCB!) so a real
     GC9A01 display WITH ITS FACTORY-SOLDERED 7-PIN STRAIGHT HEADER (8.54 mm projection)
     slides straight in from the front — plenty of room for both direct wire soldering onto
     the pins AND female DuPont jumper prototyping!
   - Dedicated 6-axis locked SS12D00G3 / G4 micro slide power switch bay on the front face
     of the Picatinny pedestal (`01_Scope_Main_Body`, X = -19.5 mm, Z = -31.0 mm): rear
     plastic back-stop shoulders + top lock-down foot on `02_Scope_Front_Bell` hold the
     switch mechanically without glue, while its 3 solder pins clear the top of the magnetic
     connector completely with >12 mm open soldering space!
   - ESP32-C5-Zero sits 9.5 mm above the 7-pin header inside the monolithic glue-free spacer
     (`09_Internal_Spacer_Lock`, solids=1) with top USB-C access and vertical wire duct down
     to the 4-pin magnetic pogo-pin connector.

Run with FreeCAD 26.3:
  "C:\Program Files\FreeCAD 26.3\bin\FreeCADCmd.exe" build_prism_scope_v6.py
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
M3_THREAD_DIA  = 2.75   # 2.75 mm self-tapping PLA/PETG (set to 4.20 for M3 brass heat-set inserts)

DISP_DIA        = 38.0
DISP_ACTIVE_DIA = 32.4
DISP_THICK      = 3.2
DISP_TAB_W      = 23.0
DISP_TAB_DROP   = 7.5
DISP_FACE_X     = 10.5
# Real factory-soldered 7-pin 2.54 mm male header protruding straight out the back (-X) of GC9A01!
HDR_WIDTH       = 17.8
HDR_SHROUD_H    =  2.54
HDR_SHROUD_L    =  2.54
HDR_PIN_L       =  6.00  # Total projection behind PCB = 8.54 mm!

C5_W            = 18.0
C5_H            = 28.0
C5_THICK        = 5.2
C5_X            = -0.3

MAG_BODY_L      = 17.54
MAG_FLANGE_L    = 19.54
MAG_W           = 4.00
MAG_BODY_H      = 4.00
MAG_FLANGE_H    = 1.00
MAG_FLANGE_OFF  = 2.00

# SS12D00G3 / G4 Micro Slide Power Switch (0.5 A @ 50 V DC)
SW_BODY_Y       =  8.60  # Sliding axis length (along Y)
SW_BODY_Z       =  4.50  # Height (along Z)
SW_BODY_X       =  3.80  # Depth (along X)
SW_PIN_X        =  3.50  # Solder legs projecting backward (+X)
SW_KNOB_L       =  3.50  # G3 (3 mm) / G4 (4 mm) actuator knob
SW_CENTER_Z     = -31.2  # Pins sit cleanly ABOVE magnetic connector top (-31.8 mm)!

OPTIC_Z         = 0.0
RAIL_TOP_Z      = -35.8

# 100% Symmetric CNC-Chamfered Central Saddle (33.0 mm x 43.2 mm — clean wall around Ø38.6 mm chamber!)
SADDLE_CX       =  0.0
SADDLE_X_FRONT  = -16.5
SADDLE_X_REAR   =  16.5
SADDLE_LEN      = SADDLE_X_REAR - SADDLE_X_FRONT   # 33.0 mm
SADDLE_HALF_W   =  21.6                            # 43.2 mm width (2.3 mm solid wall around Ø38.6 mm chamber)
SADDLE_TOP_Z    =  22.0
SADDLE_CHAMF    =  1.8                             # Crisp 45° front/rear perimeter CNC chamfer

# 100% Coaxial Ultra-Short MIL-STD-1913 Picatinny Base (39.0 mm, exact 3-slot pitch!)
BASE_CX         =  0.0
BASE_X_FRONT    = -19.5
BASE_X_REAR     =  19.5
BASE_LEN        = BASE_X_REAR - BASE_X_FRONT       # 39.0 mm
BOLT_F_X        = -15.0                            # Front M4 clamp bolt + recoil lug
BOLT_R_X        =  15.0                            # Rear M4 clamp bolt (30.0 mm = 3 slots)
STEM_HALF_W     =  15.6                            # 31.2 mm pedestal (keeps 2.1 mm solid wall outside 23.8 mm header bay & Spuhr pockets!)

# Balanced Real-Scope Proportions (83.5 mm Front vs 80.0 mm Rear = 1.04:1 -> 163.5 mm total!)
FRONT_TIP_X     = -83.5
REAR_BODY_END_X =  74.5   # +5.5 mm diopter lip -> +80.0 mm
FRONT_TUBE_R    =  15.0   # True Ø30.0 mm front scope main tube
FRONT_BELL_R    =  21.8   # Spec-Ops AO front bell (AO ring Ø45.2 mm, front rim Ø42.4 mm)
REAR_TUBE_R     =  17.2   # Slim Ø34.4 mm tactical rear main tube
LENS_DIA        =  34.0   # Standard Ø34.0 mm optional aesthetic glass lens (bore = 34.35 mm)

CHAMBER_R       = (DISP_DIA + TOL * 2.4) / 2.0     # 19.30 mm (Ø38.6 mm full slide-in chamber!)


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
        body_cut = make_stadium_z(cx, 0.0, bl, w, z_mating_face - 0.5, MAG_BODY_H + 1.0)
        flange_cut = make_stadium_z(cx, 0.0, fl, w, z_mating_face + MAG_FLANGE_OFF, MAG_BODY_H + 2.0)
        wire_cut = box(14.0, 7.5, 22.0, cx - 7.0, 0.0, z_mating_face + MAG_BODY_H)
    else:
        body_cut = make_stadium_z(cx, 0.0, bl, w, z_mating_face - MAG_BODY_H - 0.5, MAG_BODY_H + 1.0)
        flange_cut = make_stadium_z(cx, 0.0, fl, w, z_mating_face - MAG_BODY_H - 2.0, MAG_BODY_H - MAG_FLANGE_OFF + 2.0)
        wire_cut = box(12.0, 5.5, 10.0, cx - 6.0, 0.0, z_mating_face - MAG_BODY_H - 9.0)
    return safe_fuse([body_cut, flange_cut, wire_cut])


# ===========================================================================
# 1. CNC-CHAMFERED MONOBLOCK BODY + FULL SLIDE-IN REAL-HEADER ELECTRONICS BAY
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
    turret_top_boss     = cyl_z(10.2, 4.0, SADDLE_CX, 0.0, SADDLE_TOP_Z + 1.2)
    turret_left_collar  = Part.makeCone(11.6, 10.0, 1.6, V(SADDLE_CX, SADDLE_HALF_W - 0.2, OPTIC_Z), V(0,  1, 0))
    turret_right_collar = Part.makeCone(11.6, 10.0, 1.6, V(SADDLE_CX, -SADDLE_HALF_W + 0.2, OPTIC_Z), V(0, -1, 0))

    # Slim Ø34.4 mm Real-Scope Rear Main Tube + Sleek Tactical Sniper Eyepiece
    rear_collar = cone_x(18.6, REAR_TUBE_R, 2.2, SADDLE_X_REAR - 0.2, 0.0, OPTIC_Z)
    rear_tube   = cyl_x(REAR_TUBE_R, 19.0, SADDLE_X_REAR + 1.5, 0.0, OPTIC_Z)

    zr_x, zr_w, zr_r = 35.0, 9.5, 20.7
    z_lead     = cone_x(REAR_TUBE_R, zr_r, 3.2, zr_x - 3.2, 0.0, OPTIC_Z)
    z_ring     = cyl_x(zr_r, zr_w, zr_x, 0.0, OPTIC_Z)
    z_step     = cone_x(zr_r, 19.7, 1.5, zr_x + zr_w, 0.0, OPTIC_Z)
    eye_neck   = cyl_x(19.7, 4.0, zr_x + zr_w + 1.2, 0.0, OPTIC_Z)
    eye_flare  = cone_x(19.7, 20.3, 4.5, zr_x + zr_w + 4.8, 0.0, OPTIC_Z)
    eye_body   = cyl_x(20.3, (REAR_BODY_END_X - 1.5) - (zr_x + zr_w + 9.0), zr_x + zr_w + 9.0, 0.0, OPTIC_Z)
    eye_bevel  = cone_x(20.3, 19.2, 1.5, REAR_BODY_END_X - 1.5, 0.0, OPTIC_Z)

    # Knurled Round Nightforce-PTL Style 45° Self-Supporting Throw Lever Peg
    tl_ang_deg = 40.0
    tl_ang = math.radians(90.0 - tl_ang_deg)
    tl_x = zr_x + 4.8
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

    # Coaxial Symmetric 39 mm Picatinny Stem (31.2 mm wide -> 2.1 mm solid wall outside header bay & Spuhr pockets!)
    # Front nose sits at Z = -28.2 mm so the GC9A01 + 7.5 mm tab slides STRAIGHT IN horizontally from X = -16.5!
    stem_xz = [
        (SADDLE_X_FRONT + 0.2, -14.0),
        (SADDLE_X_REAR  + 2.2, -17.5),
        (BASE_X_REAR,          RAIL_TOP_Z),
        (BASE_X_FRONT,         RAIL_TOP_Z),
        (BASE_X_FRONT,         -27.6),
        (SADDLE_X_FRONT + 0.2, -27.4),
    ]
    stem = extrude_xz(stem_xz, STEM_HALF_W * 2.0, 0.0)

    # Clean 45° lower bevel transitioning 31.2 mm stem neatly onto 29.0 mm Picatinny jaw edges
    stem_side_chamf = [
        extrude_yz([( 14.5, RAIL_TOP_Z - 0.5), ( 16.5, RAIL_TOP_Z - 0.5), ( 16.5, RAIL_TOP_Z + 2.0)], BASE_LEN + 2.0, BASE_X_FRONT - 1.0),
        extrude_yz([(-14.5, RAIL_TOP_Z - 0.5), (-16.5, RAIL_TOP_Z - 0.5), (-16.5, RAIL_TOP_Z + 2.0)], BASE_LEN + 2.0, BASE_X_FRONT - 1.0),
    ]

    jaw_yz = [
        (-14.5, RAIL_TOP_Z + 1.0), (-14.5, RAIL_TOP_Z - 7.8),
        (-8.2,  RAIL_TOP_Z - 7.8), (-8.2,  RAIL_TOP_Z - 5.3),
        (-10.9, RAIL_TOP_Z - 2.6), (-8.2,  RAIL_TOP_Z),
        ( 8.2,  RAIL_TOP_Z),       ( 8.2,  RAIL_TOP_Z + 1.0),
    ]
    fixed_jaw  = extrude_yz(jaw_yz, BASE_LEN, BASE_X_FRONT)
    recoil_lug = box(4.6, 15.0, 2.6, BOLT_F_X - 2.3, 0.0, RAIL_TOP_Z - 2.6)

    shape = safe_fuse([
        saddle_block, turret_top_collar, turret_top_boss, turret_left_collar, turret_right_collar,
        rear_collar, rear_tube,
        z_lead, z_ring, z_step, eye_neck, eye_flare, eye_body, eye_bevel,
        throw_ptl,
        stem, fixed_jaw, recoil_lug
    ])

    cuts = [
        # 1. Optical Rear Viewing Tunnel (69.5 mm) + Standard Ø34.0 mm Optional Lens Seat
        cone_x(16.3, 15.3, 7.5, DISP_FACE_X - 0.5, 0.0, OPTIC_Z),
        cyl_x(15.3, 21.0, DISP_FACE_X + 6.5, 0.0, OPTIC_Z),
        cone_x(15.3, 16.6, 16.0, 36.5, 0.0, OPTIC_Z),
        cyl_x(16.6, 18.0, 52.0, 0.0, OPTIC_Z),
        cyl_x((LENS_DIA + 0.35) / 2.0, 11.0, REAR_BODY_END_X - 10.0, 0.0, OPTIC_Z),
        cyl_x(18.0, 5.2, REAR_BODY_END_X - 4.8, 0.0, OPTIC_Z),

        # 2. FULL SLIDE-IN Ø38.6 mm CHAMBER + CONTINUOUS 23.8 mm TAB & 7-PIN HEADER BAY!
        #    Allows sliding the real GC9A01 display (WITH factory-soldered 7-pin straight header
        #    & wires/DuPont jumpers!) STRAIGHT IN horizontally from X = -16.5 mm to X = +10.5 mm!
        cyl_x(CHAMBER_R, (DISP_FACE_X + 0.2) - (SADDLE_X_FRONT - 1.0), SADDLE_X_FRONT - 1.0, 0.0, OPTIC_Z),
        box((DISP_FACE_X + 0.2) - (SADDLE_X_FRONT - 1.0), DISP_TAB_W + 0.8, 13.5,
            SADDLE_X_FRONT - 1.0, 0.0, -(DISP_DIA / 2.0) - DISP_TAB_DROP - 0.9),

        # 3. ESP32-C5-Zero Guide Slot (sits 9.5 mm above the 7-pin header!) + Top USB-C Shaft
        box(C5_THICK + 1.4, C5_W + 0.6, C5_H + 1.5, C5_X - (C5_THICK + 1.4) / 2.0, 0.0, -14.2),
        cyl_z(8.0, 17.0, SADDLE_CX, 0.0, 13.0),

        # 4. 4-Pin Magnetic Pogo-Pin Connector Pocket + vertical wire duct into header bay
        make_magnetic_pocket(BASE_CX, RAIL_TOP_Z, facing_down=True),

        # 4b. SS12D00G3 / G4 Power Switch Bay (Soluzione 1 — 6-axis locked, pins clear magnetic connector!)
        # Front slider slot (1.2 mm front bezel, 5.6 x 2.6 mm aperture)
        box(2.0, 5.6, 2.6, BASE_X_FRONT - 0.3, 0.0, SW_CENTER_Z - 1.3),
        # 4-sided drop-in switch body cradle (9.1 mm wide x 4.1 mm deep, opens upward for drop-in!)
        box(SW_BODY_X + 0.3, SW_BODY_Y + 0.5, 6.4, BASE_X_FRONT + 1.2, 0.0, SW_CENTER_Z - (SW_BODY_Z + 0.4) / 2.0),
        # Narrower 6.8 mm rear solder-pin & wire channel (leaves 1.15 mm solid back-stop ledges on BOTH sides!)
        box(10.0, 6.8, 5.5, BASE_X_FRONT + 1.2 + SW_BODY_X, 0.0, SW_CENTER_Z - 1.6),

        # 5. Side Turret Sockets (centered at X = 0.0, through billet collars)
        cyl_y(5.6, 6.0, SADDLE_CX,  SADDLE_HALF_W - 4.0, OPTIC_Z),
        cyl_y(5.6, 6.0, SADDLE_CX, -SADDLE_HALF_W - 2.0, OPTIC_Z),

        # 6. Transverse M4 Clamp Bolt Bores + Hex Nut Pockets (30.0 mm exact 3-slot pitch)
        cyl_y(2.2, 34.0, BOLT_F_X, -17.0, RAIL_TOP_Z - 4.5),
        cyl_y(4.2,  4.5, BOLT_F_X, -15.0, RAIL_TOP_Z - 4.5),
        cyl_y(2.2, 34.0, BOLT_R_X, -17.0, RAIL_TOP_Z - 4.5),
        cyl_y(4.2,  4.5, BOLT_R_X, -15.0, RAIL_TOP_Z - 4.5),

        # 7. 2x Flush Radial M3 Lock Screws locking the Front Bell spigot cleanly
        cyl_y(M3_THREAD_DIA / 2.0, 12.0, SADDLE_X_FRONT + 4.0, -SADDLE_HALF_W - 0.5, -12.4),
        cyl_y(2.7,  2.2,                 SADDLE_X_FRONT + 4.0, -SADDLE_HALF_W - 0.2, -12.4),
        cyl_y(M3_THREAD_DIA / 2.0, 12.0, SADDLE_X_FRONT + 4.0,  SADDLE_HALF_W - 11.5, -12.4),
        cyl_y(2.7,  2.2,                 SADDLE_X_FRONT + 4.0,  SADDLE_HALF_W - 2.0,  -12.4),

        # 8. Two-Step Aerospace Spuhr-style 45° CNC Side Relief Windows on Pedestal
        #    (1.6 mm total depth into ±15.6 mm wall -> floor at ±14.0 mm -> 2.1 mm solid wall outside ±11.9 mm header bay!)
        extrude_xz([(-13.5, -33.2), (0.5, -33.2), (3.2, -28.6), (0.5, -24.0), (-13.5, -24.0), (-16.2, -28.6)], 1.8,  STEM_HALF_W - 0.1),
        extrude_xz([(-13.5, -33.2), (0.5, -33.2), (3.2, -28.6), (0.5, -24.0), (-13.5, -24.0), (-16.2, -28.6)], 1.8, -STEM_HALF_W + 0.1),
        extrude_xz([(-11.8, -31.4), (-1.2, -31.4), (0.8, -28.6), (-1.2, -25.8), (-11.8, -25.8), (-13.8, -28.6)], 1.6,  STEM_HALF_W - 0.8),
        extrude_xz([(-11.8, -31.4), (-1.2, -31.4), (0.8, -28.6), (-1.2, -25.8), (-11.8, -25.8), (-13.8, -28.6)], 1.6, -STEM_HALF_W + 0.8),

        # 9. Crisp CNC Cheek Accent Flutes & Top Turret Index Mark on Central Billet
        extrude_xz([(-13.2, 2.0), (-11.6, 2.0), (-11.6, 10.5), (-13.2, 10.5)], 1.6,  SADDLE_HALF_W - 0.1),
        extrude_xz([( 11.6, 2.0), ( 13.2, 2.0), ( 13.2, 10.5), ( 11.6, 10.5)], 1.6,  SADDLE_HALF_W - 0.1),
        extrude_xz([(-13.2, 2.0), (-11.6, 2.0), (-11.6, 10.5), (-13.2, 10.5)], 1.6, -SADDLE_HALF_W + 0.1),
        extrude_xz([( 11.6, 2.0), ( 13.2, 2.0), ( 13.2, 10.5), ( 11.6, 10.5)], 1.6, -SADDLE_HALF_W + 0.1),
        box(2.4, 1.3, 1.2, 11.6, 0.0, SADDLE_TOP_Z - 0.6),

        # 10. Rear Signature Accent Ring Seat (2.0 mm snap-in groove at X=61.6 mm) + tube grooves
        cyl_x(21.5, 2.0, 61.6, 0.0, OPTIC_Z).cut(cyl_x(19.3, 2.0, 61.6, 0.0, OPTIC_Z)),
        cyl_x(REAR_TUBE_R + 1.0, 1.0, SADDLE_X_REAR + 4.2, 0.0, OPTIC_Z).cut(cyl_x(REAR_TUBE_R - 0.5, 1.0, SADDLE_X_REAR + 4.2, 0.0, OPTIC_Z)),
        box(3.8, 1.3, 1.8, zr_x - 8.5, 0.0, REAR_TUBE_R - 0.8),
    ] + stem_side_chamf

    # Triple 45° CNC Tech Cooling Slots on BOTH upper diagonal shoulders of the Central Billet
    for sx in (-6.0, 0.0, 6.0):
        for side_sign in (1.0, -1.0):
            slot = Part.makeBox(2.2, 4.0, 5.2, V(sx - 1.1, -2.0, -2.6))
            slot.rotate(V(0, 0, 0), V(1, 0, 0), side_sign * 42.0)
            slot.translate(V(0.0, side_sign * 19.8, 16.4))
            cuts.append(slot)

    # 4 Internal Anti-Glare Optical Baffle Grooves inside the rear viewing tunnel
    for bx, br in ((24.0, 16.0), (33.0, 16.0), (46.0, 16.9), (57.0, 17.3)):
        cuts.append(cyl_x(br, 1.2, bx, 0.0, OPTIC_Z))

    # 24 Knurling flutes around Rear Magnification Ring (skipping knurled PTL throw lever)
    for i in range(24):
        ang = i * (2.0 * math.pi / 24.0)
        if abs(ang - tl_ang) < 0.30:
            continue
        cuts.append(cyl_x(0.82, zr_w - 1.2, zr_x + 0.6, (zr_r + 0.2) * math.cos(ang), (zr_r + 0.2) * math.sin(ang)))

    return safe_cut(shape, cuts)


# ===========================================================================
# 2. SPEC-OPS TACTICAL AO FRONT BELL + FLUSH TAB-SLOT PLUG + STEPPED OPTICS
# ===========================================================================
def build_front_bell():
    bell_r = FRONT_BELL_R   # 21.8 mm (AO ring Ø45.2 mm, front rim Ø42.4 mm)

    # Spigot matches full Ø38.6 mm slide-in chamber (Ø38.0 mm spigot = 0.3 mm radial fit clearance)
    # + flush integrated lower plug tongue that invisibly seals the GC9A01 tab-insertion slot!
    spigot       = cyl_x(CHAMBER_R - 0.30, 6.5, SADDLE_X_FRONT, 0.0, OPTIC_Z)
    tab_plug     = box(5.5, DISP_TAB_W + 0.2, 11.2, SADDLE_X_FRONT, 0.0, -(DISP_DIA / 2.0) - DISP_TAB_DROP - 0.8)
    # Integrated flush top lid + lock-down foot sealing the SS12D00G3 drop-in slot completely!
    sw_lock_foot = box(4.0, SW_BODY_Y + 0.2, 1.5, BASE_X_FRONT + 1.25, 0.0, SW_CENTER_Z + (SW_BODY_Z / 2.0) + 0.15)
    # Rear cover disc sealing the front face cleanly (45° step-down into Ø30 mm main tube!)
    collar_taper = cone_x(FRONT_TUBE_R, CHAMBER_R - 0.1, 4.2, SADDLE_X_FRONT - 4.2, 0.0, OPTIC_Z)
    main_tube    = cyl_x(FRONT_TUBE_R, 19.5, -39.5, 0.0, OPTIC_Z)

    taper1       = cone_x(19.6, FRONT_TUBE_R, 14.5, -54.0, 0.0, OPTIC_Z)
    step_neck    = cyl_x(19.6, 4.0, -58.0, 0.0, OPTIC_Z)
    ao_lead      = cone_x(bell_r + 0.8, 19.6, 2.2, -60.2, 0.0, OPTIC_Z)
    ao_ring      = cyl_x(bell_r + 0.8, 11.0, -71.2, 0.0, OPTIC_Z)
    ao_drop      = cone_x(bell_r - 0.6, bell_r + 0.8, 1.6, -72.8, 0.0, OPTIC_Z)
    front_rim    = cyl_x(bell_r - 0.6, 9.5, FRONT_TIP_X + 1.5, 0.0, OPTIC_Z)
    front_bevel  = cone_x(bell_r - 2.0, bell_r - 0.6, 1.5, FRONT_TIP_X, 0.0, OPTIC_Z)

    shape = safe_fuse([
        spigot, tab_plug, sw_lock_foot, collar_taper, main_tube, taper1, step_neck,
        ao_lead, ao_ring, ao_drop, front_rim, front_bevel
    ])
    cuts = [
        # Rear hollow bore + generous lower clearance pocket inside spigot for DuPont test jumpers!
        cyl_x(12.2, 36.5, -45.5, 0.0, OPTIC_Z),
        box(4.5, 19.6, 10.5, SADDLE_X_FRONT + 2.0, 0.0, -(DISP_DIA / 2.0) - DISP_TAB_DROP + 0.5),
        # Multi-step inner optical retaining rings + self-supporting conical light-blocker
        cone_x(17.4, 1.5, 20.5, -68.0, 0.0, OPTIC_Z),
        cyl_x(17.6, 6.0, -73.0, 0.0, OPTIC_Z),
        cyl_x(18.4, 6.0, -78.5, 0.0, OPTIC_Z),
        cyl_x(19.1, 7.5, FRONT_TIP_X - 1.5, 0.0, OPTIC_Z),
        # Front Signature Accent Ring Seat + Ø30 mm collar groove
        cyl_x(24.0, 2.0, FRONT_TIP_X + 4.4, 0.0, OPTIC_Z).cut(cyl_x(bell_r - 1.6, 2.0, FRONT_TIP_X + 4.4, 0.0, OPTIC_Z)),
        cyl_x(FRONT_TUBE_R + 1.0, 1.2, SADDLE_X_FRONT - 7.0, 0.0, OPTIC_Z).cut(cyl_x(FRONT_TUBE_R - 0.55, 1.2, SADDLE_X_FRONT - 7.0, 0.0, OPTIC_Z)),
        # 2x M3 self-tapping lock sockets in the solid spigot wall
        cyl_y(M3_THREAD_DIA / 2.0, 6.5, SADDLE_X_FRONT + 4.0, -19.5, -12.4),
        cyl_y(M3_THREAD_DIA / 2.0, 6.5, SADDLE_X_FRONT + 4.0,  13.0, -12.4),
    ]
    for i in range(18):
        ang = i * (2.0 * math.pi / 18.0)
        cuts.append(cyl_x(1.25, 9.2, -70.3, (bell_r + 1.1) * math.cos(ang), (bell_r + 1.1) * math.sin(ang)))
    for ang_deg in (0, 90, 180, 270):
        cuts.append(cyl_x(2.2, 9.0, -53.0, 18.8 * math.cos(math.radians(ang_deg)), 18.8 * math.sin(math.radians(ang_deg))))

    return safe_cut(shape, cuts)


# ===========================================================================
# 3. TWO-TIER CNC TOP ELEVATION TURRET CAP (24 MIL TICKS + ZERO-STOP HEX)
# ===========================================================================
def build_top_turret_cap():
    cx = SADDLE_CX
    plug        = cyl_z(7.75, 5.5, cx, 0.0, SADDLE_TOP_Z - 0.5)
    skirt       = cyl_z(10.5, 2.4, cx, 0.0, SADDLE_TOP_Z + 4.2)
    neck_step   = cyl_z(9.9,  1.2, cx, 0.0, SADDLE_TOP_Z + 6.4)
    crown_lead  = Part.makeCone(10.3, 11.4, 0.8, V(cx, 0.0, SADDLE_TOP_Z + 7.2), V(0, 0, 1))
    crown       = cyl_z(11.4, 4.8, cx, 0.0, SADDLE_TOP_Z + 8.0)
    top_bevel   = Part.makeCone(11.4, 10.0, 1.4, V(cx, 0.0, SADDLE_TOP_Z + 12.8), V(0, 0, 1))
    center_boss = cyl_z(3.6,  1.1, cx, 0.0, SADDLE_TOP_Z + 12.9)

    shape = safe_fuse([plug, skirt, neck_step, crown_lead, crown, top_bevel, center_boss])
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
# ===========================================================================
def build_rear_lens_retainer():
    x0 = REAR_BODY_END_X - 4.8   # +69.7 mm
    plug = cyl_x(17.8, 5.0, x0, 0.0, OPTIC_Z)
    ring = cyl_x(20.2, 3.8, x0 + 4.8, 0.0, OPTIC_Z)
    lip  = cone_x(20.2, 19.0, 1.7, x0 + 8.6, 0.0, OPTIC_Z)
    shape = safe_fuse([plug, ring, lip])
    cuts = [cyl_x(16.4, 13.0, x0 - 1.0, 0.0, OPTIC_Z)]
    for i in range(36):
        ang = i * (2.0 * math.pi / 36.0)
        cuts.append(cyl_x(0.55, 4.2, x0 + 4.6, 20.35 * math.cos(ang), 20.35 * math.sin(ang)))
    return safe_cut(shape, cuts)


# ===========================================================================
# 5. ULTRA-SHORT 39 MM TACTICAL CLAMP JAW (100% CONCENTRIC M4 BOLT BOSSES)
# ===========================================================================
def build_picatinny_clamp_jaw():
    bz = RAIL_TOP_Z - 4.5
    jaw_yz = [
        ( 8.3, RAIL_TOP_Z + 0.5), (10.9, RAIL_TOP_Z - 2.6),
        ( 8.3, RAIL_TOP_Z - 5.3), ( 8.3, RAIL_TOP_Z - 7.8),
        (14.5, RAIL_TOP_Z - 7.8), (14.5, RAIL_TOP_Z + 0.5),
    ]
    jaw = extrude_yz(jaw_yz, BASE_LEN, BASE_X_FRONT)
    boss_f     = cyl_y(4.1, 2.0, BOLT_F_X, 14.3, bz)
    boss_f_bev = Part.makeCone(4.1, 3.5, 0.8, V(BOLT_F_X, 16.3, bz), V(0, 1, 0))
    boss_r     = cyl_y(4.1, 2.0, BOLT_R_X, 14.3, bz)
    boss_r_bev = Part.makeCone(4.1, 3.5, 0.8, V(BOLT_R_X, 16.3, bz), V(0, 1, 0))

    shape = safe_fuse([jaw, boss_f, boss_f_bev, boss_r, boss_r_bev])
    cuts = [
        cyl_y(2.2, 22.0, BOLT_F_X,  6.0, bz),
        cyl_y(3.5,  5.5, BOLT_F_X, 12.2, bz),
        cyl_y(2.2, 22.0, BOLT_R_X,  6.0, bz),
        cyl_y(3.5,  5.5, BOLT_R_X, 12.2, bz),
        extrude_xz([(-8.5, bz - 1.5), (8.5, bz - 1.5), (9.8, bz),
                    (8.5, bz + 1.5), (-8.5, bz + 1.5), (-9.8, bz)], 1.6, 14.2),
    ]
    return safe_cut(shape, cuts)


# ===========================================================================
# 6. COMPACT PRINTABLE TEST PICATINNY RAIL DOCK (56 mm)
# ===========================================================================
def build_test_rail_dock():
    z_top = RAIL_TOP_Z
    pts_yz = [
        (-8.0, z_top - 10.5), (-8.0, z_top - 5.3), (-10.6, z_top - 2.6),
        (-7.8, z_top),        ( 7.8, z_top),       ( 10.6, z_top - 2.6),
        ( 8.0, z_top - 5.3),  ( 8.0, z_top - 10.5),
    ]
    rail = extrude_yz(pts_yz, 56.0, BASE_X_FRONT - 8.5)
    cuts = [box(5.25, 24.0, 3.2, sx - 2.625, 0.0, z_top - 3.0)
            for sx in (BOLT_F_X - 10.0, BOLT_F_X, BOLT_R_X, BOLT_R_X + 10.0)]
    cuts.append(make_magnetic_pocket(BASE_CX, z_top, facing_down=False))
    return safe_cut(rail, cuts)


# ===========================================================================
# 7 & 8. TWO-TIER CNC TACTICAL SIDE TURRETS (24 MIL TICKS ON RIGHT!)
# ===========================================================================
def build_turret_left_dial():
    y0 = SADDLE_HALF_W + 1.4
    plug  = cyl_y(5.35, 5.4, SADDLE_CX, SADDLE_HALF_W - 4.0, OPTIC_Z)
    skirt = cyl_y(10.0, 1.8, SADDLE_CX, y0 - 0.2, OPTIC_Z)
    lead  = Part.makeCone(10.0, 11.4, 0.8, V(SADDLE_CX, y0 + 1.6, OPTIC_Z), V(0, 1, 0))
    cap   = cyl_y(11.4, 4.6, SADDLE_CX, y0 + 2.4, OPTIC_Z)
    bev   = Part.makeCone(11.4, 10.0, 1.2, V(SADDLE_CX, y0 + 7.0, OPTIC_Z), V(0, 1, 0))
    shape = safe_fuse([plug, skirt, lead, cap, bev])
    cuts = [
        cyl_y(8.4, 1.2, SADDLE_CX, y0 + 7.3, OPTIC_Z),
        Part.makeBox(2.2, 2.4, 14.5, V(SADDLE_CX - 1.1, y0 + 6.2, -7.25)),
    ]
    for i in range(18):
        ang = i * (2.0 * math.pi / 18.0)
        cuts.append(cyl_y(0.90, 5.0, SADDLE_CX + 11.65 * math.cos(ang), y0 + 2.2, 11.65 * math.sin(ang)))
    return safe_cut(shape, cuts)

def build_turret_right_windage():
    y0 = -SADDLE_HALF_W - 1.4
    plug  = cyl_y(5.35, 5.4, SADDLE_CX, -SADDLE_HALF_W - 1.4, OPTIC_Z)
    skirt = cyl_y(9.6,  1.8, SADDLE_CX, y0 - 1.6, OPTIC_Z)
    lead  = Part.makeCone(10.8, 9.6, 0.8, V(SADDLE_CX, y0 - 2.4, OPTIC_Z), V(0, 1, 0))
    cap   = cyl_y(10.8, 4.6, SADDLE_CX, y0 - 7.0, OPTIC_Z)
    bev   = Part.makeCone(9.5, 10.8, 1.2, V(SADDLE_CX, y0 - 8.2, OPTIC_Z), V(0, 1, 0))
    boss  = cyl_y(3.5,  1.1, SADDLE_CX, y0 - 8.1, OPTIC_Z)
    shape = safe_fuse([plug, skirt, lead, cap, bev, boss])
    cuts = [
        cyl_y(6.8, 1.6, SADDLE_CX, y0 - 8.6, OPTIC_Z).cut(cyl_y(3.5, 2.0, SADDLE_CX, y0 - 8.8, OPTIC_Z)),
        hex_prism_y(SADDLE_CX, y0 - 8.6, OPTIC_Z, 2.0, 1.8),
    ]
    for i in range(18):
        ang = i * (2.0 * math.pi / 18.0)
        cuts.append(cyl_y(0.86, 5.0, SADDLE_CX + 11.05 * math.cos(ang), y0 - 7.2, 11.05 * math.sin(ang)))
    for i in range(24):
        ang = i * (2.0 * math.pi / 24.0)
        tick_l = 1.4 if (i % 4 == 0) else 0.9
        cuts.append(cyl_y(0.30, tick_l, SADDLE_CX + 9.65 * math.cos(ang), y0 - tick_l - 0.1, 9.65 * math.sin(ang)))
    return safe_cut(shape, cuts)


# ===========================================================================
# 9. MONOLITHIC GLUE-FREE INTERNAL ELECTRONICS SPACER (SIZED FOR Ø38.6 CHAMBER!)
# ===========================================================================
def build_internal_spacer():
    sp_start = SADDLE_X_FRONT + 6.7            # -9.8 mm (clears 6.5 mm front spigot)
    sp_end   = DISP_FACE_X - DISP_THICK - 0.2  # +7.1 mm (presses gently against back outer rim of GC9A01!)
    sp_len   = sp_end - sp_start               # 16.9 mm
    outer = cyl_x(CHAMBER_R - 0.35, sp_len, sp_start, 0.0, OPTIC_Z)   # R = 18.95 mm (Ø37.9 mm)
    inner = cyl_x(15.5,             sp_len + 2.0, sp_start - 1.0, 0.0, OPTIC_Z)
    sleeve = outer.cut(inner)
    cuts = [
        # Top USB-C opening
        box(10.0, 13.0, 14.0, C5_X - 5.0, 0.0, 9.5),
        # Generous bottom opening clearing the 7-pin header & wires completely!
        box(sp_len + 2.0, 22.0, 16.0, sp_start - 1.0, 0.0, -22.0),
        # ESP32-C5-Zero cradle slot (leaves thick continuous outer side bridges at Y = +/- 9.3..18.95!)
        box(6.6, C5_W + 0.6, 30.0, C5_X - 3.3, 0.0, -15.0),
    ]
    return safe_cut(sleeve, cuts)


# ===========================================================================
# 10 & 11. SNAP-IN SIGNATURE ACCENT RINGS (OPTIONAL — PRINT FLAT IN 2 MIN!)
# ===========================================================================
def build_accent_ring_front():
    x0 = FRONT_TIP_X + 4.55
    ring = cyl_x(FRONT_BELL_R - 0.55, 1.7, x0, 0.0, OPTIC_Z).cut(cyl_x(FRONT_BELL_R - 1.50, 2.5, x0 - 0.4, 0.0, OPTIC_Z))
    split = box(3.0, 2.0, 5.0, x0 - 0.5, 0.0, -FRONT_BELL_R - 1.0)
    return ring.cut(split)

def build_accent_ring_rear():
    x0 = 61.75
    ring = cyl_x(20.35, 1.7, x0, 0.0, OPTIC_Z).cut(cyl_x(19.40, 2.5, x0 - 0.4, 0.0, OPTIC_Z))
    split = box(3.0, 2.0, 5.0, x0 - 0.5, 0.0, -21.5)
    return ring.cut(split)


# ===========================================================================
# 99. REFERENCE ELECTRONICS DUMMIES (NOW INCLUDING REAL 7-PIN MALE HEADER!)
# ===========================================================================
def build_dummy_gc9a01():
    pcb_back_x = DISP_FACE_X - DISP_THICK   # +7.3 mm
    pcb_circle = cyl_x(DISP_DIA / 2.0, DISP_THICK, pcb_back_x, 0.0, OPTIC_Z)
    pcb_tab    = box(1.6, DISP_TAB_W, DISP_TAB_DROP + 4.0, pcb_back_x, 0.0, -(DISP_DIA / 2.0) - DISP_TAB_DROP)
    # Real factory-soldered 7-pin 2.54 mm male header sticking straight backward (-X) from the tab!
    hdr_z      = -(DISP_DIA / 2.0) - DISP_TAB_DROP + 2.0   # Z = -24.5 mm center
    hdr_shroud = box(HDR_SHROUD_L, HDR_WIDTH, HDR_SHROUD_H, pcb_back_x - HDR_SHROUD_L, 0.0, hdr_z - HDR_SHROUD_H / 2.0)
    pins = [
        box(HDR_PIN_L, 0.64, 0.64, pcb_back_x - HDR_SHROUD_L - HDR_PIN_L, (k - 3) * 2.54, hdr_z - 0.32)
        for k in range(7)
    ]
    return safe_fuse([pcb_circle, pcb_tab, hdr_shroud] + pins)

def build_dummy_esp32_c5():
    pcb  = box(1.6, C5_W, C5_H, C5_X - 0.8, 0.0, -13.5)
    usbc = box(3.4, 9.0, 7.5, C5_X - 1.7, 0.0, 8.2)
    return safe_fuse([pcb, usbc])

def build_dummy_mag_connector():
    body   = make_stadium_z(BASE_CX, 0.0, MAG_BODY_L, MAG_W, RAIL_TOP_Z, MAG_BODY_H)
    flange = make_stadium_z(BASE_CX, 0.0, MAG_FLANGE_L, MAG_W, RAIL_TOP_Z + MAG_FLANGE_OFF, MAG_FLANGE_H)
    return safe_fuse([body, flange])

def build_dummy_power_switch():
    x0 = BASE_X_FRONT + 1.2   # -18.3 mm
    body = box(SW_BODY_X, SW_BODY_Y, SW_BODY_Z, x0, 0.0, SW_CENTER_Z - SW_BODY_Z / 2.0)
    knob = box(SW_KNOB_L, 2.0, 2.0, x0 - SW_KNOB_L, -1.0, SW_CENTER_Z - 1.0)
    pins = [
        box(SW_PIN_X, 0.6, 0.4, x0 + SW_BODY_X, (k - 1) * 2.54, SW_CENTER_Z - 0.2)
        for k in range(3)
    ]
    return safe_fuse([body, knob] + pins)


def main():
    out_dir = os.path.dirname(os.path.abspath(__file__))
    out_fcstd = os.path.join(out_dir, "OpenFIRE_Prism_Scope_v6_PrintReady.FCStd")
    stl_dir = os.path.join(out_dir, "prism_scope_v6_stls")
    os.makedirs(stl_dir, exist_ok=True)

    doc = App.newDocument("OpenFIRE_Prism_Scope_v6_PrintReady")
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
    ]
    refs = [
        ("REF_GC9A01_Display",          build_dummy_gc9a01),
        ("REF_ESP32_C5_Zero",           build_dummy_esp32_c5),
        ("REF_Magnetic_4Pin_Pogo",      build_dummy_mag_connector),
        ("REF_Power_Switch_SS12D00G3",  build_dummy_power_switch),
    ]

    print("=== Building OpenFIRE Prism Scope v6 Final (Real 7-Pin Header Ready — FreeCAD 26.3) ===")
    all_ok = True

    for name, fn in printable:
        sh = fn()
        obj = doc.addObject("Part::Feature", name)
        obj.Label = name
        obj.Shape = sh
        grp_print.addObject(obj)
        bb = sh.BoundBox
        nsol = len(sh.Solids)
        ok = sh.isValid() and nsol == 1 and max(bb.XLength, bb.YLength, bb.ZLength) <= 245.0
        if not ok:
            all_ok = False
        print(f"  [PRINT] {name:28s} | {bb.XLength:5.1f} x {bb.YLength:5.1f} x {bb.ZLength:5.1f} mm | solids={nsol} | valid={sh.isValid()}")
        m = MeshPart.meshFromShape(Shape=sh, LinearDeflection=0.12, AngularDeflection=0.22)
        m.write(os.path.join(stl_dir, f"{name}.stl"))

    for name, fn in refs:
        sh = fn()
        obj = doc.addObject("Part::Feature", name)
        obj.Label = name
        obj.Shape = sh
        grp_ref.addObject(obj)
        print(f"  [REF]   {name:28s} | solids={len(sh.Solids)} | valid={sh.isValid()}")
        m = MeshPart.meshFromShape(Shape=sh, LinearDeflection=0.18, AngularDeflection=0.30)
        m.write(os.path.join(stl_dir, f"{name}.stl"))

    cut_half = Part.makeBox(260.0, 100.0, 200.0, V(-130.0, -100.0, -100.0))
    for name, fn in printable:
        sh = fn().cut(cut_half)
        m = MeshPart.meshFromShape(Shape=sh, LinearDeflection=0.16, AngularDeflection=0.28)
        m.write(os.path.join(stl_dir, f"CUT_{name}.stl"))

    doc.recompute()
    doc.saveAs(out_fcstd)
    print(f"Saved: {out_fcstd} (all_ok={all_ok})")

main()
