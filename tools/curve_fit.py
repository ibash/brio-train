"""Rough check of how well a rigid two-axle vehicle fits curved wooden track.

Model:
- Track grooves have vertical walls, width G, centres `gauge` apart.
- The groove-relative wheel footprint is taken at the track top surface
  (height `groove` above the groove floor, where the wheel runs).
  Footprint = rim (width W, radius rim_r) plus the O-ring tube bulge.
- The vehicle is placed on a curve whose inner groove centre has radius
  r_inner. It may shift radially and yaw a little; the best placement is used.
- Result = how far (mm) the worst wheel overlaps a groove wall in that best
  placement. Positive = interference, negative = spare room.

This is stricter than reality (real groove edges are rounded, wood and wheels
have slop). Use it to compare designs, not as an absolute pass/fail.
Reference: a BRIO-like wagon (plain 19 mm wheels, W4, WB30, no O-ring)
scores about 0.56 mm at R90,
and those wagons run fine on short curves. Designs scoring below that should
be fine.

Run with: python3 tools/curve_fit.py
"""
import math

G = 5.2            # measured groove width (mm)
GAUGE = 25.53      # measured groove centre-to-centre (mm)
GROOVE = 2.95      # measured groove depth (mm)
ORING_R_OUT = 12.21  # running radius on the O-ring (D/2)
TUBE_C = 11.0      # radius of the O-ring tube centre
TUBE_R = 1.21      # O-ring tube radius as seated


def footprint(W, rim_r, h, oring=True):
    """Wheel outline in the plane `h` below the axle (x along track, y across)."""
    pts = []
    for i in range(-400, 401):
        u = i * 0.04
        rho = math.hypot(u, h)
        hw = 0.0
        if rho <= rim_r:
            hw = W / 2
        d = rho - TUBE_C
        if oring and abs(d) < TUBE_R:
            hw = max(hw, math.sqrt(TUBE_R ** 2 - d * d))
        if hw > 0:
            pts += [(u, hw), (u, -hw)]
    return pts


def worst(WB, W, rim_r, r_inner, oring=True):
    # height of the track top surface below the axle
    h = (ORING_R_OUT if oring else rim_r) - GROOVE
    fp = footprint(W, rim_r, h, oring)[::3]
    rc = r_inner + GAUGE / 2
    best = 1e9
    for di in range(-40, 41):
        dl = di * 0.05                      # radial offset of vehicle centre
        for pi in range(-20, 21):
            psi = math.radians(pi * 0.25)   # extra yaw
            viol = -1e9
            for ax in (-WB / 2, WB / 2):
                for side, rg in ((-1, r_inner), (1, r_inner + GAUGE)):
                    for (u, v) in fp:
                        x = ax + u
                        y = side * GAUGE / 2 + v
                        xr = x * math.cos(psi) - y * math.sin(psi)
                        yr = x * math.sin(psi) + y * math.cos(psi)
                        r = math.hypot(xr, rc + dl + yr)
                        viol = max(viol, abs(r - rg) - G / 2)
            best = min(best, viol)
    return best


if __name__ == "__main__":
    # BRIO short curve ~90 mm radius, large curve ~182 mm (woodenrailway.info)
    cases = [
        # label, wheelbase, tread width, rim radius, O-ring fitted
        ("first design: WB 46, W 4.4", 46, 4.4, 11.785, True),
        ("WB 26.42, W 3.9", 26.42, 3.9, 11.285, True),
        ("current: WB 32, W 3.9", 32, 3.9, 11.285, True),
        ("WB 34, W 3.9", 34, 3.9, 11.285, True),
        ("BRIO-like wagon: D19 W4 WB30", 30, 4.0, 9.5, False),
    ]
    print(f"{'design':32s} {'R90':>6s} {'R182':>6s}")
    for label, WB, W, rim_r, oring in cases:
        a, b = (worst(WB, W, rim_r, R, oring) for R in (90, 182))
        print(f"{label:32s} {a:6.2f} {b:6.2f}")
