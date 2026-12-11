# Widow Pi tray: holds the Raspberry Pi 5 + Yahboom YB-MPP01 stack (module under the Pi, on its own black base plate)
# between the carbon plates. Velcro under the tray (the bottom plate has no screw holes there).
#   python3 run_in_fusion.py execute_code -code pi_sled.py
# Saves pi-sled.stl/.step and previews into ../Widow/Printed Parts/Pi Sled/ and reports the fit.
# The tray: flat floor (velcro underneath), a low lip around the module's black base, and 4 M2.5 holes on the boards'
# 58 x 49 square: swap the base's 4 bottom screws for ones FLOOR_T + STANDOFF longer, so they go down through the floor,
# heads sunk in pockets on the underside. The board sits on 4 bosses STANDOFF tall round those holes, so the solder
# points on its underside clear the floor. No walls past the lip, no lid: every port stays open, the fan breathes through the
# top plate's window. Pi USB/Ethernet face the front gap (arms 1-2).
# Drone coords: x forward, y left, z up, origin = frame centre, bottom face of the bottom plate (as full_drone.py).

# measured 2026-11-16 (IMG_8943-8946), calipers
STACK_L, STACK_W, STACK_H = 88.05, 56.23, 31.26   # Pi + module stack, USB end to far end; height on a table, cooler on
# not measured yet (EST): module base plate, hole square, screw heads, velcro
BASE_L, BASE_W = 65.0, 56.0       # black base plate under the module (Yahboom spec board size)
HOLE_X, HOLE_Y = 58.0, 49.0       # Pi / module hole square
HOLE_IN = 3.5                     # hole centres this far in from the base's end (the end away from the Pi's USB)
HEAD_D, HEAD_H = 5.0, 1.8         # M2.5 screw head under the base
VELCRO_T = 3.0                    # hook + loop with adhesive, both sides
# tray
FIT, WALL, LIP_H = 0.4, 2.0, 2.0  # pocket play per side, lip wall, lip height above the floor
FLOOR_T = 3.0
STANDOFF, BOSS_D = 2.0, 6.0      # gap under the power board for its solder points (user, 2026-12-03); boss round each screw
CHAMF = 2.4                       # corner chamfers; more than WALL + FIT breaks into the pocket
SCREW_D = 2.9
# frame (full_drone.py, EST where noted)
PLATE_T, TOP_Z = 2.0, 2.0 + 39.11  # underside of the top plate = bottom plate top + measured 39.11
ARM0, ARM_R0, ARM_W = -30.0, 55.0, 24.0   # ARM_R0 EST
STAR_R_TIP, STAR_R_IN, STAR_LOBE_W = 91.0, 45.0, 32.0   # EST from photos

import adsk.core, adsk.fusion, math, os
cm = lambda mm: mm / 10.0
P3 = lambda x, y, z: adsk.core.Point3D.create(cm(x), cm(y), cm(z))
tbm = adsk.fusion.TemporaryBRepManager.get()
DIFF, UNION = adsk.fusion.BooleanTypes.DifferenceBooleanType, adsk.fusion.BooleanTypes.UnionBooleanType

# stack centred on the frame, USB end forward (+x); module base at the back end of the stack
SX0 = -STACK_L / 2                         # stack's back end (x)
bx0, bx1, by = SX0, SX0 + BASE_L, BASE_W / 2
holes = [(bx0 + HOLE_IN + dx, sy * HOLE_Y / 2) for dx in (0, HOLE_X) for sy in (-1, 1)]
ox0, ox1, oy = bx0 - FIT - WALL, bx1 + FIT + WALL, by + FIT + WALL      # tray outline
z_floor = PLATE_T + VELCRO_T
z_top = z_floor + FLOOR_T + STANDOFF + STACK_H   # stack sat on the bosses (heads under the floor)
outline = [(ox0 + CHAMF, -oy), (ox1 - CHAMF, -oy), (ox1, -oy + CHAMF), (ox1, oy - CHAMF),
           (ox1 - CHAMF, oy), (ox0 + CHAMF, oy), (ox0, oy - CHAMF), (ox0, -oy + CHAMF)]
assert FLOOR_T - HEAD_H >= 1.0, 'too little floor under the screw heads'
assert HOLE_IN + HOLE_X <= BASE_L and HOLE_Y < BASE_W, 'hole square does not fit the base'

for d in [d for d in app.documents if d.name.startswith('Widow Pi sled') and d != app.activeDocument]:   # the add-in holds the active one
    d.close(False)
doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
doc.name = 'Widow Pi sled'
des = adsk.fusion.Design.cast(app.activeProduct)
des.designType = adsk.fusion.DesignTypes.DirectDesignType
root = des.rootComponent
base_app = app.materialLibraries.itemByName('Fusion Appearance Library').appearances.itemByName('Plastic - Matte (Yellow)')

def box(x0, y0, z0, x1, y1, z1):
    ob = adsk.core.OrientedBoundingBox3D.create(P3((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2),
                                               adsk.core.Vector3D.create(1, 0, 0), adsk.core.Vector3D.create(0, 1, 0),
                                               cm(abs(x1 - x0)), cm(abs(y1 - y0)), cm(abs(z1 - z0)))
    return tbm.createBox(ob)

def cyl(x, y, z0, z1, d):
    return tbm.createCylinderOrCone(P3(x, y, z0), cm(d / 2), P3(x, y, z1), cm(d / 2))

def prism(pts, z0, h):                     # closed outline in xy, extruded up from z0 (sketch + extrude, then copied out)
    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    sk = comp.sketches.add(comp.xYConstructionPlane)
    for p, q in zip(pts, pts[1:] + pts[:1]):
        sk.sketchCurves.sketchLines.addByTwoPoints(P3(*p, 0), P3(*q, 0))
    inp = comp.features.extrudeFeatures.createInput(sk.profiles.item(0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(cm(h)))
    solid = tbm.copy(comp.features.extrudeFeatures.add(inp).bodies.item(0))
    occ.deleteMe()
    T = adsk.core.Matrix3D.create(); T.translation = adsk.core.Vector3D.create(0, 0, cm(z0))
    tbm.transform(solid, T)
    return solid

def part(name, body, rgb):
    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    occ.component.name = name
    b = occ.component.bRepBodies.add(body)
    a = des.appearances.addByCopy(base_app, name)
    for p in a.appearanceProperties:
        if isinstance(p, adsk.core.ColorProperty) and p.value:
            p.value = adsk.core.Color.create(*rgb, 255)
    b.appearance = a
    return occ, b

# --- frame references
STAR = []
for i in range(6):
    a = math.radians(ARM0 + 60 * i); d = math.asin(STAR_LOBE_W / 2 / STAR_R_TIP); v = a - math.radians(30)
    STAR += [(STAR_R_IN * math.cos(v), STAR_R_IN * math.sin(v)),
             (STAR_R_TIP * math.cos(a - d), STAR_R_TIP * math.sin(a - d)), (STAR_R_TIP * math.cos(a + d), STAR_R_TIP * math.sin(a + d))]
part('ref bottom plate (EST star)', prism(STAR, 0.0, PLATE_T), (110, 110, 110))
top_occ, _ = part('ref top plate (EST star, Pi window not modelled)', prism(STAR, TOP_Z, PLATE_T), (110, 110, 110))
arms = None
for i in range(6):
    b = box(ARM_R0, -ARM_W / 2, PLATE_T, 110, ARM_W / 2, TOP_Z)
    R = adsk.core.Matrix3D.create(); R.setToRotation(math.radians(ARM0 + 60 * i), adsk.core.Vector3D.create(0, 0, 1), P3(0, 0, 0))
    tbm.transform(b, R)
    if arms: tbm.booleanOperation(arms, b, UNION)
    else: arms = b
part('ref arm roots + spacers (EST)', arms, (60, 60, 60))
part(f'velcro {VELCRO_T} mm', prism(outline, PLATE_T, VELCRO_T), (240, 240, 240))

# --- the stack, as its measured envelope
part('Pi 5 + Yahboom stack (measured envelope)', box(SX0, -STACK_W / 2, z_floor + FLOOR_T + STANDOFF, SX0 + STACK_L, STACK_W / 2, z_top), (40, 140, 60))

# --- tray
tray = prism(outline, z_floor, FLOOR_T + STANDOFF + LIP_H)
tbm.booleanOperation(tray, box(bx0 - FIT, -by - FIT, z_floor + FLOOR_T, bx1 + FIT, by + FIT, z_floor + FLOOR_T + STANDOFF + LIP_H + 1), DIFF)
for hx, hy in holes:
    tbm.booleanOperation(tray, cyl(hx, hy, z_floor + FLOOR_T - .1, z_floor + FLOOR_T + STANDOFF, BOSS_D), UNION)
for hx, hy in holes:
    tbm.booleanOperation(tray, cyl(hx, hy, z_floor - 1, z_floor + FLOOR_T + 1, SCREW_D), DIFF)
    tbm.booleanOperation(tray, cyl(hx, hy, z_floor - 1, z_floor + HEAD_H + 0.2, HEAD_D + 0.6), DIFF)   # head pockets underneath
tray_occ, tray_b = part('Pi tray (print, PETG)', tray, (230, 120, 30))

# --- fit report
def clear_arm(px, py):                     # distance from a point to the nearest arm-root block (- = inside it)
    best = 1e9
    for i in range(6):
        a = math.radians(ARM0 + 60 * i)
        u, v = px * math.cos(a) + py * math.sin(a), -px * math.sin(a) + py * math.cos(a)
        best = min(best, max(ARM_R0 - u, abs(v) - ARM_W / 2))
    return best
stack_corners = [(x, y) for x in (SX0, SX0 + STACK_L) for y in (-STACK_W / 2, STACK_W / 2)]
res = {
    'stack_top_z': round(z_top, 2), 'top_plate_underside_z': TOP_Z,
    'MARGIN_to_top_plate_mm': round(TOP_Z - z_top, 2),
    'nearest_arm_root_tray_mm (- = clash)': round(min(clear_arm(*p) for p in outline), 2),
    'nearest_arm_root_stack_mm': round(min(clear_arm(*p) for p in stack_corners), 2),
    'usb_end_x (plate edge at 45)': round(SX0 + STACK_L, 2),
    'tray_mm': [round(ox1 - ox0, 2), round(2 * oy, 2), FLOOR_T + STANDOFF + LIP_H],
    'screw_extra_mm': FLOOR_T + STANDOFF,
    'tray_g_petg': round(tray_b.physicalProperties.volume * 1.27, 1),
}

OUT = os.path.join(HERE, '..', 'Widow', 'Printed Parts', 'Pi Sled')
os.makedirs(OUT, exist_ok=True)
em = des.exportManager
o = em.createSTLExportOptions(tray_b, os.path.join(OUT, 'pi-sled.stl'))
o.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementHigh
em.execute(o)
em.execute(em.createSTEPExportOptions(os.path.join(OUT, 'pi-sled.step'), tray_occ.component))
des.activateRootComponent(); app.userInterface.activeSelections.clear()
vp = app.activeViewport
for name, orient in (('pi-sled-iso.png', adsk.core.ViewOrientations.IsoTopRightViewOrientation),
                     ('pi-sled-side.png', adsk.core.ViewOrientations.RightViewOrientation)):
    top_occ.isLightBulbOn = name != 'pi-sled-iso.png'
    cam = vp.camera; cam.viewOrientation = orient; cam.isFitView = True; vp.camera = cam
    vp.saveAsImageFile(os.path.join(OUT, name), 1400, 900)
for occ in list(root.occurrences):                       # tray-only picture
    occ.isLightBulbOn = occ == tray_occ
cam = vp.camera; cam.viewOrientation = adsk.core.ViewOrientations.IsoTopRightViewOrientation; cam.isFitView = True; vp.camera = cam
vp.saveAsImageFile(os.path.join(OUT, 'pi-sled-tray.png'), 1200, 800)
for occ in list(root.occurrences):
    occ.isLightBulbOn = True
res
