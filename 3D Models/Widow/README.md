# Widow: components, sizes and weights

Widow is the Storm Drone 6 V3 hexacopter, flown as a **hexa X (PX4 airframe 6001)**. The battery plate's pointed
tips, which run along the battery, point at the gaps between arms 1 and 2 (the front) and between arms 4 and 5 (the
back). Its flat sides, which run along the feet, face arms 3 and 6, so the leg holes line up with those arms and the
legs sit under them. The GPS stand
sits between arms 5 and 6. The camera looks out of the front gap, and the Pixhawk and GPS arrows point the same way.

Arm numbers, seen from above with the camera at the top: 1 front right, 2 front left, 3 left, 4 back left, 5 back
right, 6 right (they go down going clockwise). See `widow-top-view.png` in this folder.

Sizes are mm, weights g. **Bold** means measured with calipers or the lab scale on 2026-11-09. Anything else is the
maker's spec or an estimate (EST), still to measure. The full-drone model (`Fusion Scripts/full_drone.py`) uses these
numbers.

## Bought parts

| Part | Where it sits | Size | Weight |
|---|---|---|---|
| Pixhawk 6X Mini (FMU + baseboard) | top plate, centre (14 mm left), on its foam pads, arrow forward | 72.8 x 43.4 x 31 (spec) | **54.49** |
| Holybro H-RTK F9P Helical (module + antenna) | on the metal GPS stand at the back right of the top plate (between arms 5 and 6), arrow forward | module **53.86** long, 35.3 wide (EST), 12.9 tall; antenna 27.5 x 59 (spec) | **57.25** |
| Luxonis OAK-D Pro camera | cradle on the front of the landing-leg mount, 10° down, **upside down** (USB-C on top, cable straight up; the driver turns the image) | **96.96** x **29.45** x **23.15** deep (**14.28** body + fins); USB-C **9.45** behind the front face | **89.69** |
| Storm 3S 5500 mAh 11.1 V LiPo | tray in the landing-leg mount, under the battery plate | **135.41** x **43.21** x **31.11** | **361.98** |
| Raspberry Pi 5 in its case, with active cooler | between the top and bottom plates | case not measured | **99.92** |
| RadioLink R9DS receiver (with lead) | top plate, front right lobe (over arm 1), velcro | 43 x 24 x 15 (spec) | **12.53** |
| SiK 915 MHz telemetry radio | top plate, left lobe (over arm 3), velcro; antenna out along arm 3, away from the GPS | 53 x 28 x 10.7 (EST) | 15 (EST) |
| Power distribution board | under the bottom plate, next to the battery lead | 45 x 35 x 6 (EST) | 15 (EST) |
| Storm M2208 motor (x6) | arm tips, 216 apart | **27.47** across | 44 each (EST) |
| uxcell 8045 nylon prop (x6) | on the motors | 203 across | 8 each (EST) |
| F35A ESC (x6) | inside the arms | 30 x 16 x 5 (spec) | 7.5 each (spec) |
| Metal GPS stand | top plate, back right, over the 17 mm square of holes | module sits **170** above the plate; base 22 x 25 and 5 mm rod (EST) | 30 (EST) |

## Frame

Three carbon plates and six truss arms.

| What | Size |
|---|---|
| Top plate | six-pointed star, a lobe over each arm, a window over the Pi. Each lobe has 2 arm screws, about 16 apart and 83 from the centre (EST, photo). Its only other holes are a 17 mm square of 4 M3 holes, about 33 from the centre, between arms 5 and 6 (EST), on a strip **22.94**-**30.74** wide |
| Top to bottom plate | **39.11** with the **9.12** spacers in (30.0 without) |
| Bottom plate | same star as the top |
| Battery plate | hexagon **120.09** across the flats, **105.38** tip to tip (**90.73** tip to far corner), **12** under the bottom plate, tips at the 1-2 and 4-5 gaps, legs under arms 3 and 6 |
| Leg screw squares (battery plate) | 2 squares of 4 M3, **27.30** fore-aft x **25.21** across, **75.46** apart, left and right of centre; orange screws **94.46** apart |
| Motor spacing | **216** between neighbours |
| Leg tubes / skid tubes / skid foam | **16.04** / **9.89** OD; foam 12 ID, 18 OD |

## Printed parts (PETG-CF, propeller guards PETG; weights as sliced)

Every screw that goes into a printed part goes into an M2.5 heat-set insert (holes are 3.6 mm wide, 4 mm deep inserts;
change `INSERT_D`/`INSERT_L` in the scripts if yours differ).

| Part | Weight | Holds | Fixed by |
|---|---|---|---|
| Propeller guard (x6) | ~38 each (EST, V3 not sliced yet) | one prop each | the motor screws (no insert: they go into the motor) |
| Landing-leg mount | 88.3 | both legs, the battery and the OAK-D Pro | 8 x M2.5 x 6 from above the battery plate into 8 inserts; each leg socket is a split clamp: 2 x M2.5 x 10 across its slit into 2 inserts (no hole in the tube) |
| Landing-leg foot (x2) | 22.4 each | skid tube | leg socket clamp: 2 x M2.5 x 10 into 2 inserts; the foot is split down the middle, 2 x M2.5 x 16 across it clamp the skid tube (heads sunk in pockets on one face, 2 inserts in the other) |

Inserts for one drone: 8 + 4 (mount) + 2 x 4 (feet) = **20**.

**Propeller guards** (V3) are the same style as Huntsman's: a 2 mm hub under the motor, four T-section struts with
wide roots, a 45° cone collar round the hub (open at the back for the motor wires), and a ring with a solid band at
the prop tips and a diagonal lattice below. Nothing outside the ring is pointed: V2's triangular fins are gone, the
ring has a raked visor along its top edge and a flat skirt on the bed (both blunt, continuous rims), and a swept
blade rises from each strut end up the inside of the ring, under the band. One piece, PETG, 4 walls 25 % infill.
33.8 cm³ solid against V2's 29.4: about 4 g heavier a guard (EST until sliced: `propeller-guard.gcode.3mf` is still V2:
slice the V3 project `propeller-guard.3mf`, same settings, before printing).

FEA (`FEA/guard_split.py widow`, results and pictures in `FEA/widow-*`), same loads as before. The hub is held where
the motor base squeezes it; the run is repeated with that friction gone (held only by the screws in their slots) and
the numbers barely change. What it found: V2's weak point was never the ring, it was the 2 mm strut roots right
outside the motor bell (they can't be thicker there: the bell spins just above). Every bump and lift bent them
there. The collar ties the struts together so the whole hub takes it, and 10 mm strut flanges (V2: 7) stop a side
bump bending them sideways.

| Load on one guard | V3: ring toward prop | V3: peak (safety factor vs 30 MPa) | V2: ring toward prop | V2: peak |
|---|---|---|---|---|
| 1 kg hand push at the outer point | 1.5 mm | 6.9 MPa (4.4) | 3.7 mm | 28 MPa (1.1) |
| 1 g (1.9 kg) bump at the outer point | 2.9 mm | 13 MPa (2.3) | 6.9 mm | 52 MPa (0.6) |
| 1 g bump from the side | 1.8 mm | 22 MPa (1.3) | 5.5 mm | 50 MPa (0.6) |
| 1 g bump between struts | 3.6 mm | 18 MPa (1.7) | 7.4 mm | 52 MPa (0.6) |
| lifted by the ring, 1 kg | 2.8 mm | 20 MPa (1.5) | 12 mm | 115 MPa (0.3) |

The tip gap is 6.4 mm: V2's ring reached the prop in a 1 g bump at the outer point or between struts; V3's moves
about half the gap at most. The clamp friction is never the limit (a side bump uses about half of it). Even if it
slips, the motor screws sit in closed slots, so a guard can only turn a few degrees, not come off.

**Battery straps.** The battery sits on two pads, one at each tray end, and hangs in two 20 mm velcro straps. Each
strap threads through a 22 x 2.2 mm tunnel in its pad, across the drone, comes out right at the battery's sides
(the rails have a gap there) and wraps round the battery, like Huntsman's. The older mounts ran the strap through a
window in each rail, and that piece snapped every time: tightening the strap pulled the rail above the window off the
floor, which pulls the print's layers apart. Now the strap turns round a solid 4 mm pad roof with the battery
pressing on it. The battery sits 6.2 mm lower than before. Use velcro, not zip ties; thread the plain end first and
check your strap is under 2 mm thick.

FEA (`FEA/fea.py leg_mount`, held only at the 8 screws; stress pulling layers apart against 15 MPa, PETG-CF across
layers, conservative; PAHT-CF's data sheet gives 47 MPa across layers):

| Load | Across layers, new | Safety factor, new | Old windows |
|---|---|---|---|
| velcro pulled snug, 20 N a side (EST) | 3.2 MPa | 4.7 | 2.9 |
| 8 g hard landing on top of that (27 N a side) | 4.0 MPa | 3.7 | 2.1 |
| strap pulled as hard as a hand can, 50 N a side (EST) | 7.9 MPa | 1.9 (3.1 in PAHT-CF at 25) | 1.1 |

The 50 N peak sits at the root of a short rail stub, not on anything that carries the strap. A first version with a
2.4 mm pad roof bent too much (14.6 MPa in the roof at 50 N), so the roof is 4 mm.

**Printing.** Print the mount and feet in dry PAHT-CF: `landing-leg.gcode.3mf` (mount + 2 feet, Bambu PAHT-CF X2D
preset, 6 walls, 40 % gyroid, Engineering plate with glue, no supports), 123 g, 6 h 4 min. The leg and skid clamps
are split clamps: PAHT-CF is about twice as stiff as PETG, so they take more torque to close but still close well
within what it can bend. Its shrink differs from PETG though, so print `Huntsman/.../Fit Test/paht-cf-clamp-check.gcode.3mf`
(one foot + one Huntsman rod clamp, 1 h 20 min) first and check a tube and the skid slide in and clamp. Guards:
`propeller-guard.3mf`: two V3 guards nested on one X2D plate (Bambu PETG Basic, 4 walls 25 %, no brim: no room for one), about 2 h 57 min and 78.5 g a plate in a test slice; print it 3 times. `propeller-guard.gcode.3mf` is still V2.

## Whole drone

About **1887** g with the battery, guards and printed parts. The centre of mass
is 1.7 mm forward of the frame centre and 0.7 mm to the right, which is fine; sliding the battery about 9 mm back centres it.

Why the camera sits where it does: under the front gap, tilted 10° down. No arm is straight ahead. Flying forward
tips the drone nose-down about 10°, so at 10° the camera still sees 7.5° above level; at 15° the horizon sat on the
top edge. No arm or prop is in its view (80° x 55°, OAK-D Pro stereo). The guard edges nick the top corners, 1.6 %
of the view: always the same close pixels, so mask them in software. The skids stay outside its width, and it sits
inside the guard rings if the drone hits something. The cradle holds it by its ends,
so nothing covers the lenses. A 15 mm strap under it keeps it in, and the USB-C cable goes up through a window to
the Pi.

## Before flying

1. Mount the battery plate with its tips between arms 1-2 and 4-5 and its flat sides facing arms 3 and 6; the leg
   mount and camera turn with it. The camera goes at the 1-2 end. In QGroundControl set the airframe to Generic Hexarotor x (6001). In the
   Actuators tab, assign each ESC output to the motor position PX4 shows and run the motor test. Spin directions
   don't change.
2. Mount the Pixhawk and the GPS with their arrows toward the camera, and recalibrate the sensors and compass.
   The propeller guards sit under the motors, inside the motor screws' grip: put blue threadlocker on those screws
   and check them after the first 3 flights (PETG settles a little under screws).
3. Set the sensor offsets from the centre of mass:

| Parameter | Value |
|---|---|
| `EKF2_IMU_POS_X` / `_Y` / `_Z` | -0.002 / -0.015 / -0.062 |
| `EKF2_GPS_POS_X` / `_Y` / `_Z` | -0.015 / 0.030 / -0.246 |

The camera lens is 83 mm forward of the centre of mass and 48 mm below it (for the OAK-D's extrinsics).

## Interference

The GPS module's compass, the GPS receiver and the radios sit close together, so:

- Fly on the GPS module's compass. Turn the Pixhawk's internal compass off (set its `CAL_MAGx_PRIO` to 0).
- The power board carries all the motor current, so it stays under the bottom plate, away from both compasses. Twist
  the battery and ESC power leads in pairs and keep them short.
- Keep the SiK antenna at least 10 cm from the GPS (out along arm 3 or hanging under the drone).
- Hold a magnet to the GPS stand. If it sticks, the stand is steel and bends the compass reading: swap it for an
  aluminium or carbon one.
- Use a short shielded USB-C cable from the OAK-D to the Pi and keep it away from the GPS stand: USB 3 noise lands in the
  GPS band.
- Check: in PX4 Flight Review the magnetic field strength should stay flat as throttle rises, and the GPS satellite
  count shouldn't drop when the Pi and camera start.
