# N20 BRIO-compatible motorised train

A small battery-powered engine that runs on BRIO-style wooden track. It is designed in SolidCraft (parametric CAD) and printed on a Bambu Lab FDM printer. The electronics are off-the-shelf Bambu Lab "Maker's Supply" parts:
- an N20 worm-gear motor;
- AAA spring contact plates;
- a self-locking switch;
- a Y cable.

The whole design is one SolidCraft file: `cad/n20_train.sc`. It holds the printed parts and the purchased parts (imported from their STEP files), so clearances can be checked in place.

This document records:
- the specs we found;
- the measurements we took;
- the constraints that shaped the design;
- what was printed and what went wrong;
- what is still untested.

## Contents

1. [Status](#status)
2. [Folder layout](#folder-layout)
3. [Bill of materials](#bill-of-materials)
4. [Coordinate system and overall size](#coordinate-system-and-overall-size)
5. [Track measurements](#track-measurements)
6. [Purchased part specs](#purchased-part-specs)
7. [Printed parts](#printed-parts)
8. [Clearances and tolerances](#clearances-and-tolerances)
9. [Wiring](#wiring)
10. [Printing](#printing)
11. [Assembly](#assembly)
12. [Design history and the reasons behind it](#design-history-and-the-reasons-behind-it)
13. [Open issues and untested items](#open-issues-and-untested-items)
14. [Working on the SolidCraft file](#working-on-the-solidcraft-file)
15. [Parameter reference](#parameter-reference)

---

## Status

Last design change: 2026-11-29.

**Printed twice.**

**First print.** This was the version before the bottom plate existed, with M3 idler screws and 2.5 mm pilot holes. It had four problems:

| Problem found on the first print | Fix in the model |
|---|---|
| Nothing held the motor in; it fell out the bottom when the train was picked up | Screw-on bottom plate (`BottomPlate` body), fastened with socket cap screws in counterbores |
| Switch could not be inserted; the button stuck out past the hole in the side wall, so the board could not slide down its slots | Button hole now open to the chassis top (`ButtonHole`) |
| Front battery + and − plates touched each other (the user used tape) | 1.2 mm plastic divider in the front plate slot (`PlateDivider`) |
| M3 pilot holes too tight; had to be opened up with the screwdriver | Pilot holes 2.5 → 2.8 mm (`pilot_d`) |

**Second print.** This version had all four fixes, and the chassis still had a flat 10.3 mm bridge over the motor pocket. Results of the fixes have not been recorded here yet.

That chassis needed supports under the flat bridge, which forced a prime tower for the user's support interface material. So the motor-pocket roof was then changed to a shallow arch (see [Printing](#printing)).

**Not printed yet:** the arch-roof chassis, which is the current `stl/n20_train_chassis.stl`. The other STLs in `stl/` are unchanged since the second print.

**Not yet recorded from the physical prints:**
- Whether it runs well on curves.
- How the O-rings hold.
- How the train climbs ramps.

## Folder layout

```
cad/n20_train.sc        The design. Contains all printed parts, the motor and switch
                        (STEP geometry is embedded in the file), and two reference AAA cells.
stl/                    Current print files, exported from cad/n20_train.sc.
  n20_train_chassis.stl       x1
  n20_train_battery_box.stl   x1
  n20_train_bottom_plate.stl  x1
  n20_train_drive_wheel.stl   x2  (D-bore, presses onto motor shaft)
  n20_train_idler_wheel.stl   x2  (3.4 mm bore, spins on an M3 screw)
reference/              Vendor files for the purchased parts (STEP, STL, datasheets).
  motor-n20-la009/
  battery-plates-ia008/
  switch-ia006/
  y-cable-xc003/
archive/                Superseded early wheel designs (see Design history). Not used.
tools/curve_fit.py      Script that checks how the wheelbase and wheel width fit curved track.
CLAUDE.md               Notes for Claude Code sessions working on this project.
```

The STEP files were imported into the design and are embedded in the `.sc` file. The copies in `reference/` are for anyone re-importing or checking a part.
## Bill of materials

**Printed:** chassis ×1, battery box ×1, bottom plate ×1, drive wheel ×2, idler wheel ×2.

**Purchased:**

| Part | Bambu ID | Qty | Notes |
|---|---|---|---|
| N20 Dual Shaft Worm Gear Motor | LA009 | 1 | 3 V, 150 rpm, D-shafts both sides |
| AAA Battery Spring Contact Plate with PH2.0 Connector | IA008 | 1 set | Plate A (bridge), plates B1/B2 (+/− with PH2.0 lead) |
| 100 mm Y type PH2.0 to Dual SH1.0 Conversion Wire | XC003 | 1 | Wired in series with the switch |
| Self-Locking Button Switch with SH1.0 Connector | IA006 | 1 | Push on, push off |
| O-ring, OD 24 × 2.5 mm cross-section | n/a | 4 | Tyres on all four wheels |
| AAA cells | n/a | 2 | |

**Screws (M3 socket cap only; the user has no countersunk screws):**

| Use | Screw | Qty |
|---|---|---|
| Battery box to chassis | M3×10 | 2 |
| Idler wheel axles | M3×10 + M3 washer under the head | 2 + 2 washers |
| Bottom plate to chassis | M3×8 or M3×10 | 2 |

## Coordinate system and overall size

In the SolidCraft model:
- **Origin**: on the track top surface, directly under the drive axle, midway between the two grooves.
- **+X**: forward. The drive axle (motor output shaft) is at x = 0. The idler axle is at x = −WB = −32.
- **+Y**: to the right. The switch button is on the +Y side.
- **+Z**: up. z = 0 is the track top surface. The wheels run on the groove floors at z = −2.95.

**Overall size:**
- Length 69.9 mm (x −50.96 to 18.96). Chassis, battery box and bottom plate are all this length, with ends flush.
- Width 29.4 mm across the wheels. Chassis 20.63 mm wide, battery box 25.3 mm wide.
- Height 40.2 mm (track top to battery box top).
- Wheelbase 32 mm, track gauge 25.53 mm.
- Chassis overhang past the wheel rims: 6.75 mm at each end, wheels centred under the body.
- Ground clearance under the bottom plate: about 2.06 mm above the track top.

**Vertical stack, bottom to top:**

| z (mm) | What |
|---|---|
| −2.95 | groove floor; O-ring tyres touch here |
| 0 | track top surface |
| 2.06 – 3.26 | bottom plate (1.2 mm) |
| 3.26 | motor underside, chassis underside |
| 9.26 | axle height (`axle_z`) |
| 15.26 | motor top |
| 15.41 → 17.36 | underside of the motor-pocket arch, from the walls to the centre |
| 16.61 | wire bay floor beside the arch |
| up to 18.56 | top of the arch roof (1.2 mm thick), a hump in the bay floor |
| 16.61 – 27.21 | wire bay, 10.6 mm deep |
| 27.21 | chassis top = battery box underside (`z_top`) |
| 40.21 | top of battery box end walls |

## Track measurements

These are the user's caliper measurements of their wooden track:

| Measurement | Value | How it was measured |
|---|---|---|
| A: outer edge to outer edge of the two grooves | 30.8 / 30.7 mm | caliper |
| B: inner edge to inner edge | 20.3 mm | caliper |
| Groove centre spacing (`gauge`) | **25.53 mm** = (A + B)/2 | derived |
| Groove width | **~5.2 mm** (A − B)/2 = 5.23 | measured and derived |
| Groove depth (`groove`) | **2.92–2.97 mm**, 2.95 used | caliper depth rod |

**Curve radius** was not measured; the user asked to be conservative instead. The design is sized for BRIO's short curve, the tightest standard piece, at about 90 mm radius according to the [woodenrailway.info BRIO track guide](https://woodenrailway.info/track/brio-track-guide). The large curve is about 182 mm.

**Ramps** were not measured. Ramp clearance is untested.

**Constraints that follow from the track:**
- **Wheels ride on the groove floor.** So axle height = wheel radius − groove depth (`axle_z = D/2 − groove`).
- **Wheel width.** The first 5.0 mm wheels left only 0.1 mm per side in the 5.2 mm groove. Wheels are now 3.9 mm wide.
- **Wheelbase is limited by curves.** A rigid two-axle vehicle on a curve has each axle yawed against its groove, and each wheel sits about 16 mm long inside the groove. See `tools/curve_fit.py`.
- **Minimum wheel size is set by the motor.** The motor is 12 mm tall and centred on the axle, so the axle must be at least 6 mm plus clearance above the track. With 3 mm deep grooves that needs wheels of about 24 mm diameter.

**Curve check.** Output of `tools/curve_fit.py`: mm of overlap with the groove wall in the best placement. Positive = interference, negative = room to spare. The model is strict: rigid parts, vertical groove walls.

| Design | Short curve R90 | Large curve R182 |
|---|---|---|
| First design: WB 46, W 4.4 | 2.52 | 0.54 |
| WB 26.42, W 3.9 | 0.30 | −0.16 |
| **Current: WB 32, W 3.9** | **0.52** | **−0.07** |
| WB 34, W 3.9 | 0.60 | −0.02 |
| BRIO-like wagon: plain 19 mm wheels, W 4, WB 30 | 0.56 | −0.01 |

The BRIO-like wagon is the calibration reference. Real wagons of roughly that geometry run on short curves, so anything scoring at or below 0.56 should be fine.

WB 32 was chosen because the user found 26.4 mm looked wrong, with the wheels too close together. 32 mm is the longest wheelbase that still scores below the reference wagon.

## Purchased part specs

### N20 Dual Shaft Worm Gear Motor (Bambu LA009)
Files: `reference/motor-n20-la009/`, including the datasheet PDF and STEP.

**From the datasheet:**
- Rated voltage 3.0 V DC; operating range 2.0–4.0 V.
- No-load speed 150 rpm ±10%; no-load current ≤ 80 mA.
- Stall current ≤ 1.3 A; starting torque ≥ 150 g·cm; starting voltage ≤ 1.0 V.
- Side load 100 g at 4 mm from the mounting face.
- Untoleranced dimensions are ±0.2 mm.

**Output shaft (datasheet page 4):**
- 3 mm D-shaft, +0/−0.05.
- 2.5 ±0.1 mm across the flat.
- Sticks out 7.5 mm from the gearbox on each side.
- The first 0.5 mm is a 4 mm diameter collar. The collar ends 5.5 mm from the motor centreline (`collar_y`).

**Body (from the STEP, in model coordinates):**
- **Gearbox:** square block 10 mm wide (along the shaft) × 12 mm tall. It runs from 3.96 mm ahead of the shaft axis (`m_front`) back to x = −14.04.
- **Motor can:** x −14.06 to −34.32 (`m_back` = 34.32 behind the shaft). Its cross-section is a 12 mm circle with flats at ±5 mm, so it has a round top and bottom and flat sides.
- **Connector:** the motor's SH1.0 connector faces backward from the rear end of the can. The plug and its wire need about 8 mm behind the motor (`plug_len`).

**Estimated top speed:** 150 rpm on 24.42 mm wheels is about 190 mm/s, no-load, at 3 V. Not measured.

### AAA Battery Spring Contact Plates with PH2.0 (Bambu IA008)
Files: `reference/battery-plates-ia008/`. Plate A, B, B1, B2 STEP and STL, plus the datasheet PDF.

- **Material:** nickel-plated manganese steel, 0.24 mm thick.
- **Plate size:** each plate is about 10 mm wide × 9.6 mm tall. The springs are about 8 mm long uncompressed.
- **Plate A:** the bridge across both cells. It goes at the rear of the box.
- **Plates B1 and B2:** the separate + and − plates with the PH2.0 lead. They go at the front of the box, side by side, each 10.0 mm wide. These touched each other in the first print.
- **In the box:** contact faces are 49.5 mm apart (`bat_len`), which compresses the springs from about 8 mm to about 4.5 mm.
- **AAA cells:** modelled at 10.5 mm max diameter, 11 mm centre spacing (`cell_pitch`).

### Self-Locking Button Switch with SH1.0 (Bambu IA006)
Files: `reference/switch-ia006/`. STEP, STL, and the Bambu electronics instruction PDF covering IA005/IA006/IA007.

- **Operation:** push to connect, push again to disconnect. Rated for devices up to 1 A.
- **Board:** a two-terminal PCB with one side-entry SH1.0-2P connector. The plug enters along the PCB's short in-plane axis.
- **Mounting holes:** two 2.2 mm holes, 16 mm apart, for M2 screws. They are not used; the board slides into slots instead.
- **In the model:** the PCB stands vertically in the wire bay against the right wall. Its bounding box is x −48.96 to −27.98, y 1.67 to 3.27, z 19.06 to 27.04. The button sticks out through the right chassis wall about 3.4 mm.

### Y cable (Bambu XC003)
Files: `reference/y-cable-xc003/`.

- 100 mm long: PH2.0 on one end, two SH1.0 plugs on the other.
- Bambu describes it as "allowing switches to be connected for direct control of circuit on/off". So the two SH1.0 branches are in series: one goes to the switch, one to the motor.
- In Bambu's lamp guide, the black SH1.0 goes to the control device. Either way round works electrically.
- **Plug sizes:** the mated PH2.0 connectors are 6.4 mm thick.

### O-rings
OD 24 mm × 2.5 mm cross-section (ID 19 mm), one per wheel.
- The groove floor is 19.57 mm, which stretches the O-ring 3% (`oring_stretch` = 1.03).
- The O-ring sits about 0.9 mm proud of the 22.57 mm rim.
- **Running diameter `D` = 24.42 mm.** This is an estimate (`groove_d + 1.94*oring_cs`). It sets the axle height, so if the real running diameter differs, change the multiplier.

## Printed parts

### Chassis (`n20_train_chassis.stl`)
A block 69.9 × 20.63 × 23.95 mm (z 3.26 to 27.21) with R3 vertical corners.

**Motor pocket:**
- The motor pushes up into it from below. The pocket is open at the bottom and closed by the bottom plate.
- 0.15 mm clearance per side (`c`).
- **Hub slots:** slots in the side walls let the drive shaft and the drive wheel hubs pass the walls as the motor goes in. Their tops are pointed (`ArchPeakR/L`) so they print without support.
- **Roof:** a shallow arch (`ArchVoid`), a segment of a 7.78 mm radius circle, rising 1.95 mm above the motor top. It clears the gearbox's square top corners by about 0.2 mm.
- **Roof top:** the matching 1.2 mm-thick arch (`ArchRoof`), which shows as a low rounded hump on the wire-bay floor. It clears the switch board above it by about 0.5 mm.

**Plug space:** 8 mm of the full pocket width behind the motor, for the SH1.0 plug and wire bend (`PlugSpace`).

**Wire bay:** a 10.6 mm deep cavity above the motor roof (`WireBay`), with 1.6 mm walls. It holds the mated PH2.0 connectors, the switch, and excess wire. The front of the bay is at x = 12.25 (`bay_front`).

**Switch mount:**
- The PCB slides vertically into two 2 mm slots: `SwitchSlotRear`, in the solid rear block, and `SwitchSlotFront`, in a rib inside the bay (`SwitchRib`).
- The button hole (`ButtonHole`, 4 × 4.6 mm) in the right wall is open to the top of the chassis, so the board and button drop in from above.
- The battery box closes the top and holds the switch down.
- The switch sits over the plug space, because the board's SH1.0 plug enters from below and that is the only open space under it.

**Idler axle:**
- A 2.8 mm pilot hole runs across the full width at x = −32, z = 9.26 (`IdlerScrewPilot`).
- An M3×10 screw threads into each side wall.

**Screw holes:**
- Battery box: 2.8 mm pilots from the top (`ScrewPilotF/R`). Front at (15.2, 0); rear at (−46.715, −2.5), offset sideways to stay about 2 mm from the switch slot.
- Bottom plate: 2.8 mm pilots from below (`PlatePilotF/R`), 13.2 mm long. Front at x 11.535, rear at x −46.715, both at y 0.
- Bottom plate recesses: 7.6 mm diameter, 3.5 mm deep, with 45° cone ceilings (`PlateRecessF/R`) so they print without support.

### Bottom plate (`n20_train_bottom_plate.stl`)
- A 1.2 mm plate with the same outline as the chassis: 69.9 × 20.63, R3 corners.
- Its top face sits at the motor's underside, so it holds the motor in.
- Two bosses, 7 mm diameter × 3.1 mm tall, fit up into the chassis recesses.
- Two counterbored M3 holes: 3.4 mm through, 5.9 mm × 3.3 mm counterbore. These fit socket cap heads (5.5 × 3 mm).
  - The heads sit 0.3 mm up inside the plate, so nothing sticks out below.
  - There is 1 mm of plastic above each head for it to pull against.
- **Screw length:**
  - An M3×8 threads about 6.7 mm into the chassis; an M3×10 about 8.7 mm.
  - The pilot ends 0.6 mm past an M3×10 tip.
  - Do not use longer than M3×10: at the front the pilot ends 0.65 mm below the wire-bay floor.

### Battery box (`n20_train_battery_box.stl`)
- An open tray 69.9 mm long × 25.3 mm wide, z 27.21 to 40.21.
- It screws onto the chassis top with two M3×10, through 3.4 mm holes.
- 2 mm floor, 1.6 mm walls. End walls rise 11 mm above the floor; side walls 8 mm.
- **Cells:** two AAA side by side, 11 mm apart, with 0.3 mm side clearance each.
- **Plate slots:**
  - Each end wall has a 0.8 mm slot for the 0.24 mm plates. The plates slide in from the top.
  - A 0.8 mm lip with 8 mm windows lets the spring or button reach the cell.
- **Front slot:**
  - 22.2 mm wide (`cell_pitch + 11.2 mm`), split by a 1.2 mm divider (`PlateDivider`).
  - Each 10 mm B plate gets 0.25 mm clearance per side.
- **Floor openings:** two openings under the front plates (`WireOpening`, `WireOpening2`). The B-plate tabs, wires and PH2.0 plug drop through them into the wire bay. They are split by a 3 mm floor strip so the box stays one piece.
- **Cover:** none. Cells are exposed on top.

### Wheels (`n20_train_drive_wheel.stl`, `n20_train_idler_wheel.stl`)
Both wheels share these:
- Rim diameter 22.57 mm, tread width 3.9 mm, 0.5 mm edge rounds.
- O-ring groove: 19.57 mm floor diameter, 2.7 mm wide.

**Drive wheel:**
- D-shaped bore: 3.2 mm round (`shaft_d + fit`) with a flat to match the 2.5 mm shaft flat.
- An 8 mm hub runs inward to butt against the motor's shaft collar.
- It presses onto the shaft. The flat drives the wheel, so it cannot slip.

**Idler wheel:**
- Plain 3.4 mm bore, spins on the M3 screw shank or thread.
- A 0.5 mm hub holds it 0.5 mm off the chassis side.

**Fit on the chassis:** wheel tread to chassis side is 0.5 mm (`side_gap`), so chassis width = gauge − W − 2·side_gap = 20.63.

## Clearances and tolerances

| Fit | Modelled | Notes |
|---|---|---|
| Motor in pocket | 0.15 mm per side (`c`) | Raise to 0.2 if too tight |
| Motor top to arch roof | ~0.2 mm at the gearbox corners | |
| Drive bore on D-shaft | 3.2 mm on 3.0 (`fit` 0.2) | Raise `fit` to 0.3 if too tight, lower to 0.1 if loose. Kit printers report about 3.3 mm works as a press fit |
| Idler bore on M3 | 3.4 mm on ~2.9 mm thread | FDM holes print 0.1–0.2 mm small |
| M3 self-tap pilots | 2.8 mm (`pilot_d`) | 2.5 mm was too tight in practice |
| M3 clearance holes | 3.4 mm (`m3_clear`) | |
| Bottom-plate boss in recess | 0.3 mm per side, 0.4 mm depth | Boss cannot bottom out |
| Socket head in counterbore | 0.2 mm per side | |
| Cells in box | 0.3 mm per side (`cell_gap`) | |
| Contact plate slots | 0.8 mm for a 0.24 mm plate (`slot_t`) | |
| Front B plates beside divider | 0.25 mm per side | |
| Wheel tread to chassis | 0.5 mm (`side_gap`) | |
| Wheel in track groove | 3.9 in 5.2 mm, 0.65 mm per side straight | Curves use most of it |
| Switch board to arch roof | ~0.5 mm | |
| Idler screw tip to motor can | ~0.5 mm with M3×10 + washer | Without the washer it is about 0.02 mm. Worst-case stack-up (long screw, thin washer, motor shifted) about 0.05 mm |

The thinnest walls are 0.8 mm (contact lips) and 0.45 mm (both sides of the rear bottom-plate recess, between the chassis rear and the plug space). If the 0.45 mm walls print badly, the recess just opens up; the plate still fits.

## Wiring

```
AAA cells -- plates B1/B2 -- PH2.0 lead --+
                                          | (mated PH2.0, sits in the wire bay)
                         XC003 Y cable ---+
                            |-- SH1.0 --> switch (IA006)   } in series
                            |-- SH1.0 --> motor (LA009)    }
```

- Plate A bridges the two cells at the rear, so the cells are in series: 3.0 V nominal, which is the motor's rated voltage.
- The B-plate lead and the PH2.0 plug go down through the floor openings into the wire bay.
- The motor's SH1.0 plug is in the plug space behind the motor. Its wire comes up into the bay.
- The switch's SH1.0 plug enters the board from below, from the same space.
- There is no power distribution board. The motor runs whenever the switch is on.
- Direction: the motor turns CCW (datasheet) at rated polarity. Swap motor polarity, or flip the motor, to reverse the direction of travel. This has not been checked on the printed train.

## Printing

The printer is a Bambu Lab, FDM, 0.4 mm nozzle assumed.

The user prints the chassis with a support interface material. That forces a prime tower, so the chassis was redesigned to need no supports at all.

| Part | Orientation | Supports |
|---|---|---|
| Chassis | Bottom face (open motor pocket) on the bed | None expected. See below |
| Battery box | Floor on the bed | None; no overhangs |
| Bottom plate | Flat side on the bed, bosses up | None. The counterbore ring each screw head pulls against prints over the hole; if it sags, clear it with a drill bit or the screw |
| Wheels | Flat face on the bed | None. The STLs are exported standing on edge as they sit on the train; rotate them in the slicer |

**Chassis overhangs, printed bottom-down:**
- **Motor-pocket roof:** a shallow arch, never steeper than about 41° from horizontal, with no flat bridge. Before this, a 10.3 mm flat bridge made the slicer add supports.
- **Hub-slot tops:** pointed, 45° sides.
- **Bottom-plate recess ceilings:** 45° cones.
- **Under the switch rib:** a 0.2 mm ledge remains.

None of this has been sliced and checked yet. **Check the support preview in Bambu Studio.** If it still adds supports in the pocket, use "Don't support bridges" or paint a support blocker.

## Assembly

1. Drop the switch board into its slots from the top of the chassis. The button goes through the open-topped hole in the right wall.
2. Push the motor up into the pocket from below. Plug its SH1.0 in behind it, and plug the switch's SH1.0 into the switch from below.
3. Press the drive wheels (with O-rings) onto the motor shafts until the hubs meet the shaft collars.
4. Screw on the bottom plate with two M3×8 or M3×10 socket caps.
5. Slide the contact plates into the battery box: Plate A at the rear, B1/B2 at the front either side of the divider. Feed the B-plate lead down through the floor opening.
6. Plug the PH2.0s together in the wire bay and tuck in the extra wire.
7. Screw the battery box onto the chassis with two M3×10.
8. Fit the idler wheels (with O-rings), each on an M3×10 with a washer under the head.
   - Turn the screw in until the wheel stops spinning freely, then back it off about a quarter turn. Friction in the pilot holds it.
   - If the screw gets hard to turn before the wheel binds, the tip has reached the motor can. Stop, and use an M3×8 instead.

## Design history and the reasons behind it

This section explains why the current design looks the way it does, so changes don't reintroduce old problems.

1. **Plain BRIO wheel** (`archive/brio_wheel.*`): D19, W5, 3 mm bore. Sizes were guesses with no track measured.
2. **N20 D-bore wheel** (`archive/brio_wheel_n20.*`): the same wheel with a D-bore from the motor datasheet.
3. **First chassis:** the motor pushes up into a pocket. The idler wheels were on a through M3×35 bolt.
   - The wheels grew to 24 mm, because with 19 mm wheels the motor bottom was 0.5 mm off the track.
4. **Wire problem** (user caught it): the pocket ended 0.15 mm behind the motor, leaving no room for the SH1.0 plug.
   - Added the 8 mm plug space and the wire bay.
   - The idler axle moved behind the motor, making the wheelbase 46 mm.
5. **Battery box** added on top for 2×AAA with the IA008 plates.
6. **Switch and O-rings.** The switch went on the right side between the wheels, upright in the wire bay; this was the user's choice. O-rings went on all four wheels.
   - The wire bay grew to 10.6 mm deep to fit the switch board.
7. **Track measurements applied:** gauge 25.53, depth 2.95.
   - The wheels narrowed from 5.0 to 4.4 mm.
   - The curve check then showed the 46 mm wheelbase would bind badly on curves.
8. **Conservative curve fix:**
   - The idler axle moved beside the motor, making the wheelbase 26.4 mm.
   - The wheels narrowed to 3.9 mm and the O-ring groove to 2.7 mm. The rims were lowered so the O-ring stands 0.9 mm proud.
   - The idlers ran on printed 6 mm stub axles at this stage.
9. **Wheels centred** under the body, with equal overhang front and back. The battery box was centred too, which put about half the weight on the drive axle.
10. **Steam-engine shell: tried and removed.** The user's complaint was that the wheels were too close together, not that it needed a body shell.
11. **Wheelbase 32 mm** (see Curve check). The overhang dropped to 6.75 mm per end. The rear end position is fixed by the switch slot, so the front got shorter.
12. **Idlers on M3 screws** instead of printed stubs (user request).
    - The pilot hole crosses the chassis at the idler axle position.
    - The wheel bore is 3.4 mm.
13. **First print** and the four fixes: bottom plate, open button slot, plate divider, 2.8 pilots.
    - The bottom plate was first designed for countersunk screws. It was changed to counterbores because only socket cap screws are available.
14. **Second print** with the four fixes.
15. **Support-free chassis.** In the second print, the flat 10.3 mm pocket roof needed supports.
    - Tried a 45° peaked roof. It had to be two heights because the switch board sits low over the can. With a ramp and fillets added, the user called it "horrible", and it was removed.
    - Tried chamfered corners, then chamfers plus fillets.
    - Final: one shallow arch with the same cross-section along the whole pocket. The user liked this.

**Rejected or not pursued:**
- **A full half-circle arch over the motor.** Its top would be about 2 mm higher and hit the switch board by about 1.2 mm.
- **Smaller wheels.** The motor height sets the minimum.
- **Moving the switch** to make room for a taller roof. Not needed after the shallow arch.

## Open issues and untested items

**Printed in the second print, results not recorded:**
- The bottom plate.
- The 2.8 mm pilots.
- The plate divider fit, 0.25 mm per side.
- The open button slot.

**Not yet printed:**
- The arch roof. Check the slicer support preview.

**Running behaviour:**
- **Curves:** predicted to be fine on BRIO short curves, but not tested.
- **Ramps:** wheelbase and ground clearance on ramp crests are not checked. Ground clearance is about 2.06 mm under the bottom plate.
- **Traction on ramps:** about half the weight is on the drive axle. If the drive wheels slip, add weight low at the front.
- **O-ring retention:** the lower rims cover about 1.5 mm of the 2.5 mm O-ring section. The O-ring stays on mainly by its 3% stretch.

**Fit:**
- **Switch height:** depends on how the board's outline matches the STEP. If the button sits too high or too low in its hole, change `sw_z`.
- **Button and wheel:** the button sits about 0.8 mm above the top of the right idler wheel's O-ring, so a finger pressing it is close to the wheel.
- **Idler screw tip to motor can:** the margin is small (see Clearances).
- **Idler wear:** most M3×10 screws are fully threaded, so the idler turns on threads and the bore will wear. A partially threaded or shoulder screw would last longer.

**Features not built:**
- No battery cover; the cells are exposed on top.
- No couplings (BRIO-style magnets) to pull wagons.
- No body styling. The train is functional blocks: chassis plus battery tray.

## Working on the SolidCraft file

**Tooling:**
- SolidCraft is driven through its MCP server (`solidcraft`).
- Open the SolidCraft app before the MCP server starts. The user wants to watch edits live, and a session that starts headless stays headless. If it is headless, reconnect with `/mcp` after the app is open.
- The SolidCraft version used was 0.49.x.

**How the model is organised:**
- Everything is driven by user parameters (see below). Feature fields are expressions such as `x_front - x_rear`, not fixed numbers. Change a parameter and the whole train follows.
- The motor and switch are STEP imports. Both occurrences are tied to parameters:
  - The motor is moved with `occurrence.move` by `axle_z - 9 mm`.
  - The switch is placed with a matrix using `sw_x`, `sw_y0`, `sw_z`.
- The left wheels are a mirror (`WheelsLeft`) of the right ones. The O-ring groove cuts are done separately for each side, after the mirror.

**Bodies:**
- Printed: `Chassis`, `BatteryBox`, `BottomPlate`, `DriveWheel_R/L`, `IdlerWheel_R/L`.
- Reference: `Motor_Gearbox`, `Motor_Can`, the switch bodies (`COMPOUND-*`, `CONN-*`), and `AAA_1/2`.

**Checks after any change:**
- Run `inspect.interference`; it should report 0 overlaps.
- Check that the bounding boxes still match the expected values.

**Exporting:** export each printed body to `stl/` with the file names above.

**Timeline**, in order:
- Motor import.
- Chassis: `ChassisBlock`, `ChassisCorners`, `MotorPocket`, `HubSlotR/L`, `HubArchR/L`, `IdlerAxleHole` (suppressed).
- Wheels: drive wheel features, idler wheel features, `WheelsLeft`.
- Chassis: `PlugSpace`, `WireBay`, `ScrewPilotF/R`.
- Battery box features.
- `RefCell1/2`.
- O-ring grooves.
- Switch slots, rib and button hole; switch import.
- `IdlerScrewPilot`, `PlateDivider`.
- Bottom plate features.
- `ArchPeakR/L` (hub-slot tops), `PlateRecessF/R`, `PlatePilotF/R`, `ArchRoof`, `ArchVoid`.

**Known SolidCraft quirks from this project:**
- **Folders:** save, export and STEP insert were refused outside folders SolidCraft allows. Copy files into the project folder before importing them.
- **`solid.box` centring:** `centred: true` was ignored at creation; set it afterwards with `timeline.edit`. The `center` field works.
- **Unsuppress:** there is no `timeline.unsuppress`. Use `timeline.suppress {suppressed: false}`.
- **Mirror:** `solid.mirror` copies the body as it is at that point in the timeline. Later cuts on the right wheels need a matching left-side cut.
- **Fillets:** they fail where they meet other fillets at non-tangent corners or run into other faces, for example the switch rib.
- **Chamfers:** a chamfer on a concave edge adds material.
- **Cone ceilings:** a `solid.hole` of type drilled with a 90° tip gives a 45° cone ceiling. This is useful for support-free recess tops.
- **Sketch planes:** on YZ, sketch x = +Y and sketch y = +Z. On XZ, sketch y = −Z.

## Parameter reference

All user parameters in `cad/n20_train.sc`. Lengths are in mm.

**Track and wheels**

| Name | Expression | Value | Meaning |
|---|---|---|---|
| `gauge` | 25.53 | 25.53 | groove centre spacing (measured) |
| `groove` | 2.95 | 2.95 | groove depth (measured) |
| `D` | `groove_d + 1.94*oring_cs` | 24.42 | running diameter on the O-ring |
| `axle_z` | `D/2 - groove` | 9.26 | axle height above track top |
| `W` | 3.9 | 3.9 | tread width |
| `WB` | 32 | 32 | wheelbase |
| `side_gap` | 0.5 | 0.5 | tread to chassis side |
| `hub_d` | 8 | 8 | drive hub diameter |
| `rim_r` | 0.5 | 0.5 | rim edge round |
| `oring_od` | 24 | 24 | O-ring outside diameter |
| `oring_cs` | 2.5 | 2.5 | O-ring cross-section |
| `oring_stretch` | 1.03 | 1.03 | stretch on the groove floor |
| `groove_d` | `(oring_od - 2*oring_cs)*oring_stretch` | 19.57 | O-ring groove floor diameter |
| `groove_w` | `oring_cs + 0.2 mm` | 2.7 | O-ring groove width |
| `rim_D` | `groove_d + 1.2*oring_cs` | 22.57 | wheel rim diameter |
| `shaft_d` | 3 | 3 | motor shaft diameter |
| `shaft_flat` | 2.5 | 2.5 | across the D flat |
| `fit` | 0.2 | 0.2 | drive bore clearance |
| `drive_bore` | `shaft_d + fit` | 3.2 | |
| `idler_bore` | `m3_clear` | 3.4 | |

**Motor (from datasheet and STEP)**

| Name | Value | Meaning |
|---|---|---|
| `m_front` | 3.96 | gearbox front ahead of the shaft axis |
| `m_back` | 34.32 | can rear behind the shaft axis |
| `m_half_h` | 6 | half motor height |
| `m_half_w` | 5 | half gearbox width (along the shaft) |
| `collar_y` | 5.5 | end of the shaft collar from the motor centre |
| `c` | 0.15 | pocket clearance per side |

**Chassis**

| Name | Expression | Value | Meaning |
|---|---|---|---|
| `cw` | `gauge - W - 2*side_gap` | 20.63 | chassis width |
| `x_rear` | `sw_x - 10.89 mm - wall` | −50.96 | rear end, set by the switch slot |
| `x_front` | `-WB - x_rear` | 18.96 | front end, equal overhang |
| `roof` | 1.2 | 1.2 | roof thickness over the motor |
| `bay_h` | 10.6 | 10.6 | wire bay depth |
| `plug_len` | 8 | 8 | space behind the motor for the plug |
| `bay_front` | `bat_front + 3.5 mm` | 12.25 | front end of the wire bay |
| `wall` | 1.6 | 1.6 | bay wall |
| `z_top` | `axle_z + m_half_h + c + roof + bay_h` | 27.21 | chassis top |
| `pilot_d` | 2.8 | 2.8 | M3 self-tap pilot |
| `m3_clear` | 3.4 | 3.4 | M3 clearance |
| `screw_fx` | `bay_front + 2.95 mm` | 15.2 | front battery-box screw x |
| `screw_rx` | `(x_rear - (m_back + c + plug_len))/2` | −46.715 | rear battery-box screw x |
| `screw_ry` | −2.5 | −2.5 | rear battery-box screw y |
| `pk_hw` | `m_half_w + c` | 5.15 | pocket half width |
| `pk_rise` | 1.95 | 1.95 | arch rise above the motor-top clearance line |
| `arch_R` | `(pk_rise^2 + pk_hw^2)/(2*pk_rise)` | 7.776 | arch radius |
| `arch_zc` | `axle_z + m_half_h + c + pk_rise - arch_R` | 9.584 | arch centre z |
| `overhang` | 2 | 2 | legacy; no longer sets the chassis ends |

**Bottom plate**

| Name | Expression | Value |
|---|---|---|
| `plate_t` | 1.2 | 1.2 |
| `plate_fx` | `(m_front + c + x_front)/2` | 11.535 |
| `plate_rx` | `screw_rx` | −46.715 |

**Battery box**

| Name | Expression | Value | Meaning |
|---|---|---|---|
| `cell_d` | 10.5 | 10.5 | AAA max diameter |
| `cell_pitch` | 11 | 11 | cell centre spacing |
| `cell_gap` | 0.3 | 0.3 | side clearance per cell |
| `bat_len` | 49.5 | 49.5 | plate face to plate face |
| `bat_front` | `bat_len/2 - WB/2` | 8.75 | front (B plate) face x, which centres the box over the wheels |
| `box_wall` | 1.6 | 1.6 | |
| `box_floor` | 2 | 2 | |
| `lip` | 0.8 | 0.8 | lip in front of the plate |
| `slot_t` | 0.8 | 0.8 | plate slot width |
| `end_back` | 1.6 | 1.6 | wall behind the plate slot |
| `end_h` | 11 | 11 | end wall height above the floor |
| `side_h` | 8 | 8 | side wall height above the floor |
| `win_w` | 8 | 8 | contact window width |
| `plate_drop` | `cell_d/2 - 4.8 mm` | 0.45 | plate slot bottom above the floor |

**Switch**

| Name | Expression | Value | Meaning |
|---|---|---|---|
| `sw_x` | `-(m_back + c + plug_len/2)` | −38.47 | switch centre, over the plug space |
| `sw_y0` | `cw/2 - wall - 7.05 mm` | 1.665 | PCB back face y |
| `sw_z` | `z_top - 4.16 mm` | 23.05 | PCB centre height |
