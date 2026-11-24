# Huntsman: does the real OAK-D (Luxonis enclosure STEP) fit on the payload carrier? Puts the camera where
# huntsman_payload.py bolts it and reports any overlap with the carrier, the LiDAR strap and the LiDAR itself.
# Run (after huntsman_payload.py):   python3 camera_fit.py
import os, math, gmsh
HERE = os.path.dirname(os.path.abspath(__file__))
HUNT = os.path.join(HERE, '..', 'Huntsman')
CAM_O, TILT = (134.88, 51.7), 10.0                  # must match huntsman_payload.py (its result 'cam_origin_print_xz')
LID_AX, LID_D, LID_H = (41.65, 57.65), 103.3, 71.7  # LiDAR axis (print x, z), along print y

gmsh.initialize(); gmsh.option.setNumber('General.Terminal', 0)
occ = gmsh.model.occ
load = lambda p: [e for e in occ.importShapes(p) if e[0] == 3]
car = load(os.path.join(HUNT, 'Printed Parts', 'Payload Carrier', 'payload-carrier.step'))
strap = load(os.path.join(HUNT, 'Printed Parts', 'Payload Carrier', 'lidar-strap.step'))
lidar = [(3, occ.addCylinder(LID_AX[0], -LID_H / 2, LID_AX[1], 0, LID_H, 0, LID_D / 2))]
cam = load(os.path.join(HUNT, 'Reference Parts', 'camera-luxonis-oak-d.step'))
s, c = math.sin(math.radians(TILT)), math.cos(math.radians(TILT))
# camera x -> print y, camera y (up) -> (-sin, 0, cos) (it hangs upside down), camera z (forward) -> (cos, 0, sin)
occ.affineTransform(cam, [0, -s, c, CAM_O[0], 1, 0, 0, 0, 0, c, s, CAM_O[1]])
occ.synchronize()
out = {}
for name, other in (('carrier', car), ('lidar strap', strap), ('lidar', lidar)):
    hit = 0.0
    for e in cam:                                    # one camera part at a time: the STEP's own parts touch each other
        common, _ = occ.intersect([e], other, removeObject=False, removeTool=False)
        hit += sum(occ.getMass(*x) for x in common); occ.remove(common, recursive=True)
    out[name] = round(hit, 2)
print('overlap with the camera (mm^3):', out)
assert all(v < 1.0 for v in out.values()), 'the camera does not fit'
