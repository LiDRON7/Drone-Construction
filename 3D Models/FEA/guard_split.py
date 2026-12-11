# Guard FEA the way the guard is really held, instead of fea.py's "one glued solid, hub welded to the motor".
#   python3 guard_split.py huntsman|widow <guard step> <out name> ["x,z;x,z" cross-bolt axes along y, Huntsman only]
#   python3 guard_split.py huntsman "../Huntsman/Printed Parts/Propeller Guard/propeller-guard.step" huntsman "184.1,4.5;185.1,35.8;100.0,4.5"
#   python3 guard_split.py widow "../Widow/Printed Parts/Propeller Guard/propeller-guard.step" widow
#   (bolt axes: 'bolts_xz' in huntsman_propeller_guard.py's result. FEA_H=1.0,4.0 for a coarser mesh: the results in
#   this folder used it, on 8 GB of RAM. FEA_OUT=<dir> to write somewhere else.)
# Huntsman's halves are two parts: the split faces are NOT glued. A 3.6 mm patch round each cross bolt ties them (bolt
# head / insert clamp); everywhere else the faces can push on each other but not pull or grip (frictionless contact,
# penalty springs across the split, released where they would pull: iterated until nothing changes).
# Two holds for the hub:
#   clamped  - hub fixed where the motor base squeezes it (friction holds). Reports the force and twist each half asks of
#              that friction, against what the M3 motor screws can give through PETG.
#   slipped  - friction gone: hub held only up/down under the motor base, sideways only by the screw shanks bearing on
#              the slot walls (the screw has slid to the slot end). What the guard sees if the clamp loosens.
import sys, os, json, math, numpy as np, gmsh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fea
from skfem import MeshTet, Basis, ElementVector, ElementTetP2, FacetBasis, LinearForm, Functional, asm
from skfem.models.elasticity import linear_elasticity, lame_parameters
from skfem.helpers import dot
import pyamg
fea.HERE = os.environ.get('FEA_OUT', fea.HERE)   # where results and pictures go
from scipy.sparse.linalg import cg
from scipy.sparse import coo_matrix
from scipy.spatial import cKDTree

which, step, out = sys.argv[1:4]
BOLTS = [tuple(map(float, b.split(','))) for b in sys.argv[4].split(';')] if len(sys.argv) > 4 else []
# hub: motor base radius that clamps, hub thickness, kidney slots (r range, centre angles, half sweep), screw count
CFG = {'huntsman': dict(P='guard', base_r=19.0, hub_t=3.0, slot_r=(13.5, 15.6), slot_ang=[90, 210, 330], slot_half=8.0, n_screw=3),
       'widow': dict(P='widow_guard', base_r=13.0, hub_t=2.0, slot_r=(8.0, 9.5), slot_ang=[45, 135, 225, 315], slot_half=6.0, n_screw=4)}[which]
P = dict(fea.PARTS[CFG['P']], name=out)
if os.environ.get('FEA_H'):              # mesh size min,max (mm): coarser when the machine is short of memory
    P['h'] = tuple(map(float, os.environ['FEA_H'].split(',')))
# EST: M3 into the motor's aluminium threads, ~0.8 N m -> ~1.3 kN preload, PETG under it creeps to ~30 %: 400 N per screw.
# PETG on anodised aluminium mu ~0.3, one face only (the hub also grips the frame plate: real margin is up to 2x).
SCREW_N, MU = 400.0, 0.3
E, nu = P['E'], P['nu']
r_out = P['r_in'] + P['ring_t']

gmsh.initialize(); gmsh.option.setNumber('General.Terminal', 0); gmsh.option.setString('Geometry.OCCTargetUnit', 'MM')
v = [x for x in gmsh.model.occ.importShapes(step) if x[0] == 3]
if len(v) > 1:
    gmsh.model.occ.fragment(v[:1], v[1:])        # conformal mesh on the split faces (unzipped below)
gmsh.model.occ.synchronize()
gmsh.option.setNumber('Mesh.MeshSizeMin', P['h'][0]); gmsh.option.setNumber('Mesh.MeshSizeMax', P['h'][1]); gmsh.option.setNumber('Mesh.MeshSizeFromCurvature', 12)
gmsh.model.mesh.generate(3)
tags, xyz, _ = gmsh.model.mesh.getNodes(); idx = {t: i for i, t in enumerate(tags)}
_, en = gmsh.model.mesh.getElementsByType(4); T = np.vectorize(idx.get)(en.reshape(-1, 4)); gmsh.finalize()
X = xyz.reshape(-1, 3)
used = np.unique(T); remap = -np.ones(len(X), int); remap[used] = np.arange(len(used)); X = X[used]; T = remap[T]
n_split, n_tied = 0, 0
if len(v) > 1:   # unzip: right-half elements get their own copy of every split-face node except under the bolts
    left = X[T].mean(axis=1)[:, 1] > 0
    shared = np.intersect1d(np.unique(T[left]), np.unique(T[~left]))
    assert abs(X[shared, 1]).max() < 0.05, 'halves meet somewhere other than y = 0'
    near = [np.hypot(X[shared, 0] - bx, X[shared, 2] - bz) < 3.6 for bx, bz in BOLTS]
    for (bx, bz), nb in zip(BOLTS, near):
        assert nb.sum() >= 6, f'bolt at {bx},{bz} ties nothing'
    bolt = np.any(near, axis=0) if BOLTS else np.zeros(len(shared), bool)
    cut = shared[~bolt]; new = len(X) + np.arange(len(cut)); X = np.vstack([X, X[cut]])
    lut = np.arange(len(X)); lut[cut] = new
    T = np.vstack([T[left], lut[T[~left]]]); n_split, n_tied = len(shared), int(bolt.sum())
m = MeshTet(X.T, T.T)
left_el = (m.p[:, m.t].mean(axis=1)[1] > 0) if len(v) > 1 else np.ones(m.t.shape[1], bool)
e = ElementVector(ElementTetP2()); ib = Basis(m, e)
lam, mu_ = lame_parameters(E, nu); K = asm(linear_elasticity(lam, mu_), ib).tocsr()
print(f'{which}: {m.t.shape[1]} tets, {K.shape[0]} dofs, split nodes {n_split} ({n_tied} under bolts)', flush=True)
L = ib.doflocs; R = np.hypot(L[0], L[1]); TH = np.degrees(np.arctan2(L[1], L[0]))
under = (R <= CFG['base_r']) & (L[2] <= CFG['hub_t'] + 0.05)
comp = np.arange(K.shape[0]) % 3
dof_left = np.zeros(K.shape[0], bool)
dof_left[np.unique(ib.element_dofs[:, left_el])] = True
on_slot = np.zeros(K.shape[0], bool)                       # slot walls: within 0.3-0.4 of the kidney outline
r0, r1 = CFG['slot_r']; hr = 1.7; rm = (r0 + r1) / 2
for a in CFG['slot_ang']:
    da = ((TH - a + 180) % 360) - 180; end = CFG['slot_half'] + math.degrees(hr / r0)
    side = (np.abs(da) <= end + 0.5) & ((np.abs(R - (r0 - hr)) < 0.3) | (np.abs(R - (r1 + hr)) < 0.3))
    cap = (R > r0 - hr - 0.3) & (R < r1 + hr + 0.3) & (np.abs(np.abs(da) - CFG['slot_half']) * np.pi / 180 * rm > hr - 0.4) & (np.abs(da) <= end + 0.5)
    on_slot |= (side | cap) & (L[2] <= CFG['hub_t'] + 0.05)
HOLDS = {'clamped': np.nonzero(under)[0],
         'slipped': np.nonzero((under & (comp == 2)) | (on_slot & (comp < 2)))[0]}
print({k: len(h) for k, h in HOLDS.items()}, 'slot-wall dofs', int(on_slot.sum()), flush=True)
assert all(len(h) > 30 for h in HOLDS.values())

fmid = m.p[:, m.facets].mean(axis=1); bnd = m.boundary_facets()
res = {'tets': int(m.t.shape[1]), 'split_nodes': n_split, 'bolt_tied_nodes': n_tied, 'bolts_xz': BOLTS,
       'friction_N_per_screw_EST': SCREW_N * MU}
import time
loads = {}
for case, (phi, kind, F) in fea.GUARD_CASES(P['auw'], P['between']).items():
    a = math.radians(phi)
    rr = np.hypot(fmid[0], fmid[1]); ang = np.arctan2(fmid[1], fmid[0])
    sel = np.intersect1d(bnd, np.nonzero((abs(rr - r_out) < 0.2) & (abs(((ang - a) + np.pi) % (2 * np.pi) - np.pi) < math.radians(4))
                                         & (fmid[2] >= P['band'][0]) & (fmid[2] <= P['band'][1]))[0])
    assert sel.size, case
    area = Functional(lambda w: 1.0 + 0 * w.x[0]).assemble(FacetBasis(m, ElementTetP2(), facets=sel))
    d = np.array({'radial': (-math.cos(a), -math.sin(a), 0.0), 'tangential': (-math.sin(a), math.cos(a), 0.0), 'up': (0.0, 0.0, 1.0)}[kind])
    f = asm(LinearForm(lambda v, w: dot(d[:, None, None] * (F / area) * np.ones_like(w.x[0]), v)), FacetBasis(m, e, facets=sel))
    assert abs(np.linalg.norm([f[comp == k].sum() for k in range(3)]) - F) < 0.01 * F, 'load does not add up'
    loads[case] = f; res[case] = {'load_N': round(F, 1)}
pairs = np.zeros((0, 2), int)          # contact: (left dof, right dof) across the split, y (normal) components only
if len(v) > 1:
    dof_right = np.zeros(K.shape[0], bool); dof_right[np.unique(ib.element_dofs[:, ~left_el])] = True
    on = (abs(L[1]) < 0.05) & (comp == 1)
    lo, ro = np.nonzero(on & dof_left & ~dof_right)[0], np.nonzero(on & dof_right & ~dof_left)[0]
    dist, j_ = cKDTree(L[:, ro].T).query(L[:, lo].T)   # faces that meet nothing (the insert holes) stay free
    pairs = np.c_[lo, ro[j_]][dist < 1e-3]
    assert len(pairs) > 0.7 * min(len(lo), len(ro)) and len(np.unique(pairs[:, 1])) == len(pairs), 'split-face dofs do not pair up'
    print(f'contact pairs {len(pairs)} (left face {len(lo)}, right face {len(ro)})', flush=True)
KPEN = 1e4                             # N/mm per dof pair: stiff next to an element (~3e3), soft enough for CG

def penalty(active):
    a = pairs[active]; n = len(a)
    return coo_matrix((np.r_[np.full(2 * n, KPEN), np.full(2 * n, -KPEN)],
                       (np.r_[a[:, 0], a[:, 1], a[:, 0], a[:, 1]], np.r_[a[:, 0], a[:, 1], a[:, 1], a[:, 0]])), shape=K.shape).tocsr()

def solve(D, f):
    I = np.setdiff1d(np.arange(K.shape[0]), D)
    Xd = L[:, I]; c = comp[I]; B = np.zeros((len(I), 6))
    for k in range(3):
        B[c == k, k] = 1.0
    B[c == 0, 3], B[c == 1, 3] = -Xd[1, c == 0], Xd[0, c == 1]
    B[c == 1, 4], B[c == 2, 4] = -Xd[2, c == 1], Xd[1, c == 2]
    B[c == 0, 5], B[c == 2, 5] = Xd[2, c == 0], -Xd[0, c == 2]
    active = np.ones(len(pairs), bool); steps = 0
    for rnd in range(15):
        Kc = (K + penalty(active)).tocsr() if len(pairs) else K
        A = Kc[I][:, I].tocsr()
        # elasticity on thin printed walls: plain smoothed aggregation stalls (thousands of CG steps); energy-minimising
        # prolongation, a stronger strength test and a sparse coarse solve (coarsening stops ~15k) bring it to ~150
        ml = pyamg.smoothed_aggregation_solver(A, B=B, strength=('symmetric', {'theta': 0.02}), smooth=('energy', {'krylov': 'cg', 'maxiter': 3}),
                                               max_coarse=3000, coarse_solver='splu')
        it = [0]
        x, info = cg(A, f[I], M=ml.aspreconditioner(), rtol=1e-7, maxiter=6000, callback=lambda _: it.__setitem__(0, it[0] + 1))
        assert info == 0, 'solver did not converge'
        steps += it[0]; u = np.zeros(K.shape[0]); u[I] = x
        g = u[pairs[:, 0]] - u[pairs[:, 1]]              # left half is +y: g < 0 means the faces press together
        new = g < 0
        if not len(pairs) or np.array_equal(new, active):
            break
        active = new
    else:
        raise AssertionError('contact did not settle')
    return u, Kc, {'contact_rounds': rnd + 1, 'cg_steps': steps, 'split_faces_touching': round(float(active.mean()), 2) if len(pairs) else None,
                   'split_opens_mm': round(float(max(g.max(), 0)), 3) if len(pairs) else None}

for hold, D in HOLDS.items():
    for case, f in loads.items():
        t0 = time.time()
        u, Kc, info_ = solve(D, f)
        print(f'  {hold} {case}: {info_}, {time.time() - t0:.0f} s', flush=True)
        vm = fea.von_mises(ib, u, E, nu)
        def extra(U, hold=hold, D=D, u=u, f=f, Kc=Kc, info_=info_):
            th = np.arctan2(m.p[1], m.p[0]); ring = (np.hypot(m.p[0], m.p[1]) > P['r_in'] - 0.5) & (m.p[2] >= P['band'][0])
            o = {'ring_moves_toward_prop_mm': round(float((-(U[0] * np.cos(th) + U[1] * np.sin(th)))[ring].max()), 2), 'tip_gap_mm': P['tip_gap'], **info_}
            if hold == 'clamped':      # what the clamp has to hold, per half: in-plane force and twist about the motor axis
                r_ = Kc @ u - f
                tot = np.zeros(3)
                for nm, sh in ((('left', dof_left), ('right', ~dof_left)) if len(v) > 1 else (('guard', dof_left),)):
                    hd = np.intersect1d(D, np.nonzero(sh)[0]); hx, hy = hd[comp[hd] == 0], hd[comp[hd] == 1]
                    Fx, Fy = r_[hx].sum(), r_[hy].sum(); Mz = (L[0, hy] * r_[hy]).sum() - (L[1, hx] * r_[hx]).sum()
                    tot += (Fx, Fy, Mz)
                    o[f'clamp_{nm}'] = {'in_plane_N': round(float(math.hypot(Fx, Fy)), 1), 'twist_Nmm': round(float(Mz))}
                cap_F = CFG['n_screw'] * SCREW_N * MU; cap_M = cap_F * (2 / 3) * CFG['base_r']
                o['clamp_use_of_friction'] = round(float(math.hypot(tot[0], tot[1]) / cap_F + abs(tot[2]) / cap_M), 2)   # > 1: slips to the slot end
            return o
        res[case][hold] = fea.report(out, f'{hold} {case}', m, ib, u, vm, P, L[:, D], extra)
        print(case, hold, res[case][hold], flush=True)
        json.dump(res, open(os.path.join(fea.HERE, f'{out}-results.json'), 'w'), indent=1)
