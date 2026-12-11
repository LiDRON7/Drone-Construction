# Huntsman: components, sizes and weights

Huntsman is the Tarot 680 PRO hexacopter that carries the LiDAR, flown as a **hexa X (PX4 airframe 6001)**. The
front is the gap between two arms that the two payload rods under the frame point at. The camera looks out of it,
and the Pixhawk and GPS arrows point the same way.

The LiDAR is the **Velodyne Puck LITE** (590 g). Some team docs and issues call it the VLP-16; the Puck LITE is the
lighter version of the VLP-16, same size, same data and driver.

Sizes are mm, weights g. The frame numbers come from an online Tarot 680 PRO model
(`Reference Parts/frame-tarot-680-pro.step`), not calipers yet, so they are EST until measured. The full-drone model
(`Fusion Scripts/huntsman_full_drone.py`) uses these numbers.

## Bought parts

| Part | Where it sits | Size | Weight |
|---|---|---|---|
| Velodyne Puck LITE | payload carrier, front, on its side (top facing right), cable up and forward | 103.3 across x 71.7 (datasheet) | 590 (datasheet) |
| Velodyne interface box | under the interface-box plate (behind the carrier), 2 x M2.5 x 16 through its ears; Ethernet/power/GPS face back | ear holes **94.2** apart (calipers, 3 Dec); 85 x 85 x 31.7, ears 108 tip to tip (Velodyne drawing 50-6001, EST) | 80 (EST) |
| 12 V step-down for the LiDAR (6S in, 3 A out) | top of the interface-box plate, between the rods, velcro | 45 x 26 x 14 (EST) | 25 (EST) |
| PowerHobby 6S 5200 mAh 50C LiPo | carrier, across the drone behind the LiDAR, on 2 pads, 2 straps through tunnels in them | 133 x 43.5 x 49.5 (listing) | 658 (listing) |
| Luxonis OAK-D camera (the original, T-shaped) | bolted by its back to the wall on the carrier's front, 10° down, **upside down** (USB-C on top, cable straight up through the plate; the driver turns the image) | 110 x 54.5 x 33 (Luxonis enclosure STEP, `Reference Parts/camera-luxonis-oak-d.step`) | 115 (Luxonis) |
| Pixhawk 6X Mini | top plate, centre, on its foam, arrow forward | 72.8 x 43.4 x 31 (spec) | **54.49** |
| Raspberry Pi 5 in its case, with cooler | top plate, right | 85 x 56 x 20 (EST) | **99.92** |
| Holybro H-RTK F9P Helical | on the metal GPS stand, top plate, back left | module **53.86** long | **57.25** |
| Metal GPS stand (same as Widow's) | top plate, back left | module sits **170** above the plate; base 22 x 25 and 5 mm rod (EST) | 30 (EST) |
| SiK 915 MHz telemetry radio | top plate, front left | 53 x 28 x 10.7 (EST) | 15 (EST) |
| RadioLink R9DS receiver | top plate, front right | 43 x 24 x 15 (spec) | **12.53** |
| Holybro PM02D | top plate, back | 20 x 16 x 10 (EST) | 20 (EST) |
| Pi power board, Yahboom YB-MPP01 (CAD still has the old step-down) | top plate, back right | 65 x 56 x 14 (spec) | 32 (spec) |
| Tarot 4108 380 KV motor (x6), Aikon AK8 80A ESC (x6), 1355 props | arms | | 90 each; ESC 50 each (EST); prop 30 each (EST) |

## Frame (Tarot 680 PRO, from the online model)

| What | Size |
|---|---|
| Top and bottom plates | 195 across; the bottom plate is also the power board |
| Motors | about 690 apart across |
| Payload rods | 2 x 10 mm carbon, 60 apart, 280 long, running fore-aft, on 4 dampers; rod centres 35 below the top plate's underside |
| Skids | 245 below the top plate's underside |

## Printed parts (weights as sliced for the Bambu Lab X2D)

The payload carrier, its rod clamps and the LiDAR strap are **PAHT-CF**: they touch the LiDAR (8 W) and sit next to
the 6S battery in the sun, and PETG-CF goes soft at about 70 °C and slowly lets screws loosen. PAHT-CF takes far more
heat and holds screws better. Dry it before printing (it soaks up water fast here). Propeller guards are **PETG**
(they have to bend, not snap).

| Part | Material | Weight | Holds | Fixed by |
|---|---|---|---|---|
| Payload carrier | PAHT-CF | 185 | LiDAR, battery, camera | 4 rod clamps |
| Interface-box plate | PAHT-CF | 37 | interface box, 12 V step-down | 2 rod clamps (the back pair) |
| LiDAR strap | PAHT-CF | 7.4 | the LiDAR's top cap | 2 x M2.5 x 16 from below (lock + flat washer under the head) through its ears into 2 inserts in the carrier's saddle |
| Rod clamp (x6) | PAHT-CF | 6.3 each | the carrier and the interface-box plate, on the payload rods | 2 x M2.5 x 6 up through the carrier into 2 inserts; 1 x M2.5 x 16 pinch screw (below) |
| Propeller guard (x6, 2 halves each) | PETG | ~92 each (EST: V3 not sliced yet) | one 13" prop each | its hub sits under the motor: the motor's 3 screws (3 mm longer than stock) hold both halves; halves joined by 3 x M2.5 x 12 into 3 inserts in the right half (2 in the keel at the ring's outer point, 1 in the cross bar) |

**Print the fit test first** (none of Huntsman's numbers are checked on the real drone yet):
`Payload Carrier/Fit Test/huntsman-fit-test.gcode.3mf`, PLA on the textured PEI plate (55 °C), 157 g, 5 h 14 min
(`huntsman-fit-test-nozzle2.gcode.3mf` is the same plate on the X2D's second nozzle, external spool, 152 g, 8 h 13 min). It holds pieces cut out of the real
carrier (`cut_pieces.py`), so every hole is where the final part has it: the battery bay (rails, one strap pad and
tunnel, the clamp holes), the LiDAR wall + saddle (1/4-20, pins, cable slot, cap bore, cap bolts), the camera wall
(OAK-D M4s and 1/4-20), a strip of the interface-box plate (ear holes, clamp holes), 2 rod clamps and the LiDAR strap.
Check: clamps slide on the rods and pinch; the strip hangs on the rods and the box's ears line up; the battery drops
between the rails and the strap threads; the LiDAR's pins and screw go in and the strap closes round the cap; the
camera bolts on. `Fit Test/paht-cf-clamp-check.gcode.3mf` (1 rod clamp + 1 Widow foot in PAHT-CF, 1 h 20 min) checks
the clamps in the real material.

**What the PLA fit test found (2 Dec):** everything fit except the LiDAR's cable, which is fixed at both ends and could
not go through the closed slot, and the strap, which stayed loose. The slot is now a 14 mm notch open to the carrier's
left edge, so the cable slides in sideways. The strap's ears used to touch the saddle before the ring gripped; the
saddle now stops 4 mm short, so the screws squeeze the cap. The saddle's foot also covered the front right rod clamp's
2 screws; their holes now go on through it. The fit-test pieces are still the old version, and the cuts
in `cut_pieces.py` are for the old sizes.

Then the final parts, dry PAHT-CF (Bambu PAHT-CF X2D preset: 290 °C, Engineering plate 100 °C with glue, 60 °C
chamber; 6 walls, 40 % gyroid, no supports): `payload-carrier.gcode.3mf`, 2 plates: 1 is the carrier
(185 g, 8 h 39 min), 2 is the interface-box plate, LiDAR strap and 6 rod clamps (81 g, 4 h 22 min). Each guard half fills a plate
(`propeller-guard-left.gcode.3mf`, `propeller-guard-right.gcode.3mf`, print each 6 times). Those are still V2: slice
the V3 projects `propeller-guard-left.3mf` / `propeller-guard-right.3mf` (same settings, not sliced) before printing.

`Printed Parts/Propeller Guard/propeller-guard-big-v1.stl` (one piece) and `propeller-guard-split-s2v2-body1/2.stl` (the
same guard split in two, from the Drive) are Daniel's Big Guard V1, drawn outside these scripts: 364 x 236 x 70 mm,
283 cm³, about 239 g a guard in PLA. Not used: V2 below takes its big tip gap at a third of the weight (FEA below).

**Rod clamps.** Each one pinches its rod instead of pressing a grub screw into it (a grub screw crushes carbon tube).
The clamp's inner wall is slit at the rod's height. An M2.5 x 16 goes up through the hole in the carrier next to the
clamp, sits in a pocket in the clamp, crosses the slit and screws into an insert pressed into the clamp's top, so you
can tighten it with everything fitted. Its tip ends flush with the clamp top (2 mm under the frame).

**Safety cord.** The whole payload (about 1.7 kg) hangs from the frame's 4 rubber dampers. If a damper ball pops out,
everything falls. Loop a cord (Dyneema or Kevlar, about 1 m, 50 kg or more) through the 2 holes just behind the LiDAR
and tie it round the frame's centre, slack enough that the dampers still work.

**Propeller guards** (V3). They go under the motor, like Widow's: a 3 mm hub sits between the motor and the Tarot
motor plate and the motor's own 3 screws hold it, through closed slots, so a guard can't come off with the screws in
(the old guard clamped the round arm tube, and only friction held it there). The ring wraps the outer 180° of each
prop with a 24 mm tip gap: a solid band at the prop tips, 4 lines thick, and a diagonal lattice of 45° bars below.
Nothing outside the ring is pointed any more: V2's triangular fins and its joint rib are gone. The ring has a raked
visor along its top edge and a flat skirt on the bed (blunt, continuous rims: they stiffen the ring and are what a
hand or a wall meets), and a swept blade rises from each strut end up the inside of the ring. Four T-section struts
(14 tall, 10 wide) run from the hub to the ring, 13 mm under the prop's lowest point. They stay 3 mm thin under the
motor bell (it sits 2 mm above the plate) and widen to 18 mm at the hub; a 45° cone collar round the hub, a flat web
between each half's two struts and a cross bar between the two inner struts tie them together (FEA below: the roots
were V2's real weak point).

A whole guard is 396 mm across, too big for the X2D, so it prints as a left and a right half (looking out along the
arm). The halves are bolted together in two places, so neither joint alone holds them: a keel inside the ring at its
outer point (2 cross bolts, bottom and top) and the cross bar (1 bolt). Under a 1 g bump the split opens 0.19 mm at most (a side bump with the motor clamp slipped). Print with 3 walls and 15 % infill.

The collar bridges over the raised lip at the motor plate's outer end (from the online model, EST) and runs round
to 112° each side; the back is open for the motor wires. An 11 mm slot through the hub edge and the collar at the front
lets the motor's front cable (8.4 mm wide, measured) drop through the 3.9 mm gap between the bell and the arm's end cap.

Before printing the guards, check two things on the drone (both from the online model, so EST):
- Where the motor's 3 screws sit. The Tarot 4108 uses 3 x M3 on a 27 mm triangle; the hub's slots take that pattern
  whether 27 mm is the circle or the side, with one screw straight across the arm (`HOLE_ANG0 = 90`). If yours sits
  another way, set `HOLE_ANG0` in `huntsman_propeller_guard.py` and rerun it.
- That nothing sticks up from the motor plate where the struts cross it (2 frame bolts beside each motor, 26 mm from
  its axis). The model shows nothing there.

Motor screws get 3 mm longer than stock (the hub is 3 mm). Use blue threadlocker and check them after the first 3
flights: PETG settles a little under screws.

Hardware: 46 M2.5 heat-set inserts (6 rod clamps x 3, LiDAR strap saddle x 2, LiDAR bumpers x 8, 6 guard right halves x 3),
12 x M2.5 x 6 (clamps to carrier), 6 x M2.5 x 16 (clamp pinch screws), 2 x M2.5 x 16 + 2 lock + 2 flat washers (LiDAR strap),
2 x M2.5 x 16 + 2 nuts + 2 lock + 4 flat washers (interface box),
4 x M2.5 x 10 + 4 x M2.5 x 12 + 8 flat washers (LiDAR bumpers), 18 x M2.5 x 12 (guard halves), 18 x M3 motor screws 3 mm longer than stock, blue threadlocker,
1 x 1/4-20 x 1/2 in screw + washer (LiDAR), 2 x 5/32 in x 3/8 in steel dowel pins (LiDAR), 2 x 20 mm velcro straps
(battery, under 2 mm thick), 2 x M4 x 12 + 1 x 1/4-20 x 1/2 in, socket heads (camera, from behind its wall), about 1 m of Dyneema or Kevlar cord (safety cord).

**Fitting it:** the stock battery deck and its clips come off. Loosen the damper clamps, slide the rods out, put 3
clamps on each rod (slits facing the centre), slide the rods back, then screw the carrier (front 4 clamps) and the
interface-box plate (back 2 clamps) to them from below. The clamps sit at 112 mm behind, 40 behind and 56 in front of
the frame centre, clear of the dampers. Tighten the 6 pinch screws through the holes in the carrier (the back two
before the interface box goes on and the front two before the LiDAR: they cover them), then bolt the box on and tie the safety cord.

## FEA

`FEA/fea.py` meshes the STEP files the Fusion scripts export and solves them (linear static, quadratic tetrahedra;
`pip install gmsh scikit-fem pyamg matplotlib`, then `python3 fea.py carrier`; the guards use `guard_split.py`, see below). Results and
stress pictures land in `FEA/`. Parts are modelled solid; strengths are conservative (PETG 30 MPa, PAHT-CF 25 MPa
across layers).

**Payload carrier** (held at the 4 clamps; battery straps through the pad tunnels, each strap leg pulling the
tunnel roof's end where it comes out, the battery pressing back on the pads; stress pulling layers apart against
PAHT-CF at 25 MPa, its data sheet gives 47):

| Load | Across layers | Safety factor | Where |
|---|---|---|---|
| velcro pulled snug, 20 N a side (EST) | 2.9 MPa | 8.6 | pad wall at a tunnel mouth |
| 8 g hard landing: LiDAR 46 N on its wall, straps 33 N a side, its own weight | 9.8 MPa | 2.6 | root of the LiDAR wall, at the cable notch (9.0 with the closed slot) |
| strap pulled as hard as a hand can, 50 N a side (EST) | 7.3 MPa | 3.4 | pad wall at a tunnel mouth |

It moves 0.8 mm at most, so the LiDAR stays where its static transform says. The first carrier snapped at the thin
strip between a strap slot and the wing's end on its first hard landing, and Widow's strap windows snapped the same
way, so the slots are gone: the battery sits on 2 pads (6.2 mm, 4 mm roof) and each strap threads through a 22 x 2.2
mm tunnel in a pad, front to back, out at the battery's faces. The LiDAR strap's 2 screws go into inserts at
the top of its 54 mm saddle, because only M2.5 up to 20 mm is on hand. That pulls the saddle across its layers: by hand
calculation (in `huntsman_payload.py`, 200 N a screw) it stays above a safety factor of 3.5. It is not in the FEA, and
the numbers above were run before those 2 insert holes and the clamp holes through the saddle's foot.

**Propeller guard** (`FEA/guard_split.py huntsman`, results and pictures in `FEA/huntsman-*`). The halves are two
parts: the bolts tie them, and everywhere else the split faces can push on each other but not pull (contact). The hub
is held where the motor base squeezes it; the run is repeated with that friction gone (held only by the screws in
their slots) and the numbers barely change. V3 against V2 in the same model, PETG at 30 MPa:

| Load on one guard | V3: ring toward prop / peak (safety factor) | V2: ring toward prop / peak |
|---|---|---|
| 1 kg hand push at the outer point | 3.1 mm / 6 MPa (4.8) | 7.2 mm / 27 MPa (1.1) |
| 1 g (4.3 kg) bump at the outer point | 13.3 mm / 27 MPa (1.1) | **31 mm** / 116 MPa (0.26) |
| 1 g bump from the side | 6.6 mm / 78 MPa (0.39) | 17 mm / 108 MPa (0.28) |
| 1 g bump between struts | 15.1 mm / 30 MPa (1.0) | **33 mm** / 166 MPa (0.18) |
| lifted by the ring, 1 kg | 6.6 mm / 22 MPa (1.4) | 15 mm / 88 MPa (0.34) |
| solid volume a guard | 85.5 cm³ | 74.1 cm³ |

What it found. The earlier FEA glued the two halves into one piece, and its one-piece hub disc acted like a collar
round the strut roots. Split for real, V2's struts bend at their 3 mm roots just outside the motor bell, and a 1 g
bump at the outer point or between struts pushes the ring 31-33 mm in: past the 24 mm tip gap, into the prop. (The
older contact model used linear tetrahedra, which are too stiff in bending: it gave 15 and 19 mm.) V3's collar, bed
webs and cross bar fix the roots, and no load case gets the ring to the prop now: 15 mm at most.

The split itself is fine. The keel's 2 bolts and the faces pushing on each other keep it shut, and the halves act
as one piece at the ring. The motor clamp's friction is not what holds a guard: a 1 g side bump asks for about
twice the twist it can give (EST, 400 N per screw after PETG settles, mu 0.3), so the hub slips until the screws
reach the ends of their slots (8°) and then bears on them, at much the same stresses.

What's still over the line is a full-weight sideways scrape on one point (safety factor 0.4): it twists the guard
about 8 N m round the motor and bends the strut flanges sideways. The ring stays 17 mm off the prop, but the PETG
yields at the end of the bed web. Wider struts would fix it, but the inner ones run right beside the motor plate's
lip. As before: the guards keep the prop off things, they don't survive crashes, and are cheap to reprint. Don't
lift the drone by the guards.

## The LiDAR

It hangs on its side with its spin axis across the drone, so the scan sweeps front to back through the ground
straight under the drone, where the landing spot is. Mounted upright it would only see a ring about 11 m away at
3 m up. From the model, nothing blocks the scan from straight down to just past horizontal, forward and back. It
sees ±15° across the drone: a strip 1.6 m wide at 3 m up. The LiDAR's lowest point is 88 mm above the ground when landed; its bumpers' is 72 mm.

- Base bolts to the carrier's side wall (on the drone's left): one 1/4-20 screw in the centre, two dowel pins.
- Press the strap's 2 inserts into the ends of the saddle before the camera goes on, then tighten the strap's screws from
  below a bit at a time, snug by hand (they pull across the saddle's layers), the same gap on both sides. Stop when the LiDAR can't move; the gap should not close. If it does,
  put a strip of thin rubber under the strap.
- A printed strap round the top cap (outside the scan window) bolts to a saddle on the carrier, so the screw is not
  the only thing holding it.
- Turn it so the cable leaves up and forward at 45°; it goes out through the notch in the carrier's left edge (slide it in sideways, the cable
  does not unplug), then back to the interface box. Zip-tie it to the payload rod so it can't reach a prop. Velodyne's 0° mark
  (opposite the cable) then points down and back at 45°, and the top of the LiDAR faces right. Check in RViz before
  setting the static transform.
- Optical centre from the centre of mass (PX4 frame, forward/right/down): 0.042 / 0.001 / 0.070 m.
- Data & Comms is still testing orientations (Sensor-Control-Data-Gathering #61). Only the carrier's wall decides
  it, so a different orientation means reprinting the carrier, nothing else.

## LiDAR bumpers (TPU for AMS)

Two feet, one each side of the LiDAR, outside the scan. If the skids fold they hit the ground 12 mm before the strap and
16 mm before the LiDAR, and the push goes into the carrier. They never touch the LiDAR. The 3 rings on each crush.
`Fusion Scripts/huntsman_lidar_bumper.py`, `Printed Parts/LiDAR Bumper/`, about 24 g (left) and 83 g (right).

- Print `lidar-bumpers-tpu-for-ams.gcode.3mf` (104 g, 2 h 38 min): flat as sliced, textured PEI 35 C, glue, 230 C, 100 %
  infill, no supports, main nozzle. Keep the filament dry.
- The carrier needs 8 more M2.5 inserts: 4 in the LiDAR wall's outer face, 4 in the plate right of the LiDAR, pressed in
  from the rod side before the carrier goes on. `payload-carrier-bumper-holes-paht-cf.gcode.3mf` is the new carrier
  (185 g, 10 h 16 min). Don't print the older `payload-carrier.gcode.3mf`: plate 1 has no
  bumper holes and plate 2 has the interface box's holes 6 mm too far apart. `interface-box-plate-strap-clamps-paht-cf.gcode.3mf`
  (81 g, 5 h 2 min) replaces plate 2; `interface-box-plate-paht-cf.gcode.3mf` (31 g, 2 h) is the interface-box plate alone.
  On an already printed carrier, use the bumpers as a template: 3.6 mm holes, 5 mm deep in the wall, through the plate.
- Screws: left 4 x M2.5 x 10, right 4 x M2.5 x 12, flat washer each. Fit the right one after the LiDAR is in.
- Replace a bumper after any hit that leaves a ring flat.

Checked with `FEA/lidar_bumper_fit.py` (no clashes, and both stay at least 19.7 deg off the scan plane where the beams reach 15, so they never show up in the point cloud), `FEA/lidar_ring_crush.py` and `FEA/lidar_crash.py`. The crash model only goes
straight down and the skid, damper and ground numbers are EST. Belly hit with the LiDAR lowest, median g on the LiDAR
(VLP-16 sheet: 500 m/s2, 11 ms; the Puck LITE sheet has no number): 1 m/s 121 -> 85, 2 m/s 196 -> 102, and at 2 m/s the ground
no longer reaches the LiDAR if both bumpers hit. At 3 m/s it still does. They reduce damage, they don't make it crash proof.

## Wiring

- **LiDAR power:** battery (from the Tarot's power board) -> 12 V step-down -> interface box power input. The LiDAR
  takes 9-18 V at about 8 W; never feed it the 6S directly (up to 25.2 V).
- **LiDAR data:** LiDAR cable -> interface box -> Ethernet -> Raspberry Pi 5's Ethernet port on the top plate. The
  LiDAR's factory address is 192.168.1.201, so give the Pi's `eth0` a static 192.168.1.x address.
- **Camera:** OAK-D USB-C up through the carrier's window to the Pi. Short, shielded cable (USB 3 noise reaches the GPS).
- **Pi power:** Yahboom YB-MPP01 board (65 x 56 mm, 32 g, USB-C PD 5 V / 5 A) fed from the 12 V step-down, not the 6S: a full 6S is 25.2 V and the board takes 24 V at most. The step-down is rated 3 A; the LiDAR (about 0.7 A) plus the Pi under load (up to about 2.2 A at 12 V) is close to that, so measure it on the bench or use a second step-down for the Pi. The CAD still shows the old 20 x 16 mm step-down.

## Whole drone

About **4700** g with the guards (V3, EST until sliced) and the canopy. The centre of mass is 0.9 mm behind the
frame centre and 0.9 mm right, fine to fly. The
interface box weight is a guess; weigh it and the real centre moves.

Same interference rules as Widow: fly on the GPS compass, turn the Pixhawk's internal compass off, keep the SiK
antenna 10 cm from the GPS. The Tarot's bottom plate carries all the motor current, so check the compass against
throttle before trusting it.

| Parameter | Value |
|---|---|
| `EKF2_IMU_POS_X` / `_Y` / `_Z` | 0.001 / -0.001 / -0.065 |
| `EKF2_GPS_POS_X` / `_Y` / `_Z` | -0.057 / -0.033 / -0.290 |

The camera lens is 144 mm forward of the centre of mass and 66 mm below it. It is tilted 10° down so it still sees
above level when the drone tips forward to fly. The OAK-D hangs lower than the old OAK-D Pro did, so only the front
guard rings show, about 3 % of its view in the top corners. They are always the same close pixels: mask them in
software (or drop depth under 0.5 m). `python3 FEA/camera_fit.py` checks the real camera (Luxonis STEP) against the
carrier, the LiDAR strap and the LiDAR.

## Still to measure

Payload rod size and positions (the fit test checks them), the top plate holes, the interface box's weight, the 12 V step-down, the battery, the prop
tip height above the motor plate (`PROP_Z`, 31.8 mm in the model before the 3 mm hub), where the motor screws sit
(`HOLE_ANG0`), anything sticking up from the motor plate.
