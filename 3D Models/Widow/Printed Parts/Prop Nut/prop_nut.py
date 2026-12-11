"""Widow prop nut, M5x0.8, for the Storm M2208 shafts. Prints flange down, PAHT-CF, 0.08 mm layers.

  ~/.cache/lidron-cad/bin/python prop_nut.py            right-hand (M1 M3 M5: CCW since the 2026-12-04 flip)
  ~/.cache/lidron-cad/bin/python prop_nut.py left       left-hand  (M2 M4 M6: CW)

Built straight as one closed surface (thread surface inside, hex + flange outside) so it needs no CAD kernel.
"""
import sys
import numpy as np
import trimesh

HAND = sys.argv[1] if len(sys.argv) > 1 else 'right'
P = 0.8                    # pitch
D_MAJ, D_MIN = 5.35, 4.45  # ISO M5 nut: 5.00 / 4.134; opened up for printed shrink and a free spin on the shaft
AF, H = 8.0, 7.5           # 8 mm wrench (build manual), height
FL_D, FL_H = 12.0, 1.6     # flange that bears on the prop hub
CH = 0.6                   # thread entry countersink, both ends
N, DZ = 360, 0.02          # 1 deg around, 0.02 mm up

th = np.linspace(0, 2 * np.pi, N, endpoint=False)
sgn = 1 if HAND == 'right' else -1   # right-hand: thread climbs going counter-clockwise seen from above
DEPTH = (D_MAJ - D_MIN) / 2
RUN = DEPTH * np.tan(np.radians(30)) / P   # axial length of one 60 deg flank, in pitches
FLAT = (1 - 2 * RUN) / 2


def r_hole(z):
    """Hole wall radius at each angle: root flat (major), flank in, crest flat (minor), flank out."""
    u = (z / P - sgn * th / (2 * np.pi)) % 1.0
    r = np.where(u < FLAT, D_MAJ / 2,
        np.where(u < FLAT + RUN, D_MAJ / 2 - (u - FLAT) / RUN * DEPTH,
        np.where(u < 2 * FLAT + RUN, D_MIN / 2, D_MIN / 2 + (u - 2 * FLAT - RUN) / RUN * DEPTH)))
    return np.maximum(r, D_MAJ / 2 + CH - min(z, H - z))   # 45 deg countersink at each end


a = (th + np.pi / 6) % (np.pi / 3) - np.pi / 6
R_HEX = np.minimum(AF / 2 / np.cos(a), AF / 2 / np.cos(np.pi / 6) - 0.25)   # hex corners slightly blunted

zs = np.linspace(0, H, int(round(H / DZ)) + 1)
outer_z = [0, FL_H, FL_H, H]
outer = [np.full(N, FL_D / 2)] * 2 + [R_HEX] * 2
V, F = [], []


def ring(zr, rr):
    start = len(V)
    for z, r in zip(zr, rr):
        V.extend(np.c_[r * np.cos(th), r * np.sin(th), np.full(N, z)])
    return start, len(zr)


def band(s, rows, inward):
    for k in range(rows - 1):
        for i in range(N):
            a_, b = s + k * N + i, s + k * N + (i + 1) % N
            c, d = a_ + N, b + N
            F.extend([[a_, d, b], [a_, c, d]] if inward else [[a_, b, d], [a_, d, c]])


so, no = ring(outer_z, outer); band(so, no, False)
si, ni = ring(zs, [r_hole(z) for z in zs]); band(si, ni, True)
ot, it = so + (no - 1) * N, si + (ni - 1) * N
for i in range(N):   # bottom and top annuli
    j = (i + 1) % N
    F += [[so + i, si + j, so + j], [so + i, si + i, si + j], [ot + i, ot + j, it + j], [ot + i, it + j, it + i]]

m = trimesh.Trimesh(np.array(V), np.array(F), process=True)
m.fix_normals()
assert m.is_watertight and m.is_volume, 'mesh not closed'
out = f'prop-nut-m5-{HAND}.stl'
m.export(out)
print(f'{out}: {m.volume / 1000:.3f} cm3, bounds {m.bounds.round(2).tolist()}')
