# Huntsman fit-test pieces: boxes cut out of the real exported parts (print coords), so they match the final print.
# Run: python3 cut_pieces.py "<Payload Carrier folder>" "<Fit Test folder>"   (needs trimesh, shapely, networkx)
import sys, trimesh, numpy as np
P, OUT = sys.argv[1], sys.argv[2]
def cut(src, lo, hi):
    m = trimesh.load(f'{P}/{src}')
    for ax in range(3):
        n = np.zeros(3); n[ax] = 1
        if lo[ax] is not None: m = m.slice_plane(np.where(n, lo[ax], 0), n, cap=True)
        if hi[ax] is not None: m = m.slice_plane(np.where(n, hi[ax], 0), -n, cap=True)
    return m
pieces = {
    'battery-bay':  cut('payload-carrier.stl', (-73.5, None, None), (-19.5, None, None)),
    'lidar-mount':  cut('payload-carrier.stl', (-19.5, -55.0, None), (102.6, 35.5, None)),
    'camera-wall':  cut('payload-carrier.stl', (103.5, None, None), (None, None, None)),
    'ifb-strip':    cut('interface-box-plate.stl', (-130.0, None, None), (-100.0, None, None)),
}
for k, m in pieces.items():
    assert m.is_watertight, k
    m.export(f'{OUT}/{k}.stl'); print(k, (m.bounds[1] - m.bounds[0]).round(1), round(m.volume / 1000, 1), 'cm3', m.body_count if hasattr(m, 'body_count') else '')
