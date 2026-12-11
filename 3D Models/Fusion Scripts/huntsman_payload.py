# Huntsman payload carrier (Tarot 680 PRO). Runs inside Fusion via the add-in:
#   python3 run_in_fusion.py execute_code -code huntsman_payload.py
# Saves STEP/STL/preview into ../Huntsman/Printed Parts/Payload Carrier/ (HERE is set by run_in_fusion.py).
#
# One printed plate under the Tarot's two 10 mm payload rods (they hang on the frame's 4 vibration dampers), held by
# 6 printed rod clamps. Front to back it carries:
#   OAK-D      - (the original, 110 x 54.5 x 33) upside down at the front, looking forward and TILT deg down, bolted by
#                its back to a wall (2 x M4 in the ears + the 1/4-20 in the middle); USB-C up through the plate
#   Puck LITE  - on its side with the spin axis across the drone, so its scan sweeps front to back through the
#                ground straight under the drone (the landing spot). Its base bolts to a side wall (1/4-20 screw +
#                2 pins) and a printed strap round its top cap screws it to a saddle (outside the scan window).
#                Turned so the cable leaves up and forward at CABLE_ANG: the plug stays under the plate, clear of
#                the rod, and the cable goes up through a notch open to the plate's left edge: the cable is fixed at both
#                ends (LiDAR and interface box), so it has to slide in sideways. Velodyne's 0 deg mark (opposite the cable) points
#                down and back at the same angle.
#   battery    - 6S 5200 across the drone behind the wall, 2 x 20 mm straps threaded through tunnels in pads on the plate
#   interface box (under its own plate, 2 x M2.5 through its ears; connectors face back) and the 12 V step-down for the LiDAR (on top of the plate, between the rods)
# At 271 mm the plate is too long for the X2D's 256 mm bed, so it is cut across behind the battery (SPLIT_X) into the
# carrier and a separate interface-box plate. Each rides on the rods on its own clamps, so they need no joint.
# Print coords: the plate's top (the rod side) on the bed, everything else grows up (= down in flight). x forward.
# Flight coords = (x, -y, Z_PT - z). All mm. Frame numbers come from the online Tarot 680 PRO model (EST: measure
# the real rods); LiDAR numbers from Velodyne's datasheet; battery from the PowerHobby listing.
ROD_D, ROD_Y, ROD_Z = 10.0, 30.0, -34.85    # EST (model): payload rod diameter, distance off the centre line, axis height
DAMP_Z = -46.2                              # EST (model): lowest point of the damper clamps on the rods (x 68-78)
FIT = 0.3
PL_T, Z_PT = 4.0, -48.0                     # plate thickness; flight height of its top face (under the damper clamps)
INSERT_D, INSERT_L, SCREW_D = 3.6, 4.0, 2.9  # M2.5 heat-set inserts (same EST as Widow) and M2.5 clearance
# LiDAR top-cap strap: 2 x M2.5 x CAP_SCREW_L (lock + flat washer under the head) up through the strap's ears into inserts
# in the saddle's ends. Only M2.5 up to 20 mm is on hand. Heads face down, so they tighten with the carrier on the rods.
# The pull goes across the saddle's layers: snug them by hand, CAP_PULL_N each (about 0.1 Nm).
CAP_SCREW_L, CAP_WASHERS, CAP_SEAT_D, CAP_PULL_N = 16.0, 1.1, 6.4, 200.0
# Puck LITE (Velodyne datasheet 63-9229 / 63-9286): body, base height, optical centre above the base, pins, 1/4-20
LID_D, LID_H, LID_OPT = 103.3, 71.7, 37.8
PIN_SP, PIN_HOLE = 88.9, 4.0                # 2 pins on the 90 deg line, 5/32 in (3.97 mm) steel dowels pressed in
QTR_D = 6.6                                 # 1/4-20 clearance: 1/4-20 x 1/2 in screw from behind the wall
LID_GAP, LID_X0 = 2.0, -10.0                # gap under the plate (kept small: ground clearance); LiDAR's back edge (x)
CABLE_ANG, CONN = 45.0, 12.7                # cable leaves this far forward of straight up; plug sticks out this far (datasheet)
WALL_T, WALL_HW = 6.0, 50.5                 # side wall the base bolts to, half length along x
GUS_XS, GUS_T, GUS_D = (-40.0, 40.0), 5.0, 12.0   # 2 gussets on the wall's outer side
CAP_A, CAP_W, CAP_T, EAR, EAR_H = 64.0, 12.0, 4.0, 10.4, 6.0   # top-cap strap: centre from the base, width, ring, ear length, ear thickness
CAP_BOLT_X, CAP_GAP = 6.2, 4.0              # cap screws off the bore (head clears the ring); saddle stops this far short of the strap's ears, so the screws squeeze the cap (ears used to touch first: loose)
CABLE_W = 14.0                              # LiDAR cable notch, between the LiDAR wall and the camera wall, open to the left edge
# battery: PowerHobby 6S 5200 50C (listing: 133 x 43.5 x 49.5, 658 g), across the drone
BAT_L, BAT_W, BAT_H, BAT_FIT = 133.0, 43.5, 49.5, 1.0
BAT_X0 = -24.0                              # battery front face (x)
RAIL_T, RAIL_H, RAIL_HW = 2.4, 12.0, 36.0   # battery rails, RAIL_H above the strap pads
# Battery straps (20 mm velcro) thread through a tunnel in a pad under each end of the battery, front to back, and come
# out at its front and back faces. Widow's strap windows (strap round a bridge of plastic) snapped every time; here the
# strap turns round solid pad that the battery sits on, and the plate and pad bend along their layers.
STRAP_W, STRAP_Y = 22.0, 53.0                # tunnel width; straps centred this far off the centre line
TUNNEL_H, PAD_ROOF, PAD_SIDE = 2.2, 4.0, 3.0 # tunnel height (strap ~1.5 thick), roof over it (2.4 bent too much in FEA), pad wall each side
STRAP_N = 50.0                               # strap leg pull: hard cinch + landing (EST)
# plate outline: front part (LiDAR + camera), battery wings, back part (interface box)
PL_X_BACK, WING_X, WING_HW, FRONT_HW, BACK_HW = -185.0, (-10.0, -76.0), 70.0, 56.0, 58.0
SPLIT_X, SPLIT_GAP = -76.5, 1.0                # cut between the carrier and the interface-box plate
BED, BED_MARGIN = 256.0, 3.0                   # Bambu Lab X2D bed (main nozzle); room for a 3 mm brim
# Velodyne interface box (power in, Ethernet out, GPS). Ear holes MEASURED with calipers (3 Dec): 93.93 between them; the same
# caliper read 99.43 on our printed plate's 100.0, so 93.9-94.5 -> 94.2. The rest is still off drawing 50-6001 rev B (VLP-16 manual
# fig. C-1), which turned out not to be 1:1 for the holes (it gave 100): body 85 x 85, 31.7 tall, ears 108 tip to tip. EST.
# Ears across the drone, Ethernet/power/GPS face back, the sensor cable gland faces forward. Tighten the rear clamps'
# pinch screws before bolting the box on: it covers them.
IFB, IFB_EARS, IFB_HOLE_SP, IFB_HOLE_D = (85.0, 85.0, 31.7), 108.0, 94.2, SCREW_D   # (y, x, z); M2.5 x 16, washers both sides, nut on top
IFB_CABLE = 25.4                            # 1 in clear in front of the box (sensor cable gland) to the battery's back rail
CLAMP_X = (-112.0, -40.0, 56.0)             # clamps on each rod, clear of the dampers (x 66-80) and the cable slot
CL_L, CL_IN, CL_OUT, CL_TOP = 20.0, 7.5, 5.5, 2.5   # clamp length, wall toward the centre (pinch screw), outer wall, over the rod
# Each clamp pinches its rod (a grub screw on the carbon rod would crush it): the inner wall is slit at the rod axis and
# 1 x M2.5 x PINCH_LEN comes up through a hole in the carrier, sits in a pocket in the lower jaw, crosses the slit and
# screws into an insert pressed into the clamp's top. Tighten from under the carrier with everything fitted.
SLIT, PINCH_LEN, PINCH_HEAD = 1.0, 16.0, 5.2   # slit width; screw length; pocket for its head (4.5 mm socket head)
LANYARD_X, LANYARD_Y, LANYARD_D = -16.0, 9.0, 4.5   # 2 holes for a safety cord to the frame, near the payload's centre of mass
# OAK-D (Luxonis enclosure STEP, Reference Parts/camera-luxonis-oak-d.step; camera coords: x across, y up, z out of the
# lenses, origin = RGB lens axis). T-shaped: a 110 x 24 lens bar (ears) on top of a 50 wide stem that ends at y -42.5.
CAM_G, CAM_BACK, CAM_STEM_Y, CAM_STEM_FRONT = 0.115, -25.0, -42.5, 2.5   # Luxonis: 115 g; flat back face; stem end; stem front face
CAM_M4_X, CAM_QTR_Y, CAM_USB = 37.5, -18.0, (6.0, -3.26)   # 2 x M4 (VESA 75) at y 0 in the ears; 1/4-20 on the axis; USB-C on the stem end (x, z)
CAM_THREAD = 13.0                           # both threads are ~13 mm deep in the case
TILT, CAM_GAP = 10.0, 1.5                   # deg down: 10 sees above level in forward flight; stem end to the plate
CW_T, CW_HW, CW_Y1 = 5.0, 44.0, 8.0         # camera wall: thickness, half width, reaches camera y = 8 (past the M4 heads)
M4_D, M4_L, QTR_L = 4.5, 12.0, 12.7         # M4 x 12 and 1/4-20 x 1/2 in, socket heads behind the wall
R_L = LID_D / 2 + 0.15                      # strap/saddle bore
LIP_T = 2.0
# TPU bumpers (huntsman_lidar_bumper.py): 4 M2.5 inserts in the LiDAR wall's outer face and 4 in the plate, right of the LiDAR
BMP_WALL, BMP_WALL_DEEP = [(dx, z) for dx in (-44.0, 44.0) for z in (72.0, 88.0)], 5.0   # (x off the LiDAR axis, print z); hole depth in the 6 mm wall
BMP_PLATE, BMP_PLATE_Y = (8.0, 22.0, 42.0, 74.0), 42.35
# strength self-check: hard landing at G_LAND on the LiDAR wall, across the print layers
LID_G, BAT_G, G_LAND = 0.590, 0.658, 8.0
SIGMA_LAYER_MPA, SF_MIN = 15.0, 3.5

import adsk.core, adsk.fusion, math, os
cm = lambda mm: mm / 10.0
z_ax = PL_T + LID_GAP + LID_D / 2             # LiDAR axis, print z
x_c, yb = LID_X0 + LID_D / 2, -LID_H / 2         # LiDAR axis x; its base face (print y), centring it across the drone
a_c = math.radians(CABLE_ANG)
pin_d = ((PIN_SP / 2) * math.cos(a_c), (PIN_SP / 2) * math.sin(a_c))   # pins sit on the line square to the cable
wall_bot = z_ax + pin_d[1] + PIN_HOLE / 2 + 4
y_c = yb + CAP_A                               # strap centre (print y)
bat_x1 = BAT_X0 - BAT_W - BAT_FIT
IFB_X = bat_x1 - RAIL_T - IFB_CABLE - IFB[1] / 2   # box centre (x)
pad_h = TUNNEL_H + PAD_ROOF                    # battery sits this far above the plate, on the 2 pads
pad_y0, pad_y1 = STRAP_Y - STRAP_W / 2 - PAD_SIDE, STRAP_Y + STRAP_W / 2 + PAD_SIDE
cap_in = CAP_SCREW_L - CAP_WASHERS - EAR_H - CAP_GAP   # screw inside the saddle with the strap still open
cap_hole = cap_in + CAP_GAP + 2.0              # room for its tip with the strap pulled all the way in
cable_x = (x_c + WALL_HW + 1, x_c + WALL_HW + 1 + CABLE_W)
cl_w = ROD_D + FIT + CL_IN + CL_OUT
cl_h = (ROD_Z + ROD_D / 2 + CL_TOP) - Z_PT     # clamp height above the plate's top face
bore_z = ROD_Z - Z_PT                          # rod axis above the plate's top face (clamp coords)

assert Z_PT < DAMP_Z - 1.5 and Z_PT < ROD_Z - ROD_D / 2 - 1.5, 'plate runs into the dampers or rods'
assert ROD_Z + ROD_D / 2 + CL_TOP <= -25.2 - 1.5, 'clamps hit the bottom plate (its underside is at -25.2)'
assert all(abs(abs(x) - 73) > CL_L / 2 + 6 for x in CLAMP_X), 'a clamp sits on a damper'
assert bore_z - (ROD_D + FIT) / 2 >= INSERT_L + 2 + 1.5, 'clamp inserts run into the rod bore'
pinch_y = (ROD_D + FIT) / 2 + CL_IN / 2        # pinch screw off the rod axis, toward the centre
pinch_seat = cl_h - PINCH_LEN                  # its head sits this high in the lower jaw: tip flush with the clamp top
assert pinch_y - INSERT_D / 2 - (ROD_D + FIT) / 2 >= 1.5 and (ROD_D + FIT) / 2 + CL_IN - pinch_y - PINCH_HEAD / 2 >= 1.0, 'pinch screw: walls too thin'
assert cl_h - (bore_z + SLIT / 2) >= INSERT_L + 1 and 2.0 <= pinch_seat <= bore_z - SLIT / 2 - 4, 'pinch screw: jaws too thin for the insert or the head'
assert PINCH_LEN - (cl_h - INSERT_L - pinch_seat) >= 3, 'pinch screw: under 3 mm in the insert'
assert abs(LANYARD_X - BAT_X0) >= RAIL_T + LANYARD_D / 2 + 2 and abs(LANYARD_X - LID_X0) >= LANYARD_D / 2 + 2, 'lanyard holes hit the battery rail or the LiDAR'
assert ROD_Y - (ROD_D + FIT) / 2 - CL_IN - LANYARD_Y - LANYARD_D / 2 >= 2, 'lanyard holes under the clamps'
assert WALL_HW >= pin_d[0] + PIN_HOLE / 2 + 4, 'pin holes too close to the wall edge'
assert x_c - R_L - EAR >= BAT_X0 + RAIL_T + 1, 'LiDAR strap saddle runs into the battery rail'
assert LID_X0 >= BAT_X0 + RAIL_T + 2 and x_c - WALL_HW >= BAT_X0 + RAIL_T + 1, 'LiDAR or its wall runs into the battery strap'
assert cap_in >= INSERT_L, f'cap screw: only {cap_in:.1f} mm in its insert'
assert CAP_BOLT_X - CAP_SEAT_D / 2 >= CAP_T - 1.2 and EAR - CAP_BOLT_X >= CAP_SEAT_D / 2, 'cap screw washer cuts too far into the strap ring or hangs off the ear'
for d in range(5, 50):                         # saddle column d mm above the LiDAR axis, pulled off-centre across its layers
    w = R_L + EAR - math.sqrt(R_L**2 - d**2)
    sig = CAP_PULL_N * (1 + 6 * abs(w / 2 - (EAR - CAP_BOLT_X)) / w) / (w * CAP_W)
    assert SIGMA_LAYER_MPA / sig >= SF_MIN, f'saddle stress {sig:.1f} MPa'
assert z_ax - (LID_D / 2 + CONN) * math.cos(a_c) >= PL_T + 1, 'LiDAR plug hits the plate'
assert LID_H - 14.8 <= CAP_A - CAP_W / 2 and CAP_A + CAP_W / 2 <= LID_H - 1, 'strap must sit on the top cap, off the scan window'
assert min(EAR - CAP_BOLT_X, CAP_BOLT_X) - INSERT_D / 2 >= 2.4, 'strap saddle ears too small for the inserts'
assert WING_X[0] >= BAT_X0 + RAIL_T + 2 and WING_X[1] <= bat_x1 - RAIL_T - 2, 'battery wings too short for the rails'
assert pad_y0 >= ROD_Y + 2.6 + 1, 'strap pads run over the clamp screw counterbores'
assert pad_y1 <= WING_HW and pad_y1 >= BAT_L / 2, 'strap pads off the wing, or the battery end hangs off its pad'
assert x_c - WALL_HW >= WING_X[0] + 1 and LID_X0 >= WING_X[0] and y_c + CAP_W / 2 <= pad_y0 - 2, 'LiDAR, its wall or saddle runs into a strap pad'
# plate + pad between the tunnel mouths: strap pulls at each mouth, battery pushes over its depth (along the layers)
t0, t1 = PL_T - (PL_T + pad_h) / 2, PL_T + TUNNEL_H - (PL_T + pad_h) / 2
w_pad = ((STRAP_W + 2 * PAD_SIDE) * (PL_T + pad_h)**3 / 12 - STRAP_W * (t1**3 - t0**3) / 3) / ((PL_T + pad_h) / 2)
sigma_pad = STRAP_N * (BAT_W + BAT_FIT) / 4 / w_pad
assert SIGMA_LAYER_MPA / sigma_pad >= SF_MIN, f'strap pad stress {sigma_pad:.1f} MPa'
assert IFB_X + IFB[1] / 2 <= bat_x1 - RAIL_T - 25.4 + 1e-6, 'no 1 in cable room in front of the interface box'
assert PL_X_BACK <= IFB_X - IFB[1] / 2 - 2 and BACK_HW >= IFB_EARS / 2 + 2, 'interface box does not fit on its plate'
assert IFB_HOLE_SP / 2 - IFB_HOLE_D / 2 - 3.5 >= ROD_Y + (ROD_D + FIT) / 2 + CL_OUT, 'interface box bolt heads run into the rod clamps'
assert SPLIT_X + SPLIT_GAP / 2 <= bat_x1 - RAIL_T - 2 and WING_X[1] >= SPLIT_X + SPLIT_GAP / 2, 'cut must leave 2 mm behind the back rail, wings on the carrier'
assert all(abs(x - SPLIT_X) >= CL_L / 2 + 6 for x in CLAMP_X), 'a clamp straddles the cut'
# LiDAR wall: the sensor's weight under a hard landing bends the wall root (layers run across it)
M = LID_G * 9.81 * G_LAND * (LID_H / 2)
sigma_wall = M / (2 * WALL_HW * WALL_T**2 / 6)
assert SIGMA_LAYER_MPA / sigma_wall >= SF_MIN, f'LiDAR wall stress {sigma_wall:.1f} MPa'
# camera pose (print coords): upside down and tilted, so its y runs (-sin, 0, cos), its z (forward) (cos, 0, sin), its x = print y
t_ = math.radians(TILT); s_, c_ = math.sin(t_), math.cos(t_)
cxz = lambda O, y, z: (O[0] - y * s_ + z * c_, O[1] + y * c_ + z * s_)        # camera (y, z) -> print (x, z)
O0 = cxz((0, 0), CW_Y1, CAM_BACK - CW_T)                                       # wall's lowest back corner, camera at the origin
x_lim = max(LID_X0 + LID_D, x_c + R_L + EAR) + 1.5                             # ahead of the LiDAR and its strap saddle
cam_O = (x_lim - O0[0], PL_T + CAM_GAP - cxz((0, 0), CAM_STEM_Y, CAM_BACK)[1])  # stem's back edge CAM_GAP off the plate
cP = lambda y, z: cxz(cam_O, y, z)
assert cP(CAM_STEM_Y, CAM_STEM_FRONT)[1] >= PL_T + CAM_GAP, 'camera stem runs into the plate'
assert M4_L - CW_T >= 6 and QTR_L - CW_T >= 6 and max(M4_L, QTR_L) - CW_T <= CAM_THREAD - 1, 'camera screws: too short or bottoming out'
assert CW_HW >= CAM_M4_X + M4_D / 2 + 4 and CW_Y1 >= M4_D / 2 + 3.5, 'camera wall too small round the M4 holes'
sigma_cam = CAM_G * 9.81 * G_LAND * cam_O[1] / (2 * CW_HW * CW_T**2 / 6)      # hard landing pushing the camera fore-aft
assert SIGMA_LAYER_MPA / sigma_cam >= SF_MIN, f'camera wall stress {sigma_cam:.1f} MPa'

for d in [d for d in app.documents if d.name.startswith('Huntsman payload')]:
    d.close(False)
doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
doc.name = 'Huntsman payload carrier'
des = adsk.fusion.Design.cast(app.activeProduct)
des.designType = adsk.fusion.DesignTypes.DirectDesignType
root = des.rootComponent
NEW, JOIN, CUT = (adsk.fusion.FeatureOperations.NewBodyFeatureOperation,
                  adsk.fusion.FeatureOperations.JoinFeatureOperation,
                  adsk.fusion.FeatureOperations.CutFeatureOperation)
V = lambda mm: adsk.core.ValueInput.createByReal(cm(mm))

def part(name):
    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    occ.component.name = name
    return occ

def sketch(comp, plane, off=0.0):
    base = {'xy': comp.xYConstructionPlane, 'xz': comp.xZConstructionPlane, 'yz': comp.yZConstructionPlane}[plane]
    if off:
        pi = comp.constructionPlanes.createInput(); pi.setByOffset(base, V(off)); base = comp.constructionPlanes.add(pi)
    return comp.sketches.add(base)

def pt(sk, x, y, z):
    return sk.modelToSketchSpace(adsk.core.Point3D.create(cm(x), cm(y), cm(z)))

def circle(sk, c, d):
    sk.sketchCurves.sketchCircles.addByCenterRadius(pt(sk, *c), cm(d / 2)); return sk

def poly(sk, pts):
    L = sk.sketchCurves.sketchLines
    for i in range(len(pts)):
        L.addByTwoPoints(pt(sk, *pts[i]), pt(sk, *pts[(i + 1) % len(pts)]))
    return sk

def box_xy(sk, x0, y0, x1, y1, z):
    return poly(sk, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)])

def extrude(comp, sk, op, h=None, sym=None, body=None):
    profs = adsk.core.ObjectCollection.create()
    for p in sk.profiles:
        profs.add(p)
    inp = comp.features.extrudeFeatures.createInput(profs, op)
    if sym:
        inp.setSymmetricExtent(V(sym), True)
    else:
        inp.setDistanceExtent(False, V(h))
    if body:
        inp.participantBodies = [body]
    return comp.features.extrudeFeatures.add(inp)

def combine(comp, target, tools, op):
    coll = adsk.core.ObjectCollection.create()
    for t in tools:
        coll.add(t)
    ci = comp.features.combineFeatures.createInput(target, coll); ci.operation = op
    comp.features.combineFeatures.add(ci)

def merge(comp):
    bodies = list(comp.bRepBodies)
    if len(bodies) > 1:
        combine(comp, bodies[0], bodies[1:], JOIN)
    return comp.bRepBodies.item(0)

# ---- carrier
car_occ = part('payload carrier'); c = car_occ.component
xf = cP(CAM_STEM_Y, CAM_STEM_FRONT)[0] + LIP_T                 # plate front end: just past the camera stem
outline = [(xf, -FRONT_HW), (xf, FRONT_HW), (WING_X[0], FRONT_HW), (WING_X[0], WING_HW), (WING_X[1], WING_HW),
           (WING_X[1], BACK_HW), (PL_X_BACK, BACK_HW), (PL_X_BACK, -BACK_HW), (WING_X[1], -BACK_HW),
           (WING_X[1], -WING_HW), (WING_X[0], -WING_HW), (WING_X[0], -FRONT_HW)]
body = extrude(c, poly(sketch(c, 'xy'), [(x, y, 0) for x, y in outline]), NEW, PL_T).bodies.item(0)
extrude(c, box_xy(sketch(c, 'xy', PL_T), x_c - WALL_HW, yb - WALL_T, x_c + WALL_HW, yb, PL_T), JOIN, wall_bot - PL_T, body=body)   # LiDAR side wall
for gx in GUS_XS:                                              # gussets on the wall's outer side
    sk = poly(sketch(c, 'yz'), [(0, yb - WALL_T + 0.5, PL_T - 0.5), (0, yb - WALL_T - GUS_D, PL_T - 0.5), (0, yb - WALL_T + 0.5, z_ax)])
    g = extrude(c, sk, NEW, sym=GUS_T).bodies.item(0)
    mi = adsk.core.Matrix3D.create(); mi.translation = adsk.core.Vector3D.create(cm(x_c + gx), 0, 0)
    coll = adsk.core.ObjectCollection.create(); coll.add(g)
    m = c.features.moveFeatures.createInput2(coll); m.defineAsFreeMove(mi); c.features.moveFeatures.add(m)
body = merge(c)
sk = sketch(c, 'xz')                                           # 1/4-20 screw and the 2 pins through the wall (before the saddle exists)
circle(sk, (x_c, 0, z_ax), QTR_D)
for k in (-1, 1):
    circle(sk, (x_c + k * pin_d[0], 0, z_ax + k * pin_d[1]), PIN_HOLE)
extrude(c, sk, CUT, sym=2 * (-yb + WALL_T + 1), body=body)
# top-cap strap saddle: a block ending CAP_GAP short of the LiDAR axis with the cap's half-circle cut out
sad = extrude(c, box_xy(sketch(c, 'xy', PL_T), x_c - R_L - EAR, -CAP_W / 2, x_c + R_L + EAR, CAP_W / 2, PL_T), NEW, z_ax - CAP_GAP - PL_T).bodies.item(0)
extrude(c, circle(sketch(c, 'xz'), (x_c, 0, z_ax), 2 * R_L), CUT, sym=CAP_W + 2, body=sad)
mi = adsk.core.Matrix3D.create(); mi.translation = adsk.core.Vector3D.create(0, cm(y_c), 0)
coll = adsk.core.ObjectCollection.create(); coll.add(sad)
m = c.features.moveFeatures.createInput2(coll); m.defineAsFreeMove(mi); c.features.moveFeatures.add(m)
sk = sketch(c, 'xy', PL_T)
for x0 in (BAT_X0 + RAIL_T, bat_x1):                           # battery rails, front and back
    box_xy(sk, x0 - RAIL_T, -RAIL_HW, x0, RAIL_HW, PL_T)
extrude(c, sk, JOIN, pad_h + RAIL_H, body=body)
sk = sketch(c, 'xy', PL_T)
for sy in (-1, 1):                                             # strap pads: the battery's ends sit on them
    box_xy(sk, bat_x1, sy * pad_y0, BAT_X0, sy * pad_y1, PL_T)
extrude(c, sk, JOIN, pad_h, body=body)
# camera wall: the camera's flat back bolts to its front face; it runs from the plate down past the M4 ears
up = lambda p, z: (p[0] - (z - p[1]) * s_ / c_, z)               # slide along the wall (camera y) to print height z
wall = [cP(CW_Y1, CAM_BACK), cP(CW_Y1, CAM_BACK - CW_T)]
wall += [up(wall[1], PL_T / 2), up(wall[0], PL_T / 2)]
assert cable_x[1] <= up(wall[1], PL_T)[0] - 2, 'LiDAR cable notch runs under the camera wall'
extrude(c, poly(sketch(c, 'xz'), [(x, 0, z) for x, z in wall]), NEW, sym=2 * CW_HW)
body = merge(c)
for (y_, cy), d in (((-CAM_M4_X, 0.0), M4_D), ((CAM_M4_X, 0.0), M4_D), ((0.0, CAM_QTR_Y), QTR_D)):
    a, b_ = cP(cy, CAM_BACK + 1), cP(cy, CAM_BACK - CW_T - 1)
    hole = c.bRepBodies.add(adsk.fusion.TemporaryBRepManager.get().createCylinderOrCone(
        adsk.core.Point3D.create(cm(a[0]), cm(y_), cm(a[1])), cm(d / 2), adsk.core.Point3D.create(cm(b_[0]), cm(y_), cm(b_[1])), cm(d / 2)))
    combine(c, body, [hole], CUT)
usb = cP(CAM_STEM_Y, CAM_USB[1])
sk = sketch(c, 'xy', -1)
box_xy(sk, usb[0] - 7, -14, usb[0] + 7, 14, -1)                # USB-C window (and the barrel jack's, so either way round works)
poly(sk, [(x, y, -1) for x, y in ((x_c + 30, yb - 1), (cable_x[0], yb - 1), (cable_x[0], -FRONT_HW - 1), (cable_x[1], -FRONT_HW - 1),
                                  (cable_x[1], yb + 14), (cable_x[1] - 5, yb + 19), (x_c + 30, yb + 19))])   # LiDAR cable: over the plug, then out to the left edge
extrude(c, sk, CUT, PL_T + 2, body=body)
sk = sketch(c, 'xy', PL_T)
for sy in (-1, 1):
    box_xy(sk, bat_x1 - 1, sy * (STRAP_Y - STRAP_W / 2), BAT_X0 + 1, sy * (STRAP_Y + STRAP_W / 2), PL_T)
extrude(c, sk, CUT, TUNNEL_H, body=body)                       # strap tunnels through the pads, front to back (22 mm bridge on top)
sk = sketch(c, 'xy', z_ax - CAP_GAP - cap_hole)
for k in (-1, 1):
    circle(sk, (x_c + k * (R_L + CAP_BOLT_X), y_c, z_ax - CAP_GAP - cap_hole), INSERT_D)
extrude(c, sk, CUT, cap_hole + 1, body=body)                   # strap inserts, pressed into the saddle's ends
sk = sketch(c, 'xy', -1)
for x in CLAMP_X:
    for sy in (-1, 1):
        for dx in (-6, 6):
            circle(sk, (x + dx, sy * ROD_Y, -1), SCREW_D)
for sy in (-1, 1):
    circle(sk, (LANYARD_X, sy * LANYARD_Y, -1), LANYARD_D)     # safety cord
    circle(sk, (IFB_X, sy * IFB_HOLE_SP / 2, -1), IFB_HOLE_D)   # interface box ears
extrude(c, sk, CUT, PL_T + 2, body=body)                       # M2.5 x 6 up through the plate into the clamps
sk = sketch(c, 'xy', -1)
for x in CLAMP_X:
    for sy in (-1, 1):
        circle(sk, (x, sy * (ROD_Y - pinch_y), -1), PINCH_HEAD + 0.4)   # pinch screw goes in (head and key) through here
extrude(c, sk, CUT, PL_T + 13, body=body)
for x in CLAMP_X:                                              # counterbores; the interface box sits flat on the back ones, so those swallow the whole 2.5 mm head
    cb = 2.6 if x == CLAMP_X[0] else 1.8
    sk = sketch(c, 'xy', PL_T - cb)
    for sy in (-1, 1):
        for dx in (-6, 6):
            circle(sk, (x + dx, sy * ROD_Y, PL_T - cb), 5.2)
    extrude(c, sk, CUT, cb + 12, body=body)                    # the LiDAR saddle's foot covers the front right clamp: the holes go on through it
for dx, z in BMP_WALL:                                         # bumper inserts, pressed in from the wall's outer face
    hole = c.bRepBodies.add(adsk.fusion.TemporaryBRepManager.get().createCylinderOrCone(
        adsk.core.Point3D.create(cm(x_c + dx), cm(yb - WALL_T - 1), cm(z)), cm(INSERT_D / 2),
        adsk.core.Point3D.create(cm(x_c + dx), cm(yb - WALL_T + BMP_WALL_DEEP), cm(z)), cm(INSERT_D / 2)))
    combine(c, body, [hole], CUT)
sk = sketch(c, 'xy', -1)
for x in BMP_PLATE:                                            # bumper inserts through the plate, pressed in from the rod side
    circle(sk, (x, BMP_PLATE_Y, -1), INSERT_D)
extrude(c, sk, CUT, PL_T + 2, body=body)
extrude(c, box_xy(sketch(c, 'xy', -1), SPLIT_X - SPLIT_GAP / 2, -WING_HW - 5, SPLIT_X + SPLIT_GAP / 2, WING_HW + 5, -1), CUT, PL_T + 2, body=body)
assert c.bRepBodies.count == 2, 'the cut did not leave two pieces'
carrier, ifb_plate = sorted(c.bRepBodies, key=lambda b: -b.boundingBox.maxPoint.x)
carrier.name, ifb_plate.name = 'payload carrier', 'interface box plate'

# ---- LiDAR strap: lower half ring round the top cap, ears bolted up through the saddle (carrier coords)
st_occ = part('lidar strap'); c = st_occ.component
st = extrude(c, circle(sketch(c, 'xz'), (x_c, 0, z_ax), 2 * (R_L + CAP_T)), NEW, sym=CAP_W).bodies.item(0)
ears = extrude(c, box_xy(sketch(c, 'xy', z_ax), x_c - R_L - EAR, -CAP_W / 2, x_c + R_L + EAR, CAP_W / 2, z_ax), NEW, EAR_H).bodies.item(0)
combine(c, st, [ears], JOIN)
st = c.bRepBodies.item(0)
extrude(c, box_xy(sketch(c, 'xy', PL_T - 10), x_c - R_L - EAR - 2, -CAP_W, x_c + R_L + EAR + 2, CAP_W, PL_T - 10), CUT, z_ax - PL_T + 10, body=st)   # keep the lower half
extrude(c, circle(sketch(c, 'xz'), (x_c, 0, z_ax), 2 * R_L), CUT, sym=CAP_W + 2, body=st)
sk = sketch(c, 'xy', z_ax - 1)
for k in (-1, 1):
    circle(sk, (x_c + k * (R_L + CAP_BOLT_X), 0, z_ax - 1), SCREW_D)
extrude(c, sk, CUT, EAR_H + 2, body=st)                        # the 2 cap screws
sk = sketch(c, 'xy', z_ax + EAR_H)
for k in (-1, 1):
    circle(sk, (x_c + k * (R_L + CAP_BOLT_X), 0, z_ax + EAR_H), CAP_SEAT_D)
extrude(c, sk, CUT, 20, body=st)                               # flat seat for each washer, shaved off the ring's side
mi = adsk.core.Matrix3D.create(); mi.translation = adsk.core.Vector3D.create(0, cm(y_c), 0)
coll = adsk.core.ObjectCollection.create(); coll.add(st)
m = c.features.moveFeatures.createInput2(coll); m.defineAsFreeMove(mi); c.features.moveFeatures.add(m)
strap = c.bRepBodies.item(0); strap.name = 'lidar strap'

# ---- rod clamp (clamp coords: plate face at z = 0, rod along x at y = 0, z = bore_z; outer side +y)
cl_occ = part('rod clamp'); c = cl_occ.component
y_in, y_out = -((ROD_D + FIT) / 2 + CL_IN), (ROD_D + FIT) / 2 + CL_OUT
cl = extrude(c, box_xy(sketch(c, 'xy'), -CL_L / 2, y_in, CL_L / 2, y_out, 0), NEW, cl_h).bodies.item(0)
extrude(c, circle(sketch(c, 'yz'), (0, 0, bore_z), ROD_D + FIT), CUT, sym=CL_L + 2, body=cl)
sk = sketch(c, 'xy')
for dx in (-6, 6):
    circle(sk, (dx, 0, 0), INSERT_D)
extrude(c, sk, CUT, INSERT_L + 2.0, body=cl)                   # inserts for the plate screws (takes up to 6 mm long ones)
zs = bore_z - SLIT / 2
extrude(c, box_xy(sketch(c, 'xy', zs), -CL_L / 2 - 1, y_in - 1, CL_L / 2 + 1, 0, zs), CUT, SLIT, body=cl)   # slit: inner wall, at the rod axis
extrude(c, circle(sketch(c, 'xy', -1), (0, -pinch_y, -1), PINCH_HEAD), CUT, pinch_seat + 1, body=cl)       # head pocket, from below
extrude(c, circle(sketch(c, 'xy', pinch_seat), (0, -pinch_y, pinch_seat), SCREW_D), CUT, zs - pinch_seat, body=cl)   # through the lower jaw
extrude(c, circle(sketch(c, 'xy', zs), (0, -pinch_y, zs), INSERT_D), CUT, cl_h - zs + 1, body=cl)   # insert, pressed in from the top
clamp = c.bRepBodies.item(0); clamp.name = 'rod clamp'

# the real camera's fit against the carrier is checked outside Fusion (STEP import + interference passes the add-in's 30 s): FEA/camera_fit.py

OUT = os.path.join(HERE, '..', 'Huntsman', 'Printed Parts', 'Payload Carrier')
os.makedirs(OUT, exist_ok=True)
em = des.exportManager
res = {'wall_stress_MPa': round(sigma_wall, 2), 'camera_wall_stress_MPa': round(sigma_cam, 2), 'cam_origin_print_xz': [round(v, 2) for v in cam_O], 'strap_pad_stress_MPa': round(sigma_pad, 2), 'cap_screw_in_saddle_mm': round(cap_in, 2), 'cable_notch_x': [round(v, 2) for v in cable_x], 'battery_lowered_mm': pad_h, 'wall_sf': round(SIGMA_LAYER_MPA / sigma_wall, 1),
       'lidar_axis_flight_z': round(Z_PT - z_ax, 2), 'lidar_bottom_flight_z': round(Z_PT - z_ax - LID_D / 2, 2),
       'battery_x': [BAT_X0, round(bat_x1, 2)], 'plate_front_x': round(xf, 2), 'clamp_h': round(cl_h, 2),
       'lidar_axis_x': x_c, 'ifb_x': round(IFB_X, 2), 'ifb_front_gap_mm': round(bat_x1 - RAIL_T - IFB_X - IFB[1] / 2, 2), 'lidar_base_print_y': yb, 'strap_print_y': y_c}
for name, occ, bd in (('payload-carrier', car_occ, carrier), ('interface-box-plate', car_occ, ifb_plate), ('rod-clamp', cl_occ, clamp), ('lidar-strap', st_occ, strap)):
    assert bd.lumps.count == 1 and occ.component.bRepBodies.count == (2 if occ is car_occ else 1), f'{name} is not one solid'
    if name != 'interface-box-plate':  # the carrier's STEP holds both plates (the assembly uses these mounting coords)
        em.execute(em.createSTEPExportOptions(os.path.join(OUT, f'{name}.step'), occ.component))
    if name in ('rod-clamp', 'lidar-strap'):   # clamp on its end (rod hole up); strap flat on its side
        R = adsk.core.Matrix3D.create()
        R.setToRotation(math.radians(-90), adsk.core.Vector3D.create(0, 1, 0) if name == 'rod-clamp' else adsk.core.Vector3D.create(1, 0, 0), adsk.core.Point3D.create(0, 0, 0))
        coll = adsk.core.ObjectCollection.create(); coll.add(bd)
        mi = occ.component.features.moveFeatures.createInput2(coll); mi.defineAsFreeMove(R); occ.component.features.moveFeatures.add(mi)
        bd = occ.component.bRepBodies.item(0)
    o = em.createSTLExportOptions(bd, os.path.join(OUT, f'{name}.stl'))
    o.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementHigh
    em.execute(o)
    bb = bd.boundingBox
    res[name] = {'volume_cm3': round(bd.physicalProperties.volume, 2),
                 'bbox_mm': [round((bb.maxPoint.x - bb.minPoint.x) * 10, 1), round((bb.maxPoint.y - bb.minPoint.y) * 10, 1), round((bb.maxPoint.z - bb.minPoint.z) * 10, 1)]}
    assert max(res[name]['bbox_mm'][:2]) <= BED - 2 * BED_MARGIN and res[name]['bbox_mm'][2] <= 256, f'{name} does not fit the X2D'
T = adsk.core.Matrix3D.create(); T.translation = adsk.core.Vector3D.create(cm(0), cm(110), 0); cl_occ.transform = T   # picture only
des.activateRootComponent(); app.userInterface.activeSelections.clear()
for occ in (car_occ, cl_occ, st_occ):
    for s in occ.component.sketches:
        s.isVisible = False
    for p in occ.component.constructionPlanes:
        p.isLightBulbOn = False
vp = app.activeViewport
cam = vp.camera; cam.viewOrientation = adsk.core.ViewOrientations.IsoTopRightViewOrientation; cam.isFitView = True; vp.camera = cam
vp.saveAsImageFile(os.path.join(OUT, 'payload-carrier-preview.png'), 1200, 800)
res
