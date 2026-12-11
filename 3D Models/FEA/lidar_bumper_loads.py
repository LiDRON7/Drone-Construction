# Where a bumper hit really pulls: each TPU bumper on the carrier with contact that can open and screws that only pull
# (heads hold, shanks take the shear), then the carrier with those pulls on its insert holes, the contact pushes on its
# faces and the LiDAR's inertia on the strap's inserts, held by its 4 clamps the same way (face contact + screws).
# Print coords (huntsman_payload.py). Run: python lidar_bumper_loads.py [case]   (writes lidar-bumper-loads.json)
# The carrier counts as rigid while each bumper is solved (PAHT-CF is about 3x stiffer than the TPU and much thicker there).
import os, sys, json, numpy as np
from scipy.spatial import cKDTree
from scipy.sparse.linalg import cg
import pyamg
sys.dont_write_bytecode = True
import fea
from skfem import Basis, FacetBasis, ElementVector, ElementTetP2, LinearForm, asm, condense
from skfem.models.elasticity import linear_elasticity, lame_parameters
from skfem.helpers import dot

HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..', 'Huntsman', 'Printed Parts')
TPU = dict(E=1190.0, nu=0.42)                          # TPU for AMS (68D), XY
CAR = dict(fea.PARTS['carrier'])
F_CRUSH = 3 * 365.0                                    # 3 rings fully crushed, stiffest ring (lidar-ring-crush.json); past that it bottoms out
MU = 0.3                                               # EST ground friction while it skids at touchdown
LIDAR_N = 0.59 * 102 * 9.81                            # lidar_crash.py: median 102 g on the LiDAR, 2 m/s belly hit, both bumpers
PULL_EST = 300.0                                       # EST pull-out of a 4 mm M2.5 insert in PAHT-CF (not tested): the bar per insert
X_C, Y_B, WALL_T, WALL_END = 41.65, -35.85, 6.0, 95.06
WALL_FACE = Y_B - WALL_T                               # -41.85: outer face, the left bumper's tab sits on it
BW = [(X_C + dx, z) for dx in (-44.0, 44.0) for z in (72.0, 88.0)]   # left: insert axes along y
BPX, BPY = (8.0, 22.0, 42.0, 74.0), 42.35              # right: insert axes along z, through the 4 mm plate
STRAP = [(-16.35, 28.15), (99.65, 28.15)]              # strap inserts, axis z, top face z = 53.65
CASES = {'straight': (0, 0), 'sideways +y': (0, 1), 'sideways -y': (0, -1), 'fore-aft': (1, 0)}


def solve_contact(m, P, fixed, uni, loads, it=40):
    """fixed: [(selector, comps)] held both ways. uni: [(selector, comp, b)] can't move toward b (b = +-1).
    loads: [(selector, traction fn)]. Returns basis, u, reactions per dof (on the part), dof locations, dof components."""
    e = ElementVector(ElementTetP2()); ib = Basis(m, e)
    lam, mu = lame_parameters(P['E'], P['nu']); K = asm(linear_elasticity(lam, mu), ib)
    f = np.zeros(K.shape[0]); fmid = m.p[:, m.facets].mean(axis=1); bf = m.boundary_facets()
    for sel, trac in loads:
        fs = np.intersect1d(bf, np.nonzero(sel(fmid))[0]); assert fs.size, 'load patch found no faces'
        @LinearForm
        def lf(v, w): return dot(trac(w.x), v)
        f += asm(lf, FacetBasis(m, e, facets=fs))
    X = ib.doflocs; comp = np.arange(K.shape[0]) % 3
    hold = np.zeros(K.shape[0], bool)
    for sel, cs in fixed:
        hold |= sel(X) & np.isin(comp, cs)
    U = np.zeros(K.shape[0], int)                       # b for unilateral dofs, 0 otherwise
    for sel, c, b in uni:
        U[sel(X) & (comp == c) & ~hold] = b
    assert hold.any() and (U != 0).any(), 'no supports'
    act = U != 0
    for k in range(it):
        D = np.nonzero(hold | act)[0]
        A, rhs, x0, I = condense(K, f, D=D)
        Bm = np.zeros((len(I), 6)); XI, cI = X[:, I], comp[I]
        for j in range(3): Bm[cI == j, j] = 1.0
        Bm[cI == 0, 3], Bm[cI == 1, 3] = -XI[1, cI == 0], XI[0, cI == 1]
        Bm[cI == 1, 4], Bm[cI == 2, 4] = -XI[2, cI == 1], XI[1, cI == 2]
        Bm[cI == 0, 5], Bm[cI == 2, 5] = XI[2, cI == 0], -XI[0, cI == 2]
        ml = pyamg.smoothed_aggregation_solver(A, B=Bm, max_coarse=3000, coarse_solver='splu')   # dense pinv stalls on the carrier
        x, info = cg(A, rhs, M=ml.aspreconditioner(), rtol=1e-9, maxiter=4000); assert info == 0, 'solver did not converge'
        u = np.zeros(K.shape[0]); u[I] = x; r = K @ u - f
        assert abs(r.reshape(-1, 3).sum(axis=0) + f.reshape(-1, 3).sum(axis=0)).max() < 1e-3 * max(1, abs(f).sum()), 'reactions do not balance the loads'
        pull = act & (U * r > 1e-6)                     # the support would have to pull: let go
        push = ~act & (U != 0) & (U * u > 1e-6)         # it moved into the support: hold it
        print(f'    contact pass {k}: {act.sum()} held, letting go {pull.sum()}, adding {push.sum()}', flush=True)
        if not pull.any() and not push.any():
            return ib, u, r, X, comp
        act = (act & ~pull) | push
    raise RuntimeError('contact did not settle')


def near_axis(X, p, ax, r0, r1, lo, hi):           # points r0..r1 from an axis along x/y/z through p, lo..hi along it
    a = 'xyz'.index(ax); o = [i for i in range(3) if i != a]
    d = np.hypot(X[o[0]] - p[0], X[o[1]] - p[1])
    return (d >= r0) & (d <= r1) & (X[a] >= lo) & (X[a] <= hi)


def bumper(side, case):
    cx, cy = CASES[case]
    m = fea.mesh_step(os.path.join(B, 'LiDAR Bumper', f'lidar-bumper-{side}.step'), 'all', (1.0, 4.0))
    foot = lambda x: x[2] > 125.45
    fz = m.p[:, m.facets].mean(axis=1); fs = np.intersect1d(m.boundary_facets(), np.nonzero(foot(fz))[0])
    pts = m.p[:, m.facets[:, fs]]; A = .5 * np.linalg.norm(np.cross((pts[:, 1] - pts[:, 0]).T, (pts[:, 2] - pts[:, 0]).T), axis=1).sum()
    F = np.array([cx * MU * F_CRUSH, cy * MU * F_CRUSH, -F_CRUSH])
    loads = [(foot, lambda x: np.array([F[i] / A + 0 * x[0] for i in range(3)]))]
    if side == 'right':     # flange on the plate's face z = 4, heads (washer 6) on its top z = 12
        bores = [(lambda X, x=x: near_axis(X, (x, BPY), 'z', 1.3, 1.6, 4.0, 12.0), [0, 1]) for x in BPX]
        heads = [lambda X, x=x: near_axis(X, (x, BPY), 'z', 0, 3.0, 11.95, 12.05) for x in BPX]
        uni = [(lambda X: abs(X[2] - 4.0) < .02, 2, -1)] + [(h, 2, 1) for h in heads]
        axis, toward = 2, -1    # the head pushes the bumper toward -z
    else:                   # tab on the wall's outer face, ledge under the wall's end, heads on the tab's outside
        bores = [(lambda X, p=p: near_axis(X, p, 'y', 1.3, 1.6, -47.85, WALL_FACE), [0]) for p in BW]
        heads = [lambda X, p=p: near_axis(X, p, 'y', 0, 3.0, -47.9, -47.8) for p in BW]
        uni = [(lambda X: (abs(X[1] - WALL_FACE) < .02) & (X[2] < WALL_END), 1, 1),
               (lambda X: (abs(X[2] - (WALL_END + 0.2)) < .02) & (X[1] > WALL_FACE - .01), 2, -1)] + [(h, 1, -1) for h in heads]
        axis, toward = 1, 1
    print(f'  {side} bumper, {case}: {m.t.shape[1]} tets', flush=True)
    ib, u, r, X, comp = solve_contact(m, TPU, bores, uni, loads)
    screws = []
    for (bsel, _), h in zip(bores, heads):
        on = bsel(X) | h(X)
        screws.append([float(r[on & (comp == i)].sum()) for i in range(3)])   # on the bumper from the screw
    vm = fea.von_mises(ib, u, TPU['E'], TPU['nu'])
    return (dict(screws=screws, tension_N=[round(s[axis] * toward, 1) for s in screws], tpu_vm_p999_MPa=round(float(np.percentile(vm, 99.9)), 1),
                 foot_moves_mm=[round(float(u[(comp == i) & foot(X)].mean()), 2) for i in range(3)]), r, X, comp, [b for b, _ in bores], heads)


def carrier(case, B_out):
    m = fea.mesh_step(CAR['step'], 'max_x', (1.0, 4.0))
    fmid = m.p[:, m.facets].mean(axis=1); bf = m.boundary_facets()
    def area(sel):
        fs = np.intersect1d(bf, np.nonzero(sel(fmid))[0]); p = m.p[:, m.facets[:, fs]]
        return fs, .5 * np.linalg.norm(np.cross((p[:, 1] - p[:, 0]).T, (p[:, 2] - p[:, 0]).T), axis=1)
    loads = []
    def hole(p, ax, lo, hi, Fv):       # a force spread over an insert's hole wall (the knurl grips it there)
        sel = lambda x: near_axis(x, p, ax, 1.7, 1.9, lo, hi); fs, a = area(sel); assert fs.size, f'no insert hole at {p}'
        loads.append((sel, lambda x, Fv=np.array(Fv), A=a.sum(): np.array([Fv[i] / A + 0 * x[0] for i in range(3)])))
    def patch(region, pts, Fs):        # contact reactions -> traction on the nearest carrier facet
        fs, a = area(region); assert fs.size, 'contact face not found'
        tree = cKDTree(fmid[:, fs].T); _, k = tree.query(pts.T); T = np.zeros((3, fs.size))
        for i in range(3): np.add.at(T[i], k, Fs[i])
        T /= a
        loads.append((region, lambda x, T=T: T[:, tree.query(x.reshape(3, -1).T)[1]].reshape((3,) + x.shape[1:])))
    for side, (res, r, X, comp, bores, heads) in B_out.items():
        scr = np.zeros(len(r), bool)
        for b, h in zip(bores, heads): scr |= b(X) | h(X)
        nodes = np.unique(np.nonzero((np.abs(r) > 1e-9) & ~scr)[0] // 3)   # contact dofs, per node
        Fs = np.array([-r[3 * nodes + i] for i in range(3)])              # on the carrier
        pts = X[:, 3 * nodes]
        if side == 'right':
            patch(lambda x: (abs(x[2] - 4.0) < .05) & (x[1] > 36.0) & (x[1] < 56.0) & (x[0] > -9) & (x[0] < 93), pts, Fs)
            for x, s in zip(BPX, res['screws']): hole((x, BPY), 'z', 0.0, 4.0, [-v for v in s])
        else:
            face = pts[1] < WALL_FACE + .1
            patch(lambda x: (abs(x[1] - WALL_FACE) < .05) & (x[2] > 60), pts[:, face], Fs[:, face])
            patch(lambda x: (abs(x[2] - WALL_END) < .05) & (x[1] < Y_B + .1), pts[:, ~face], Fs[:, ~face])
            for p, s in zip(BW, res['screws']): hole(p, 'y', WALL_FACE, WALL_FACE + 4.0, [-v for v in s])
    for p in STRAP: hole(p, 'z', 49.65, 53.65, [0, 0, LIDAR_N / 2])
    L, W = CAR['clamp_box']
    inbox = lambda X: np.any([(abs(X[0] - a) <= L / 2) & (abs(X[1] - b) <= W / 2) for a, b in CAR['clamps']], axis=0)
    cscr = [(a + dx, b) for a, b in CAR['clamps'] for dx in (-6.0, 6.0)]   # 2 x M2.5 x 6 per clamp, heads in 1.8 counterbores
    bores = [(lambda X, p=p: near_axis(X, p, 'z', 1.3, 1.6, 0.0, 2.2), [0, 1]) for p in cscr]
    seats = [lambda X, p=p: near_axis(X, p, 'z', 1.3, 2.7, 2.15, 2.25) for p in cscr]
    uni = [(lambda X: (X[2] < .02) & inbox(X), 2, -1)] + [(s, 2, 1) for s in seats]
    print(f'  carrier, {case}: {m.t.shape[1]} tets', flush=True)
    ib, u, r, X, comp = solve_contact(m, CAR, bores, uni, loads)
    sz = fea.layer_stress(ib, u, CAR['E'], CAR['nu']); vm = fea.von_mises(ib, u, CAR['E'], CAR['nu']); c = m.p[:, m.t].mean(axis=1)
    held = m.p[:, inbox(m.p) & (m.p[2] < .02)]; far = cKDTree(held.T).query(c.T)[0] > 3
    i = np.nonzero(far)[0][sz[far].argmax()]; j = np.nonzero(far)[0][vm[far].argmax()]
    def around(p, ax, lo, hi):          # worst layer pull within 3 mm of an insert hole
        k = near_axis(c, p, ax, 1.8, 4.8, lo - 1, hi + 1); return round(float(sz[k].max()), 1) if k.any() else None
    P = m.p[:, m.t]; vol = np.abs(np.einsum('ij,ij->j', np.cross((P[:, 1] - P[:, 0]).T, (P[:, 2] - P[:, 0]).T).T, P[:, 3] - P[:, 0])) / 6
    spots = []                          # hot spots >= 8 mm apart: peak, and how much material is over half / over the strength
    for e in np.nonzero(far)[0][np.argsort(-sz[far])]:
        if sz[e] < CAR['strength'] / 2 or len(spots) == 5: break
        if all(np.linalg.norm(c[:, e] - q['at']) >= 8 for q in spots):
            nb = far & (np.linalg.norm(c - c[:, [e]], axis=0) < 8)
            spots.append(dict(at=c[:, e].round(1), MPa=round(float(sz[e]), 1), mm3_over_half=round(float(vol[nb & (sz > CAR['strength'] / 2)].sum()), 2),
                              mm3_over_strength=round(float(vol[nb & (sz > CAR['strength'])].sum()), 2)))
    for q in spots: q['at'] = q['at'].tolist()
    return dict(hot_spots=spots,layer_MPa=round(float(sz[i]), 1), layer_at=[round(float(v), 1) for v in c[:, i]], layer_p999_MPa=round(float(np.percentile(sz[far], 99.9)), 1),
                vm_MPa=round(float(vm[j]), 1), vm_at=[round(float(v), 1) for v in c[:, j]], moves_mm=round(float(np.abs(u).max()), 2),
                clamp_screw_pull_N=[round(-float(r[s(X) & (comp == 2)].sum()), 1) for s in seats],   # head holding the carrier back = the screw pulling
                layer_at_inserts_MPa=dict(wall=[around(p, 'y', WALL_FACE, WALL_FACE + 4) for p in BW], plate=[around((x, BPY), 'z', 0, 4) for x in BPX],
                                          strap=[around(p, 'z', 49.65, 53.65) for p in STRAP]))


if __name__ == '__main__':
    path = os.path.join(HERE, 'lidar-bumper-loads.json')
    inputs = dict(crush_N=F_CRUSH, friction=MU, lidar_N=round(LIDAR_N), insert_pull_bar_N_EST=PULL_EST, strength_across_layers_MPa=CAR['strength'])
    for case in (sys.argv[1:] or CASES):
        Bo = {s: bumper(s, case) for s in ('left', 'right')}
        res = {s: v[0] for s, v in Bo.items()}
        res['carrier'] = carrier(case, Bo)
        for s in ('left', 'right'): res[s].pop('screws')
        print(case, json.dumps(res), flush=True)
        out = json.load(open(path)) if os.path.exists(path) else {}   # read again: cases can run side by side
        out['inputs'], out[case] = inputs, res; json.dump(out, open(path, 'w'), indent=1)
