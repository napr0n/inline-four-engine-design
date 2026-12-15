"""
Design checks for the 2.0 L inline-four bottom end.

Written after the course project to reproduce the hand calculations. It is not
part of the original submission. Inputs are dimensions and masses read from the
final Onshape model plus the stated design assumptions. Each result is printed
next to the value in the submitted report so any difference is visible.

Units: N, mm, MPa for stress work; SI for power, torque and inertia.
Standard library only:  python engine_checks.py
"""
import math

PI = math.pi

# ---------------------------------------------------------------- inputs
BORE, STROKE, N_CYL = 88.0, 82.5, 4
R = STROKE / 2                # crank radius
ROD = 145.0                   # rod centre distance
COMP_H = 33.0                 # piston compression height
PITCH = 104.0                 # cylinder pitch

P_MAX = 8.0                   # peak cylinder pressure, assumed
BMEP_POWER, BMEP_TORQUE = 1.1, 1.2   # MPa, assumed
RPM_RATED, RPM_MAX = 6200, 6500
RPM_FIRING = 4500             # assumed speed for the firing bearing case

SY_A356 = 0.75 * 165          # casting allowance on A356-T6 yield
SY_IRON = 310.0               # ductile iron 65-45-12
SY_STEEL = 650.0              # 42CrMo4+QT, assumed design yield
SY_PIN = 750.0                # 42CrMo4+QT at wrist-pin section size
SY_4032, NU_4032 = 294.0, 0.33
SY_RING, E_RING = 1300.0, 210e3

# masses from Onshape, kg
M_PISTON_GROUP = 0.6049
M_ROD_GROUP, ROD_CG = 0.7837, 31.61   # CG measured from the big-end centre
M_ROD_CAP = 0.2720


def line(name, value, unit, reported, digits=2):
    """Print a result beside the value in the submitted report."""
    flag = ""
    if reported is None:
        rep = "-"
    else:
        rep = f"{reported:,.{digits}f}"
        if abs(value - reported) > max(0.006 * abs(reported), 10**-digits):
            flag = "  <-- differs"
    print(f"  {name:<46}{value:>12,.{digits}f} {unit:<6}{rep:>12}{flag}")


def head(title):
    print(f"\n{title}\n  {'':<46}{'computed':>12} {'':<6}{'report':>12}")


def bolted_joint(d, at, grip, load, sp=830.0, e=207e3):
    """Tapped joint with 75 % proof preload. Returns C, preload, Fb, n0, np."""
    preload = 0.75 * sp * at
    l_eff = grip + d / 2
    kb = at * e / l_eff
    km = e * d * 0.78715 * math.exp(0.62873 * d / l_eff)   # Wileman, steel
    c = kb / (kb + km)
    fb = preload + c * load
    return c, preload, fb, preload / (load * (1 - c)), sp * at / fb


def thread_area(le, pitch=1.75, ds_min=11.701, en_max=11.063):
    """Internal-thread shear area (FED-STD-H28), M12 x 1.75 limits."""
    n = 1 / pitch
    return PI * n * le * ds_min * (1 / (2 * n) + 0.57735 * (ds_min - en_max))


def main():
    vd = PI / 4 * BORE**2 * STROKE * N_CYL            # mm^3
    vd_m3 = vd * 1e-9
    omega = 2 * PI * RPM_MAX / 60
    lam = R / ROD
    fg = P_MAX * PI / 4 * BORE**2

    head("PERFORMANCE AND LOADS")
    line("Displacement", vd / 1e6, "L", 2.007, 3)
    line("Power at 6,200 rpm", BMEP_POWER * 1e6 * vd_m3 * RPM_RATED / 120 / 1e3, "kW", 114.1, 1)
    line("Peak torque", BMEP_TORQUE * 1e6 * vd_m3 / (4 * PI), "N.m", 191.7, 1)
    line("Mean piston speed at 6,500 rpm", 2 * STROKE / 1e3 * RPM_MAX / 60, "m/s", 17.88)
    line("Deck height r + l + CH", R + ROD + COMP_H, "mm", 219.25)
    line("Peak gas force", fg, "N", 48657, 0)

    m_rod_rec = M_ROD_GROUP * ROD_CG / ROD
    m_rec = M_PISTON_GROUP + m_rod_rec
    fi = m_rec * R / 1e3 * omega**2 * (1 + lam)
    line("Reciprocating mass per cylinder", m_rec, "kg", 0.7758, 4)
    line("Inertia force at TDC, 6,500 rpm", fi, "N", 19050, 0)

    # ------------------------------------------------ Package A (Napoles)
    head("PACKAGE A: CYLINDER WALL (thick-walled cylinder)")
    for t, rep in ((6, 62.92), (7, 54.58), (8, 48.33), (9, 43.48)):
        ri, ro = BORE / 2, BORE / 2 + t
        s = P_MAX * (ro**2 + ri**2) / (ro**2 - ri**2)
        gap = PITCH - 2 * ro
        line(f"t = {t} mm  SF {SY_A356 / s:.2f}  barrel gap {gap:+.0f} mm", s, "MPa", rep)

    head("PACKAGE A: MAIN CAP (simply supported, central load)")
    s_cap = fg * 80 / 4 / (28 * 30**2 / 6)
    line("Bending stress", s_cap, "MPa", 231.7, 1)
    for name, sy, rep in (("A356", SY_A356, 0.53), ("Ductile iron", SY_IRON, 1.34),
                          ("42CrMo4+QT", SY_STEEL, 2.81)):
        line(f"SF, {name}", sy / s_cap, "", rep)

    head("PACKAGE A: MAIN BOLTS, 2 x M12 x 1.75 PER CAP")
    c, pre, fb, n0, np_ = bolted_joint(12, 84.3, 60, fg / 2)
    line("Preload per bolt", pre, "N", 52477, 0)
    line("Joint stiffness constant C", c, "", 0.108, 3)
    line("Maximum bolt force", fb, "N", 55095, 0)
    line("Joint separation factor", n0, "", 2.42)
    line("Bolt proof margin (needs > 1)", np_, "", None)
    for le, rep in ((40, 1.35), (60, 2.03)):
        tau = fb / thread_area(le)
        line(f"Thread strip SF, Le = {le} mm  ({tau:.2f} MPa)", 0.577 * SY_A356 / tau, "", rep)

    # ------------------------------------------------ teammates' packages
    head("PACKAGE B: PISTON GROUP (Derivet)")
    s = 3 * (3 + NU_4032) * P_MAX * 40.45**2 / (8 * 11**2)
    line(f"Crown bending  SF {SY_4032 / s:.2f}", s, "MPa", 135.1, 1)
    z = PI * (25**4 - 13**4) / (32 * 25)
    s = fg * (2 * 49.2 - 24) / 8 / z
    line(f"Wrist pin bending  SF {SY_PIN / s:.2f}", s, "MPa", 318.3, 1)
    s = fg / (4 * 7 * 23.2)
    line(f"Pin-boss shear-out  SF {0.577 * SY_4032 / s:.2f}", s, "MPa", 74.9, 1)
    s = E_RING * 3.3 / 2 * (1 / 42.35 - 1 / 45.60)
    line(f"Ring installation  SF {SY_RING / s:.2f}", s, "MPa", 583.0, 1)

    head("PACKAGE C: CONNECTING ROD (Mahmud)")
    h, b, tf, tw = 22, 18, 4, 5
    area = 2 * b * tf + (h - 2 * tf) * tw
    line(f"Shank compression  SF {SY_STEEL / (fg / area):.2f}", fg / area, "MPa", 227.4, 1)
    i_in = (b * h**3 - (b - tw) * (h - 2 * tf)**3) / 12
    slender = ROD / math.sqrt(i_in / area)
    pcr = area * (SY_STEEL - (SY_STEEL * slender / (2 * PI))**2 / 210e3)
    line(f"Johnson buckling load  SF {pcr / fg:.2f}", pcr, "N", 135300, 0)
    f_cap = fi + (M_ROD_GROUP - m_rod_rec - M_ROD_CAP) * R / 1e3 * omega**2
    s = f_cap * 66 / 4 / (22 * 20**2 / 6)
    _, _, _, n0, np_ = bolted_joint(8, 36.6, 14, f_cap / 2)
    line("Rod-cap load, 6,500 rpm", f_cap, "N", 24764, 0)
    line("Rod-cap bending", s, "MPa", 278.6, 1)
    line("Rod-cap SF", SY_STEEL / s, "", 2.33)
    line("Rod-bolt joint separation", n0, "", 2.29)
    line("Rod-bolt proof margin (needs > 1)", np_, "", 1.20)
    w45 = (2 * PI * RPM_FIRING / 60)**2 * R / 1e3 * (1 + lam)
    for name, proj, cap, m, rep in (("Small-end bush", 25 * 24, 150, M_PISTON_GROUP, (1.85, 2.17)),
                                    ("Rod bearing", 48 * 20, 100, m_rec, (1.97, 2.43))):
        line(f"{name} capacity ratio, gas only", cap * proj / fg, "", rep[0])
        line(f"{name} capacity ratio, 4,500 rpm", cap * proj / (fg - m * w45), "", rep[1])

    head("PACKAGE D: CRANKSHAFT (Calderon)")
    th = math.radians(15)
    phi = math.asin(lam * math.sin(th))
    torque = fg * math.sin(th + phi) / math.cos(phi) * R + BMEP_TORQUE * vd / (4 * PI)
    sb = fg * PITCH / 4 / (PI * 48**3 / 32)
    tau = 16 * torque / (PI * 48**3)
    vm = math.sqrt(sb**2 + 3 * tau**2)
    line(f"Crankpin von Mises  SF {SY_STEEL / vm:.2f}", vm, "MPa", 135.0, 1)
    sb = fg / 2 * 34 / 2 / (PI * 56**3 / 32)
    tau = 16 * torque / (PI * 56**3)
    vm = math.sqrt(sb**2 + 3 * tau**2)
    line(f"Main journal von Mises  SF {SY_STEEL / vm:.1f}", vm, "MPa", 49.2, 1)
    p = fg / (56 * 22)
    line(f"Main bearing pressure  ratio {100 / p:.2f}", p, "MPa", 39.5, 1)

    print("\nSLIDER-CRANK: crank axis to wrist pin, mm")
    for a in (0, 65.83, 90, 180, 270):
        def pin(deg):
            q = math.radians(deg)
            return R * math.cos(q) + math.sqrt(ROD**2 - (R * math.sin(q))**2)
        print(f"  {a:>6} deg   cyl 1 and 4: {pin(a):8.3f}   cyl 2 and 3: {pin(a + 180):8.3f}")


if __name__ == "__main__":
    main()
