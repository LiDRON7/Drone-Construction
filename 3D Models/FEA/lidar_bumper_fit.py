# Checks the TPU LiDAR bumpers against the carrier, the LiDAR, its strap and the Tarot frame (STEP, print coords).  python3 lidar_bumper_fit.py   (gmsh)
import os, gmsh
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Huntsman'); PP = os.path.join(H, 'Printed Parts')
gmsh.initialize(); gmsh.option.setNumber('General.Terminal', 0); gmsh.option.setString('Geometry.OCCTargetUnit', 'MM')
o = gmsh.model.occ
BB = gmsh.model.getBoundingBox
def load(*p):
    v = [a for a in o.importShapes(os.path.join(*p)) if a[0] == 3]; o.synchronize(); return v
def vol(a, b):
    r, _ = o.intersect(a, b, removeObject=False, removeTool=False); o.synchronize()
    v = sum(o.getMass(*x) for x in r if x[0] == 3)
    if r: o.remove(r, recursive=True); o.synchronize()
    return v
L, R = load(PP, 'LiDAR Bumper', 'lidar-bumper-left.step'), load(PP, 'LiDAR Bumper', 'lidar-bumper-right.step')
car, strap = load(PP, 'Payload Carrier', 'payload-carrier.step'), load(PP, 'Payload Carrier', 'lidar-strap.step')
lid = [(3, o.addCylinder(41.65, -35.85, 57.65, 0, 71.7, 0, 51.65))]; o.synchronize()
bad = 0
for n, b in (('left', L), ('right', R)):
    for m, t in (('carrier', car), ('strap', strap), ('LiDAR', lid)):
        v = vol(b, t); bad += v > 0.01; print(f'{n} bumper / {m}: overlap {v:.2f} mm3')
    print(f'{n} bumper lowest z', round(BB(*b[0])[5], 2))
for n, b, pts in (('left', L, [((41.65 + dx, -50, z), (0, 13, 0)) for dx in (-44, 44) for z in (72, 88)]), ('right', R, [((x, 42.35, 14), (0, 0, -15)) for x in (8, 22, 42, 74)])):
    for p, d in pts:                                       # a 2.5 mm screw through each hole touches neither part
        s = [(3, o.addCylinder(*p, *d, 1.25))]; o.synchronize(); v = vol(s, b) + vol(s, car); bad += v > 0.01; print(n, 'screw', p, f'hits {v:.2f} mm3')
import numpy as np                                         # beams: Puck LITE spins about y, +-15 deg off its scan plane (optical centre 37.8 up from the base)
rng = np.random.default_rng(0)
for n in ('left', 'right'):
    with open(os.path.join(PP, 'LiDAR Bumper', f'lidar-bumper-{n}.stl'), 'rb') as f:
        f.seek(80); k = int(np.frombuffer(f.read(4), '<u4')[0]); tri = np.frombuffer(f.read(50 * k), np.dtype([('n', '<3f4'), ('v', '<3f4', (3,)), ('a', '<u2')]))['v']
    w = rng.dirichlet((1, 1, 1), (20, k)); p = np.einsum('sti,tij->stj', w, tri).reshape(-1, 3)   # 20 points on every triangle
    ang = np.degrees(np.arctan2(np.abs(p[:, 1] - (-35.85 + 37.8)) - 4.75, np.hypot(p[:, 0] - 41.65, p[:, 2] - 57.65))).min()   # 9.5 mm tall beam from the axis: worst case
    bad += ang <= 15; print(f'{n} bumper: nearest part {ang:.1f} deg off the scan plane (beams reach 15)')
frame = load(H, 'Reference Parts', 'frame-tarot-680-pro.step')
o.rotate(frame, 0, 0, 0, 0, 0, 1, -1.5707963267949); o.translate(frame, 0, 0, 48.0); o.rotate(frame, 0, 0, 0, 1, 0, 0, 3.14159265358979); o.synchronize()
for n, b in (('left', L), ('right', R)):
    near = [f for f in frame if all(BB(*f)[i] < BB(*b[0])[i + 3] and BB(*f)[i + 3] > BB(*b[0])[i] for i in range(3))]
    v = vol(b, near) if near else 0; bad += v > 0.01; print(f'{n} bumper / Tarot frame: {len(near)} parts near, overlap {v:.2f} mm3')
assert not bad, f'{bad} clashes'
print('all clear')
