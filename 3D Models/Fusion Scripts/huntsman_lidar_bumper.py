# Huntsman LiDAR bumpers (TPU for AMS, 68D). Runs inside Fusion via the add-in:
#   python3 run_in_fusion.py execute_code -code huntsman_lidar_bumper.py
# Two crushable feet, one each side of the Puck LITE, bolted to the payload carrier and never touching the LiDAR: if the
# skids fold, they hit first and the load goes into the carrier. 3 rings each crush RING_T thick walls (FEA/lidar_bumper.py).
#   left  - bolts to the outside of the LiDAR wall (4 x M2.5 x 10); its ledge sits under the wall's end, which takes the push
#   right - a leg frame that bolts to the plate (4 x M2.5 x 12)
# Same print coords as huntsman_payload.py (x forward, plate top z = 0, +z down in flight). Numbers must match that script.
X_C, Y_B, WALL_T, WALL_END, PL_T = 41.65, -35.85, 6.0, 95.06, 4.0
LID_BOT, STRAP_BOT, LID_FACE = 109.3, 113.45, 35.85
BMP_WALL, BMP_PLATE, BMP_PLATE_Y = [(dx, z) for dx in (-44.0, 44.0) for z in (72.0, 88.0)], (8.0, 22.0, 42.0, 74.0), 42.35
SCREW_D, HEAD_D = 2.9, 6.6
FOOT_Z = 125.5                    # 12 mm past the strap, 16 past the LiDAR: 72 mm above the ground when landed
DEPTH, GAP = 11.0, 1.0            # width across the drone; gap to the LiDAR
RAIL_T, SKID_T, HW = 5.5, 2.2, 50.0
LEG_OUT = 7.0                     # right bumper: legs and flange this much deeper, away from the LiDAR (at DEPTH they folded sideways before the rings crushed)
RING_T, RING_X = 2.8, (-35.0, 0.0, 35.0)
TAB_T, FLANGE_T = 6.0, 8.0        # M2.5 x 10 through 6 (+ 0.5 washer) leaves 3.5 in the wall insert; x 12 through 8 the same in the plate's

import adsk.core, adsk.fusion, math, os
cm = lambda mm: mm / 10.0
P3 = lambda x, y, z: adsk.core.Point3D.create(cm(x), cm(y), cm(z))
V3 = lambda x, y, z: adsk.core.Vector3D.create(x, y, z)
tbm = adsk.fusion.TemporaryBRepManager.get()
U, D = adsk.fusion.BooleanTypes.UnionBooleanType, adsk.fusion.BooleanTypes.DifferenceBooleanType
rail0 = WALL_END + 0.2
ring_top, ring_bot = rail0 + RAIL_T - 0.6, FOOT_Z - SKID_T + 0.6      # rings sink 0.6 into the rail and the skid
RO, ring_z = (ring_bot - ring_top) / 2, (ring_bot + ring_top) / 2
assert FOOT_Z - STRAP_BOT >= 12 and abs(BMP_PLATE_Y - (LID_FACE + GAP + DEPTH / 2)) < 0.01, 'bumper too short or off its holes'
assert all(abs(a - b) >= 2 * RO + 8 for a in RING_X for b in RING_X if a != b), 'rings touch when they crush'

def box(x0, x1, y0, y1, z0, z1):
    return tbm.createBox(adsk.core.OrientedBoundingBox3D.create(P3((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), V3(1, 0, 0), V3(0, 1, 0), cm(x1 - x0), cm(y1 - y0), cm(z1 - z0)))
def cyl(a, b, d):
    return tbm.createCylinderOrCone(P3(*a), cm(d / 2), P3(*b), cm(d / 2))
def bar(p, q, w, y0, y1):          # straight strut from p to q (x, z), w wide
    L = math.hypot(q[0] - p[0], q[1] - p[1]); ux, uz = (q[0] - p[0]) / L, (q[1] - p[1]) / L
    return tbm.createBox(adsk.core.OrientedBoundingBox3D.create(P3((p[0] + q[0]) / 2, (y0 + y1) / 2, (p[1] + q[1]) / 2), V3(ux, 0, uz), V3(0, 1, 0), cm(L), cm(y1 - y0), cm(w)))

def foot(y0, y1):
    b = box(X_C - HW, X_C + HW, y0, y1, rail0, rail0 + RAIL_T)
    tbm.booleanOperation(b, box(X_C - HW, X_C + HW, y0, y1, FOOT_Z - SKID_T, FOOT_Z), U)
    for dx in RING_X:
        r = cyl((X_C + dx, y0, ring_z), (X_C + dx, y1, ring_z), 2 * RO)
        tbm.booleanOperation(r, cyl((X_C + dx, y0 - 1, ring_z), (X_C + dx, y1 + 1, ring_z), 2 * (RO - RING_T)), D)
        tbm.booleanOperation(b, r, U)
    return b

# left: the rail's ledge reaches under the wall's end; two tabs up the wall's outer face
yo = Y_B - WALL_T                                  # wall's outer face
left = foot(yo - TAB_T, yo - TAB_T + DEPTH)
for s in (-1, 1):
    a, b = sorted((X_C + s * 37.0, X_C + s * HW))
    tbm.booleanOperation(left, box(a, b, yo - TAB_T, yo, 66.0, rail0 + 1), U)
for dx, z in BMP_WALL:
    tbm.booleanOperation(left, cyl((X_C + dx, yo - TAB_T - 1, z), (X_C + dx, yo + 1, z), SCREW_D), D)
# right: flange on the plate, two legs and a cross between them
y0, y1 = LID_FACE + GAP, LID_FACE + GAP + DEPTH
right = foot(y0, y1)
tbm.booleanOperation(right, box(X_C - HW, X_C + HW, y0, y1 + LEG_OUT, PL_T, PL_T + FLANGE_T), U)
zl, zh, xl = PL_T + 36.0, rail0 + 1, HW - 4.5    # diagonals start 36 up: room for a hex key over the flange screws
for s in (-1, 1):
    tbm.booleanOperation(right, box(X_C + s * xl - 4.5, X_C + s * xl + 4.5, y0, y1 + LEG_OUT, PL_T, zh), U)
    tbm.booleanOperation(right, bar((X_C + s * xl, zl), (X_C - s * xl, zh), 5.0, y0, y1), U)
for x in BMP_PLATE:
    tbm.booleanOperation(right, cyl((x, BMP_PLATE_Y, PL_T - 1), (x, BMP_PLATE_Y, PL_T + FLANGE_T + 1), SCREW_D), D)
    tbm.booleanOperation(right, cyl((x, BMP_PLATE_Y, PL_T + FLANGE_T), (x, BMP_PLATE_Y, PL_T + FLANGE_T + 20), HEAD_D), D)   # screwdriver room

for d in [d for d in app.documents if d.name.startswith('Huntsman lidar bumper')]:
    d.close(False)
doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType); doc.name = 'Huntsman lidar bumper'
des = adsk.fusion.Design.cast(app.activeProduct); des.designType = adsk.fusion.DesignTypes.DirectDesignType
OUT = os.path.join(HERE, '..', 'Huntsman', 'Printed Parts', 'LiDAR Bumper'); os.makedirs(OUT, exist_ok=True)
em = des.exportManager; res = {}
for name, b in (('lidar-bumper-left', left), ('lidar-bumper-right', right)):
    occ = des.rootComponent.occurrences.addNewComponent(adsk.core.Matrix3D.create()); occ.component.name = name
    bd = occ.component.bRepBodies.add(b); bd.name = name
    assert occ.component.bRepBodies.count == 1 and bd.lumps.count == 1, f'{name} is not one solid'
    em.execute(em.createSTEPExportOptions(os.path.join(OUT, f'{name}.step'), occ.component))       # mounting coords
    o = em.createSTLExportOptions(bd, os.path.join(OUT, f'{name}.stl')); o.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementHigh; em.execute(o)
    bb = bd.boundingBox
    res[name] = {'grams_solid': round(bd.physicalProperties.volume * 1.26, 1), 'bbox': [round(v * 10, 2) for v in (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z, bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z)]}
res['ring_mid_r'] = round(RO - RING_T / 2, 2)
vp = app.activeViewport; cam = vp.camera; cam.viewOrientation = adsk.core.ViewOrientations.IsoTopRightViewOrientation; cam.isFitView = True; vp.camera = cam
vp.saveAsImageFile(os.path.join(OUT, 'lidar-bumper-preview.png'), 1200, 800)
res
