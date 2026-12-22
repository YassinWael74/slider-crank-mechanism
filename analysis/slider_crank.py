"""Kinematics of the in-line slider-crank (R2 = 40 mm, R3 = 120 mm, w2 = 10 rad/s).

Closed-form solution of the vector loop R2 + R3 = R1. Needs numpy; --gif also needs matplotlib.
    python slider_crank.py          print the table every 30 deg and the peaks
    python slider_crank.py --gif    also write slider_crank.gif
"""
import sys
import numpy as np

R2, R3, W2 = 40.0, 120.0, 10.0          # mm, mm, rad/s (constant, CCW)


def solve(t2):
    """Return th3, R1, w3, Vc, a3, Ac for crank angle t2 in radians."""
    t3 = np.arcsin(-R2 * np.sin(t2) / R3)
    r1 = R2 * np.cos(t2) + R3 * np.cos(t3)
    w3 = -W2 * R2 * np.cos(t2) / (R3 * np.cos(t3))
    vc = -W2 * R2 * np.sin(t2) - w3 * R3 * np.sin(t3)
    a3 = (W2**2 * R2 * np.sin(t2) + w3**2 * R3 * np.sin(t3)) / (R3 * np.cos(t3))
    ac = -W2**2 * R2 * np.cos(t2) - a3 * R3 * np.sin(t3) - w3**2 * R3 * np.cos(t3)
    return t3, r1, w3, vc, a3, ac


def table():
    print(" th2    th3(deg)  R1(mm)   w3(rad/s)  Vc(mm/s)  a3(rad/s2)  Ac(mm/s2)")
    for d in range(0, 361, 30):
        t3, r1, w3, vc, a3, ac = solve(np.radians(d))
        print(f"{d:4d}  {np.degrees(t3):8.2f}  {r1:7.2f}  {w3:9.3f}  {vc:8.1f}  {a3:9.2f}  {ac:10.1f}")
    d = np.linspace(0, 360, 36001)
    t3, r1, _, vc, _, ac = solve(np.radians(d))
    print(f"\nstroke            {np.ptp(r1):.2f} mm")
    print(f"peak speed        {abs(vc).max():.1f} mm/s at {d[abs(vc).argmax()]:.1f} deg")
    print(f"peak acceleration {abs(ac).max():.1f} mm/s2 at {d[abs(ac).argmax()]:.1f} deg")
    print(f"min transmission  {90 - np.degrees(abs(t3)).max():.1f} deg")


def gif(path="slider_crank.gif", frames=90):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.animation import FuncAnimation, PillowWriter
    bg, fg, muted = "#10161d", "#e8edf2", "#5d6b7a"
    crank, rod, slide = "#ff8a3d", "#5cc8ff", "#7ee0a1"
    fig, (a, b) = plt.subplots(2, 1, figsize=(7.2, 5.4), height_ratios=[1.25, 1], facecolor=bg)
    fig.subplots_adjust(left=.1, right=.97, top=.97, bottom=.11, hspace=.18)
    c = np.linspace(0, 2 * np.pi, 200)
    a.plot(R2 * np.cos(c), R2 * np.sin(c), color=muted, lw=1, ls="--")
    for y in (-10, 10):
        a.plot([58, 182], [y, y], color=muted, lw=2)
    a.set(xlim=(-52, 192), ylim=(-50, 50), aspect="equal", facecolor=bg)
    a.axis("off")
    block = plt.Rectangle((0, -9), 40, 18, color=slide, alpha=.9)
    a.add_patch(block)
    l3, = a.plot([], [], color=rod, lw=6, solid_capstyle="round")
    l2, = a.plot([], [], color=crank, lw=8, solid_capstyle="round")
    pins, = a.plot([], [], "o", color=fg, ms=6)
    d = np.linspace(0, 360, 361)
    v = solve(np.radians(d))[3]
    b.set_facecolor(bg)
    b.axhline(0, color=muted, lw=.8)
    b.plot(d, v, color=slide, lw=2)
    dot, = b.plot([], [], "o", color=fg, ms=8)
    b.set(xlim=(0, 360), xticks=range(0, 361, 60))
    b.set_xlabel("crank angle (deg)", color=fg)
    b.set_ylabel("slider velocity (mm/s)", color=fg)
    b.tick_params(colors=fg)
    for s in b.spines.values():
        s.set_visible(False)

    def step(i):
        t = 2 * np.pi * i / frames
        _, r1, _, vc, _, _ = solve(t)
        bx, by = R2 * np.cos(t), R2 * np.sin(t)
        l2.set_data([0, bx], [0, by])
        l3.set_data([bx, r1], [by, 0])
        pins.set_data([0, bx, r1], [0, by, 0])
        block.set_x(r1 - 20)
        dot.set_data([np.degrees(t)], [vc])

    FuncAnimation(fig, step, frames=frames).save(path, PillowWriter(fps=25), dpi=100, savefig_kwargs={"facecolor": bg})


if __name__ == "__main__":
    table()
    if "--gif" in sys.argv:
        gif()
