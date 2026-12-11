"""Widow prop spacer (goes on the M2208 shaft with the prop). Measured 2026-12-04: 9.49 OD, 5.14 bore, ~3.0 thick
(thickness read off the side photo, not calipered).  ~/.cache/lidron-cad/bin/python prop_spacer.py"""
import trimesh

OD, BORE, T = 9.5, 5.3, 3.0   # bore opened from 5.14: printed holes come out ~0.15 small
m = trimesh.creation.annulus(r_min=BORE / 2, r_max=OD / 2, height=T, sections=180)
m.apply_translation([0, 0, T / 2])
assert m.is_watertight
m.export('prop-spacer.stl')
print('prop-spacer.stl', m.bounds.round(2).tolist())
