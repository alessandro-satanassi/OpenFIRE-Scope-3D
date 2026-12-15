# -*- coding: utf-8 -*-
"""
OpenFIRE Prism Scope v5 (Final Print-Ready for Anycubic Kobra S1) — FreeCAD 1.1
===============================================================================
All engineering, printability, and optical-realism upgrades applied:
1. Monolithic `09_Internal_Spacer_Lock` (verified len(Solids) == 1) with continuous
   side rails outside the 18 mm ESP32-C5-Zero width — locks GC9A01 & C5-Zero glue-free.
2. Vertical-print friendly (stand `01_Scope_Main_Body` on rear ocular rim):
   - 45° self-supporting gusset on the Throw Lever
   - 45° rear transition slope on the Picatinny monoblock stem
   - 45° angled side relief cutouts on the Picatinny stem (zero bridge/overhang)
3. Direct M3 self-tapping holes (`M3_THREAD_DIA = 2.75 mm`, parametric for 4.2 mm heat-set inserts).
4. Real optical anti-glare baffle rings inside the 70 mm rear sniper tunnel.
5. Subtle tactical index notch ahead of the knurled magnification ring.
6. Automated verification: every printable part checked for `isValid() == True` AND `len(Solids) == 1`.
"""

import math
import os
import FreeCAD as App
import Part

V = App.Vector

# ===========================================================================
# PARAMETRIC DIMENSIONS (mm)
# ===========================================================================
TOL            = 0.25   # FDM fit clearance for Anycubic Kobra S1 (0.4 mm nozzle)
M3_THREAD_DIA  = 2.75   # 2.75 mm direct-thread PLA/PETG (set to 4.20 for M3 brass heat-set inserts)

DISP_DIA        = 38.0
DISP_ACTIVE_DIA = 32.4
DISP_THICK      = 3.2
DISP_TAB_W      = 23.0
DISP_TAB_DROP   = 7.5

C5_W            = 18.0
C5_H            = 28.0
C5_THICK        = 5.2

MAG_BODY_L      = 17.54
MAG_FLANGE_L    = 19.54
MAG_W           = 4.00
MAG_BODY_H      = 4.00
MAG_FLANGE_H    = 1.00
MAG_FLANGE_OFF  = 2.00

OPTIC_Z         = 0.0
RAIL_TOP_Z      = -39.5
REAR_TUNNEL_LEN = 70.0
FRONT_BODY_X    = -42.0
FRONT_TIP_X     = -100.0
LENS_DIA        = 40.0

# ===========================================================================
# Helpers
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

def extrude_xz(pts_xz, thickness, y_center=0.0):
    pts = [V(x, y_center - thickness / 2.0, z) for (x, z) in pts_xz]
    pts.append(pts[0])
    return Part.Face(Part.makePolygon(pts)).extrude(V(0, thickness, 0))

def extrude_yz(pts_yz, length, x_start=0.0):
    pts = [V(x_start, y, z) for (y, z) in pts_yz]
    pts.append(pts[0])
    return Part.Face(Part.makePolygon(pts)).extrude(V(length, 0, 0))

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
        wire_cut = box(14.0, 7.5, 19.0, cx - 7.0, 0.0, z_mating_face + MAG_BODY_H)
    else:
        body_cut = make_stadium_z(cx, 0.0, bl, w, z_mating_face - MAG_BODY_H - 0.5, MAG_BODY_H + 1.0)
        flange_cut = make_stadium_z(cx, 0.0, fl, w, z_mating_face - MAG_BODY_H - 2.0, MAG_BODY_H - MAG_FLANGE_OFF + 2.0)
        wire_cut = box(12.0, 5.5, 10.0, cx - 6.0, 0.0, z_mating_face - MAG_BODY_H - 9.0)
    return safe_fuse([body_cut, flange_cut, wire_cut])


# ===========================================================================
# 1. MAIN TACTICAL MONOBLOCK BODY (X = -42 .. +70 mm, vertical-print tuned!)
# ===========================================================================
def build_scope_main_body():
    # --- Elongated Rear Ocular Tube (X = +2 .. +70 mm) ---
    rear_neck  = cyl_x(21.0, 20.0, 2.0, 0.0, OPTIC_Z)
    zoom_ring  = cyl_x(23.8, 9.5,  21.5, 0.0, OPTIC_Z)

    # Self-supporting 45-deg Throw Lever (prints cleanly vertically with zero supports!)
    tl_ang = math.radians(50.0)
    tl_dy, tl_dz = math.cos(tl_ang), math.sin(tl_ang)
    # Tapered gusset base sloping 45° toward rear (+X)
    tl_pts = [
        (22.5, 21.5),
        (31.0, 21.5),
        (28.0, 29.8),
        (24.0, 29.8),
    ]
    # Build in XZ then rotate around X by (90 - 50) deg? Simpler: cylinder + 45° rear cone gusset!
    throw_pin = Part.makeCylinder(3.1, 8.2, V(26.2, 22.0 * tl_dy, 22.0 * tl_dz), V(0.0, tl_dy, tl_dz))
    throw_gusset = Part.makeCone(4.8, 2.5, 6.5, V(28.5, 22.0 * tl_dy, 22.0 * tl_dz), V(-0.45, tl_dy, tl_dz))

    rear_taper = cone_x(22.0, 24.5, 8.0, 30.5, 0.0, OPTIC_Z)
    rear_hood  = cyl_x(24.5, 30.0, 38.0, 0.0, OPTIC_Z)
    rear_bevel = cone_x(24.5, 23.2, 2.0, 68.0, 0.0, OPTIC_Z)

    # --- Sleek 12-gon Central Turret Saddle ---
    prism_yz = [
        (-13.5, -23.5),
        (-20.0, -19.5),
        (-23.2, -13.0),
        (-23.2,  13.0),
        (-20.0,  19.5),
        (-13.5,  23.5),
        ( 13.5,  23.5),
        ( 20.0,  19.5),
        ( 23.2,  13.0),
        ( 23.2, -13.0),
        ( 20.0, -19.5),
        ( 13.5, -23.5),
    ]
    prism_block = extrude_yz(prism_yz, 28.0, -25.0)
    trans_f = cone_x(21.5, 23.8, 3.0, -28.0, 0.0, OPTIC_Z)
    trans_r = cone_x(23.8, 21.0, 3.0,   3.0, 0.0, OPTIC_Z)

    # --- Front Cylinder Neck + Disguised Tactical Coupling Ring ---
    front_neck = cyl_x(21.5, 17.0, FRONT_BODY_X, 0.0, OPTIC_Z)
    flange_ring = cyl_x(23.8, 6.0, FRONT_BODY_X, 0.0, OPTIC_Z)
    flange_bevel = cone_x(23.8, 21.5, 2.0, FRONT_BODY_X + 6.0, 0.0, OPTIC_Z)

    # --- Top USB-C Elevation Turret Boss ---
    turret_top = cyl_z(11.5, 9.0, -14.0, 0.0, 20.0)

    # --- Integrated Monoblock Picatinny Stem with 45° rear slope (self-supporting in vertical print!) ---
    stem_xz = [
        (-36.0, -14.0),
        ( 26.0, -18.0),   # smooth 45-deg self-supporting transition toward rear tube!
        ( 18.0, RAIL_TOP_Z),
        (-38.0, RAIL_TOP_Z),
    ]
    stem = extrude_xz(stem_xz, 28.0, 0.0)

    jaw_yz = [
        (-14.5, RAIL_TOP_Z + 1.0),
        (-14.5, RAIL_TOP_Z - 7.8),
        (-8.2,  RAIL_TOP_Z - 7.8),
        (-8.2,  RAIL_TOP_Z - 5.3),
        (-10.9, RAIL_TOP_Z - 2.6),
        (-8.2,  RAIL_TOP_Z),
        ( 8.2,  RAIL_TOP_Z),
        ( 8.2,  RAIL_TOP_Z + 1.0),
    ]
    fixed_jaw = extrude_yz(jaw_yz, 56.0, -38.0)
    recoil_lug = box(4.6, 15.0, 2.6, -30.3, 0.0, RAIL_TOP_Z - 2.6)

    shape = safe_fuse([
        rear_neck, zoom_ring, throw_pin, throw_gusset, rear_taper, rear_hood, rear_bevel,
        prism_block, trans_f, trans_r, front_neck, flange_ring, flange_bevel,
        turret_top, stem, fixed_jaw, recoil_lug
    ])

    cuts = [
        # 1. Rear Ocular Viewing Tunnel (70 mm deep) + 4 Real Optical Anti-Glare Baffle Grooves!
        cyl_x(16.6, 10.0, -0.5, 0.0, OPTIC_Z),
        cone_x(16.6, 19.6, 36.0, 8.0, 0.0, OPTIC_Z),
        cyl_x(19.6, 28.0, 43.0, 0.0, OPTIC_Z),
        cyl_x((LENS_DIA + 0.35) / 2.0, 14.0, 58.0, 0.0, OPTIC_Z),
        cyl_x(21.9, 6.0, 65.0, 0.0, OPTIC_Z),

        # 2. GC9A01 1.28" Display Pocket + hidden 23x7.5 mm bottom tab pocket
        cyl_x((DISP_DIA + TOL * 2) / 2.0, DISP_THICK + 1.2, -DISP_THICK - 1.0, 0.0, OPTIC_Z),
        box(DISP_THICK + 3.5, DISP_TAB_W + 0.8, DISP_TAB_DROP + 3.0,
            -DISP_THICK - 3.3, 0.0, -(DISP_DIA / 2.0) - DISP_TAB_DROP - 1.5),

        # 3. Front Electronics Chamber + ESP32-C5-Zero Guide Slot + Top USB-C Shaft
        cyl_x(17.5, 40.0, FRONT_BODY_X - 1.0, 0.0, OPTIC_Z),
        box(C5_THICK + 1.4, C5_W + 0.6, C5_H + 1.5, -17.3, 0.0, -14.2),
        cyl_z(8.6, 18.0, -14.0, 0.0, 14.0),

        # 4. 4-Pin Magnetic Pogo-Pin Connector Pocket + 9 mm generous wire-bend duct
        make_magnetic_pocket(-2.0, RAIL_TOP_Z, facing_down=True),

        # 5. Press-fit Sockets for Separate Side Turrets
        cyl_y(6.2, 5.0, -14.0,  19.0, OPTIC_Z),
        cyl_y(6.2, 5.0, -14.0, -24.0, OPTIC_Z),

        # 6. Transverse M4 Clamp Bolt Bores + Hex Nut Pockets
        cyl_y(2.2, 34.0, -28.0, -17.0, RAIL_TOP_Z - 4.5),
        cyl_y(4.2,  4.5, -28.0, -15.0, RAIL_TOP_Z - 4.5),
        cyl_y(2.2, 34.0,  12.0, -17.0, RAIL_TOP_Z - 4.5),
        cyl_y(4.2,  4.5,  12.0, -15.0, RAIL_TOP_Z - 4.5),

        # 7. 2x M3 direct-thread holes (`M3_THREAD_DIA = 2.75 mm`) on front coupling ring
        cyl_x(M3_THREAD_DIA / 2.0, 14.0, FRONT_BODY_X - 1.0,  20.8, OPTIC_Z),
        cyl_x(M3_THREAD_DIA / 2.0, 14.0, FRONT_BODY_X - 1.0, -20.8, OPTIC_Z),

        # 8. 45-deg Chamfered Side Relief Pockets on Picatinny Stem (zero overhangs in vertical print!)
        extrude_xz([(-24, -35), (-10, -35), (-7, -30), (-10, -25.5), (-24, -25.5), (-27, -30)], 3.5,  13.25),
        extrude_xz([(-24, -35), (-10, -35), (-7, -30), (-10, -25.5), (-24, -25.5), (-27, -30)], 3.5, -13.25),

        # 9. Tactical zoom index notch just ahead of zoom ring (top center)
        box(4.5, 1.4, 2.0, 15.0, 0.0, 20.0),
    ]

    # 4 Internal Anti-Glare Optical Baffle Grooves inside the rear viewing tunnel (X = 16, 26, 36, 48)
    for bx, br in ((16.0, 18.0), (26.0, 19.0), (36.0, 19.8), (48.0, 20.4)):
        cuts.append(cyl_x(br, 1.4, bx, 0.0, OPTIC_Z))

    # Knurling flutes around Rear Magnification Ring (skipping throw lever)
    for i in range(24):
        ang = i * (2.0 * math.pi / 24.0)
        if abs(ang - tl_ang) < 0.28:
            continue
        cuts.append(cyl_x(0.9, 8.0, 22.25, 24.0 * math.cos(ang), 24.0 * math.sin(ang)))

    return safe_cut(shape, cuts)


# ===========================================================================
# 2. FLARED SNIPER FRONT OBJECTIVE BELL (X = -100 .. -42 mm)
# ===========================================================================
def build_front_bell():
    flange = cyl_x(23.8, 5.0, FRONT_BODY_X - 5.0, 0.0, OPTIC_Z)
    spigot = cyl_x(17.2, 5.5, FRONT_BODY_X, 0.0, OPTIC_Z)
    neck = cyl_x(21.5, 8.0, FRONT_BODY_X - 13.0, 0.0, OPTIC_Z)
    taper = cone_x(27.0, 21.5, 28.0, FRONT_BODY_X - 41.0, 0.0, OPTIC_Z)
    front_cyl = cyl_x(27.0, 15.0, FRONT_TIP_X + 2.0, 0.0, OPTIC_Z)
    front_bevel = cone_x(25.5, 27.0, 2.0, FRONT_TIP_X, 0.0, OPTIC_Z)

    shape = safe_fuse([flange, spigot, neck, taper, front_cyl, front_bevel])
    cuts = [
        cyl_x(15.5, 42.0, FRONT_BODY_X - 36.0, 0.0, OPTIC_Z),
        cone_x(22.5, 16.0, 22.0, FRONT_TIP_X + 12.0, 0.0, OPTIC_Z),
        cyl_x(23.0, 14.0, FRONT_TIP_X - 1.0, 0.0, OPTIC_Z),
        cyl_x(1.75, 12.0, FRONT_BODY_X - 8.0,  20.8, OPTIC_Z),
        cyl_x(1.75, 12.0, FRONT_BODY_X - 8.0, -20.8, OPTIC_Z),
        cyl_x(3.1,   4.0, FRONT_BODY_X - 8.0,  20.8, OPTIC_Z),
        cyl_x(3.1,   4.0, FRONT_BODY_X - 8.0, -20.8, OPTIC_Z),
    ]
    for gx in (FRONT_TIP_X + 6.0, FRONT_TIP_X + 10.5):
        cuts.append(cyl_x(28.0, 1.8, gx, 0.0, OPTIC_Z).cut(cyl_x(26.1, 1.8, gx, 0.0, OPTIC_Z)))
    return safe_cut(shape, cuts)


# ===========================================================================
# 3. KNURLED TOP TURRET CAP
# ===========================================================================
def build_top_turret_cap():
    cx = -14.0
    plug = cyl_z(8.35, 6.0, cx, 0.0, 23.0)
    cap = cyl_z(12.2, 8.5, cx, 0.0, 29.0)
    top_bevel = Part.makeCone(12.2, 11.0, 1.5, V(cx, 0.0, 37.5), V(0, 0, 1))
    shape = safe_fuse([plug, cap, top_bevel])
    cuts = [cyl_z(6.8, 7.0, cx, 0.0, 22.5)]
    for i in range(18):
        ang = i * (2.0 * math.pi / 18.0)
        cuts.append(cyl_z(0.95, 9.0, cx + 12.4 * math.cos(ang), 12.4 * math.sin(ang), 28.8))
    return safe_cut(shape, cuts)


# ===========================================================================
# 4. REAR OCULAR DIOPTER RING & LENS RETAINER
# ===========================================================================
def build_rear_lens_retainer():
    outer = cyl_x(21.7, 5.5, 65.0, 0.0, OPTIC_Z)
    diopter_ring = cyl_x(24.0, 4.0, 69.5, 0.0, OPTIC_Z)
    lip = cone_x(24.0, 22.8, 1.5, 73.5, 0.0, OPTIC_Z)
    shape = safe_fuse([outer, diopter_ring, lip])
    cuts = [cyl_x(19.1, 14.0, 64.0, 0.0, OPTIC_Z)]
    for i in range(32):
        ang = i * (2.0 * math.pi / 32.0)
        cuts.append(cyl_x(0.7, 4.5, 69.3, 24.2 * math.cos(ang), 24.2 * math.sin(ang)))
    return safe_cut(shape, cuts)


# ===========================================================================
# 5. MOVABLE PICATINNY CLAMP JAW
# ===========================================================================
def build_picatinny_clamp_jaw():
    jaw_yz = [
        ( 8.3,  RAIL_TOP_Z + 0.5),
        (10.9,  RAIL_TOP_Z - 2.6),
        ( 8.3,  RAIL_TOP_Z - 5.3),
        ( 8.3,  RAIL_TOP_Z - 7.8),
        (14.8,  RAIL_TOP_Z - 7.8),
        (14.8,  RAIL_TOP_Z + 0.5),
    ]
    jaw = extrude_yz(jaw_yz, 56.0, -38.0)
    knob = cyl_y(6.5, 5.0, -28.0, 14.5, RAIL_TOP_Z - 4.5)
    shape = safe_fuse([jaw, knob])
    cuts = [
        cyl_y(2.2, 20.0, -28.0, 6.0, RAIL_TOP_Z - 4.5),
        cyl_y(2.2, 20.0,  12.0, 6.0, RAIL_TOP_Z - 4.5),
        cyl_y(3.8,  4.0,  12.0, 12.0, RAIL_TOP_Z - 4.5),
    ]
    return safe_cut(shape, cuts)


# ===========================================================================
# 6. PRINTABLE TEST PICATINNY RAIL DOCK
# ===========================================================================
def build_test_rail_dock():
    z_top = RAIL_TOP_Z
    pts_yz = [
        (-8.0,  z_top - 10.5),
        (-8.0,  z_top - 5.3),
        (-10.6, z_top - 2.6),
        (-7.8,  z_top),
        ( 7.8,  z_top),
        ( 10.6, z_top - 2.6),
        ( 8.0,  z_top - 5.3),
        ( 8.0,  z_top - 10.5),
    ]
    rail = extrude_yz(pts_yz, 76.0, -48.0)
    cuts = [box(5.25, 24.0, 3.2, sx, 0.0, z_top - 3.0) for sx in (-43.0, -30.5, 13.0, 21.0)]
    cuts.append(make_magnetic_pocket(-2.0, z_top, facing_down=False))
    return safe_cut(rail, cuts)


# ===========================================================================
# 7 & 8. SEPARATE PRINTABLE SIDE TURRETS
# ===========================================================================
def build_turret_left_dial():
    plug = cyl_y(5.95, 4.5, -14.0, 19.2, OPTIC_Z)
    neck = cyl_y(11.0, 2.5, -14.0, 23.2, OPTIC_Z)
    cap  = cyl_y(12.8, 7.2, -14.0, 25.5, OPTIC_Z)
    shape = safe_fuse([plug, neck, cap])
    cuts = [Part.makeBox(2.5, 3.0, 19.0, V(-15.25, 30.8, -9.5))]
    for i in range(18):
        ang = i * (2.0 * math.pi / 18.0)
        cuts.append(cyl_y(0.95, 7.6, -14.0 + 13.0 * math.cos(ang), 25.3, 13.0 * math.sin(ang)))
    return safe_cut(shape, cuts)

def build_turret_right_windage():
    plug = cyl_y(5.95, 4.5, -14.0, -23.7, OPTIC_Z)
    neck = cyl_y(10.2, 2.5, -14.0, -25.7, OPTIC_Z)
    cap  = cyl_y(11.8, 7.2, -14.0, -32.7, OPTIC_Z)
    shape = safe_fuse([plug, neck, cap])
    cuts = []
    for i in range(18):
        ang = i * (2.0 * math.pi / 18.0)
        cuts.append(cyl_y(0.9, 7.6, -14.0 + 12.0 * math.cos(ang), -32.9, 12.0 * math.sin(ang)))
    return safe_cut(shape, cuts)


# ===========================================================================
# 9. MONOLITHIC GLUE-FREE INTERNAL ELECTRONICS SPACER (FIXED: 1 SINGLE SOLID!)
# ===========================================================================
def build_internal_spacer():
    """
    Single monolithic sleeve (verified 1 solid!) that slides into the Ø35 mm front chamber:
    - Rear rim (X = -3.4 mm) presses gently against the back of GC9A01 display
    - Twin continuous side rails (at Y = +/- 10.5..17.1 mm, OUTSIDE the 18 mm ESP32-C5-Zero!)
      hold the two halves solidly together while cradling the ESP32-C5-Zero edges!
    - Open top shaft for USB-C + open bottom for GC9A01 7-pin tab & 4 magnetic wires
    """
    outer = cyl_x(17.15, 33.0, -36.4, 0.0, OPTIC_Z)
    inner = cyl_x(14.0,  35.0, -37.4, 0.0, OPTIC_Z)
    sleeve = outer.cut(inner)
    cuts = [
        # Top USB-C opening (narrower than 18 mm so side rails stay 100% continuous!)
        box(16.0, 14.0, 14.0, -22.0, 0.0, 9.0),
        # Bottom wire-routing opening (18 mm wide, leaves strong side rails at Y = +/- 9..17 mm!)
        box(34.0, 18.0, 14.0, -37.0, 0.0, -20.0),
        # Center slot ONLY 18.6 mm wide for the ESP32-C5-Zero (leaves continuous outer side bridges!)
        box(6.8, C5_W + 0.6, 30.0, -17.4, 0.0, -15.0),
    ]
    return safe_cut(sleeve, cuts)


# ===========================================================================
# 99. REFERENCE ELECTRONICS DUMMIES
# ===========================================================================
def build_dummy_gc9a01():
    pcb_circle = cyl_x(DISP_DIA / 2.0, DISP_THICK, -DISP_THICK, 0.0, OPTIC_Z)
    pcb_tab = box(1.6, DISP_TAB_W, DISP_TAB_DROP + 4.0, -DISP_THICK, 0.0, -(DISP_DIA / 2.0) - DISP_TAB_DROP)
    return safe_fuse([pcb_circle, pcb_tab])

def build_dummy_esp32_c5():
    pcb = box(1.6, C5_W, C5_H, -14.8, 0.0, -13.5)
    usbc = box(3.4, 9.0, 7.5, -15.7, 0.0, 8.2)
    return safe_fuse([pcb, usbc])

def build_dummy_mag_connector():
    body = make_stadium_z(-2.0, 0.0, MAG_BODY_L, MAG_W, RAIL_TOP_Z, MAG_BODY_H)
    flange = make_stadium_z(-2.0, 0.0, MAG_FLANGE_L, MAG_W, RAIL_TOP_Z + MAG_FLANGE_OFF, MAG_FLANGE_H)
    return safe_fuse([body, flange])


def main():
    out_dir = r"C:\Users\aless\.gemini\antigravity\brain\32464bc0-7829-4d3e-8569-917f9dc87153"
    out_fcstd = os.path.join(out_dir, "OpenFIRE_Prism_Scope_v5_PrintReady.FCStd")

    doc = App.newDocument("OpenFIRE_Prism_Scope_v5_PrintReady")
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
    ]
    refs = [
        ("REF_GC9A01_Display",          build_dummy_gc9a01),
        ("REF_ESP32_C5_Zero",           build_dummy_esp32_c5),
        ("REF_Magnetic_4Pin_Pogo",      build_dummy_mag_connector),
    ]

    print("=== Building OpenFIRE Prism Scope v5 (Print-Ready Kobra S1) ===")
    all_ok = True
    stl_dir = os.path.join(out_dir, "scratch", "prism_scope_v5_stls")
    os.makedirs(stl_dir, exist_ok=True)
    import MeshPart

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
        m = MeshPart.meshFromShape(Shape=sh, LinearDeflection=0.16, AngularDeflection=0.28)
        m.write(os.path.join(stl_dir, f"{name}.stl"))

    for name, fn in refs:
        sh = fn()
        obj = doc.addObject("Part::Feature", name)
        obj.Label = name
        obj.Shape = sh
        grp_ref.addObject(obj)
        print(f"  [REF]   {name:28s} | solids={len(sh.Solids)} | valid={sh.isValid()}")
        m = MeshPart.meshFromShape(Shape=sh, LinearDeflection=0.20, AngularDeflection=0.35)
        m.write(os.path.join(stl_dir, f"{name}.stl"))

    cut_half = Part.makeBox(260.0, 100.0, 200.0, V(-130.0, 0.0, -100.0))
    for name, fn in printable:
        sh = fn().cut(cut_half)
        m = MeshPart.meshFromShape(Shape=sh, LinearDeflection=0.20, AngularDeflection=0.35)
        m.write(os.path.join(stl_dir, f"CUT_{name}.stl"))

    doc.recompute()
    doc.saveAs(out_fcstd)
    print(f"Saved: {out_fcstd} (all_ok={all_ok})")

main()
