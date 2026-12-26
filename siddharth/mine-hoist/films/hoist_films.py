"""Five narrated films that follow one mine hoist through DPEN102, DPEN103 and DPEN141.

Build:  python make_narration.py  &&  bash build.sh
"""
import json
import re
from pathlib import Path

import numpy as np
from manim import *

ROOT = Path(__file__).resolve().parent
SCRIPT = json.loads((ROOT / "script.json").read_text())
DUR = json.loads((ROOT / "audio/durations.json").read_text())

BG, INK, MUTED = "#07131F", "#F4F7FB", "#AFC0D2"
BLUE_, YEL, GRN, COR, PUR, STEEL = "#4EA1FF", "#FFD166", "#55D6A5", "#FF7B72", "#B794F4", "#8FA6BD"


def T(s, size=26, color=INK, **k):
    return Text(s, font_size=size, color=color, font="Helvetica Neue", **k)


def M(s, size=40, color=INK):
    return MathTex(s, font_size=size, color=color)


def arrow(a, b, color, w=7):
    return Arrow(a, b, buff=0, color=color, stroke_width=w, max_tip_length_to_length_ratio=0.22,
                 max_stroke_width_to_length_ratio=20)


class Film(Scene):
    """Each beat starts one narration clip; at('phrase') waits until that phrase is spoken."""

    def setup(self):
        self.camera.background_color = BG
        self.rows = {r[0]: r for r in SCRIPT[type(self).__name__]}
        self.head = None
        self.cues = []

    def now(self):
        return float(self.renderer.time or 0)

    def beat(self, key):
        _, heading, self.text = self.rows[key]
        self.t0, self.d = self.now(), DUR[key]
        self.cues.append([key, self.t0])
        self.add_sound(str(ROOT / f"audio/{key}.wav"))
        new = T(heading, 36, weight=BOLD).to_edge(UP, buff=0.35)
        if self.head:
            self.play(FadeOut(self.head, run_time=0.25), FadeIn(new, run_time=0.4))
        else:
            self.play(FadeIn(new, run_time=0.4))
        self.head = new

    def at(self, phrase):
        assert phrase in self.text, phrase
        target = self.t0 + self.d * self.text.index(phrase) / len(self.text)
        gap = target - self.now()
        if gap > 0.05:
            self.wait(gap)

    def end(self):
        gap = self.t0 + self.d + 0.45 - self.now()
        if gap > 0.05:
            self.wait(gap)
        (ROOT / f"audio/{type(self).__name__}.cues.json").write_text(
            json.dumps(self.cues + [["end", self.now()]]))

    def wipe(self, *keep):
        gone = [m for m in self.mobjects if m is not self.head and m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=0.5)


def hoist(origin, deg=30.0, L=4.2, load=True):
    """Wall, boom, tie and load. The far end of the boom is the joint."""
    o = np.array(origin, float)
    j = o + RIGHT * L
    top = o + UP * L * np.tan(np.radians(deg))
    wall = Rectangle(width=0.3, height=4.2, color=STEEL, fill_color="#22384F", fill_opacity=1,
                     stroke_width=1).move_to(o + LEFT * 0.15 + UP * 1.3)
    boom = Line(o, j, color=STEEL, stroke_width=14)
    tie = Line(top, j, color=YEL, stroke_width=8)
    pins = VGroup(*[Dot(p, 0.1, color=INK) for p in (o, j, top)])
    g = VGroup(wall, boom, tie, pins)
    if load:
        rope = Line(j, j + DOWN * 0.8, color=INK, stroke_width=3)
        box = Rectangle(width=1.1, height=0.75, color=COR, fill_color=COR, fill_opacity=0.85).next_to(rope, DOWN, buff=0)
        g.add(rope, box, T("20 kN", 22, BG, weight=BOLD).move_to(box))
    return g


class Film1(Film):
    def construct(self):
        self.beat("f1a")
        h = hoist([-2.3, -0.6, 0])
        wall, boom, tie, pins, rope, box, lab = h
        self.play(FadeIn(wall), run_time=0.5)
        self.at("A horizontal arm")
        bl = T("boom", 26, STEEL).next_to(boom, DOWN, buff=0.2)
        self.play(Create(boom), FadeIn(pins[0]), FadeIn(bl))
        self.at("A sloping steel bar")
        tl = T("tie", 26, YEL).move_to(tie.get_center() + UP * 0.4 + RIGHT * 0.2)
        self.play(Create(tie), FadeIn(pins), FadeIn(tl))
        self.at("A load of twenty")
        self.play(Create(rope), FadeIn(box, lab, shift=DOWN * 0.3))
        self.at("We will use this one")
        names = VGroup(T("DPEN102  mechanics", 24, BLUE_), T("DPEN141  mathematics", 24, PUR),
                       T("DPEN103  materials", 24, GRN)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([4.8, 1, 0])
        self.play(LaggedStart(*[FadeIn(n, shift=LEFT * 0.3) for n in names], lag_ratio=0.4))
        self.end()

        self.beat("f1b")
        joint = pins[1].get_center()
        self.play(FadeOut(names, bl, tl), Create(DashedVMobject(Circle(0.5, color=INK).move_to(joint))), run_time=0.8)
        self.wait(1)
        self.wipe()
        o = np.array([-3.2, 0.2, 0])
        dot = Dot(o, 0.13, color=INK)
        self.play(FadeIn(dot), run_time=0.4)
        self.at("The load pulls")
        s = 0.062
        W = arrow(o, o + DOWN * 20 * s * 1.0, COR)
        wl = M(r"20\ \mathrm{kN}", 34, COR).next_to(W, DOWN, buff=0.12)
        self.play(GrowArrow(W), FadeIn(wl))
        self.at("The tie pulls up")
        c, sn = np.cos(PI / 6), 0.5
        tv = np.array([-c, sn, 0]) * 40 * s
        Ta = arrow(o, o + tv, YEL)
        tl = M("T", 42, YEL).next_to(o + tv, UL, buff=0.08)
        self.play(GrowArrow(Ta), FadeIn(tl))
        self.at("The boom is squashed")
        Ca = arrow(o, o + RIGHT * 34.64 * s, BLUE_)
        cl = M("C", 42, BLUE_).next_to(Ca, RIGHT, buff=0.12)
        self.play(GrowArrow(Ca), FadeIn(cl))
        self.end()

        self.beat("f1c")
        base = DashedLine(o, o + LEFT * 2.3, color=MUTED)
        arc = Arc(0.85, PI, -PI / 6, arc_center=o, color=INK)
        al = M(r"30^\circ", 30).move_to(o + np.array([-1.25, 0.32, 0]))
        self.play(FadeIn(base), Create(arc), FadeIn(al))
        self.at("The upward part")
        # Components are drawn tip to tail so that they add up to T.
        back = arrow(o, o + RIGHT * tv[0], GRN, 6)
        up = arrow(o + RIGHT * tv[0], o + tv, PUR, 6)
        ul = M(r"T\sin 30^\circ", 32, PUR).next_to(up, LEFT, buff=0.12)
        self.play(GrowArrow(up), FadeIn(ul))
        self.at("The backward part")
        bl = M(r"T\cos 30^\circ", 32, GRN).next_to(back, DOWN, buff=0.15)
        self.play(FadeOut(base), GrowArrow(back), FadeIn(bl))
        self.end()

        self.beat("f1d")
        eqs = VGroup(M(r"\text{up:}\quad T\sin 30^\circ = 20"), M(r"T = \frac{20}{0.5} = 40\ \mathrm{kN}", color=YEL),
                     M(r"\text{across:}\quad C = T\cos 30^\circ"), M(r"C = 40(0.866) = 34.6\ \mathrm{kN}", color=BLUE_)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([3.7, 0.1, 0])
        self.at("Upward, T sine")
        self.play(Write(eqs[0]))
        self.at("so T is forty")
        self.play(Write(eqs[1]))
        self.at("Sideways")
        self.play(Write(eqs[2]))
        self.at("which is about")
        self.play(Write(eqs[3]))
        self.end()

        self.beat("f1e")
        self.wipe()
        two = VGroup(M(r"T\sin\theta + 0\,C = 20", 42), M(r"-T\cos\theta + C = 0", 42)).arrange(DOWN, buff=0.35).move_to([0, 1.7, 0])
        self.play(Write(two))
        mat = M(r"\begin{bmatrix}\sin\theta & 0\\ -\cos\theta & 1\end{bmatrix}\begin{bmatrix}T\\ C\end{bmatrix}=\begin{bmatrix}20\\ 0\end{bmatrix}", 46).move_to([0, -0.3, 0])
        self.at("The unknowns are")
        self.play(Write(mat))
        self.at("The determinant")
        det = M(r"\det = (\sin\theta)(1) - (0)(-\cos\theta) = \sin\theta", 44, PUR).move_to([0, -2.4, 0])
        self.play(Write(det))
        self.end()

        self.beat("f1f")
        self.wipe()
        th = ValueTracker(30)
        base = np.array([-5.6, -1.2, 0])
        pic = always_redraw(lambda: hoist(base, th.get_value(), 4.2))
        ang = always_redraw(lambda: T(f"angle {th.get_value():.1f}°", 26).move_to([-3.4, -3.2, 0]))
        ax = Axes(x_range=[0, 30, 10], y_range=[0, 160, 40], x_length=5, y_length=3.7,
                  axis_config={"color": MUTED, "include_numbers": True, "font_size": 24}, tips=False).move_to([3.6, -0.5, 0])
        xl = T("tie angle (degrees)", 20, MUTED).next_to(ax, DOWN, buff=0.15)
        yl = T("T (kN)", 20, YEL).next_to(ax, UP, buff=0.12).align_to(ax, LEFT)
        curve = always_redraw(lambda: ax.plot(lambda x: 20 / np.sin(np.radians(x)), x_range=[th.get_value(), 30.01, 0.1], color=YEL))
        dot = always_redraw(lambda: Dot(ax.c2p(th.get_value(), 20 / np.sin(np.radians(th.get_value()))), color=INK))
        val = always_redraw(lambda: T(f"T = {20 / np.sin(np.radians(th.get_value())):.0f} kN      det = {np.sin(np.radians(th.get_value())):.2f}", 28, YEL).move_to([3.6, 2.35, 0]))
        self.play(FadeIn(pic, ang, ax, xl, yl), run_time=0.7)
        self.add(curve, dot, val)
        self.at("The upward share")
        self.play(th.animate.set_value(14.4775), run_time=5, rate_func=linear)
        self.at("T has doubled")
        self.play(Flash(dot.get_center(), color=INK), run_time=0.8)
        self.end()

        self.beat("f1g")
        self.play(th.animate.set_value(7.3), run_time=2.2)
        for m in (pic, ang, curve, dot, val):
            m.clear_updaters()
        flat = hoist(base, 0.01, 4.2)
        flat[2].set_stroke(width=5)
        z = T("T has no value      det = 0", 28, COR).move_to(val)
        self.play(Transform(pic, flat), FadeOut(dot), ReplacementTransform(val, z),
                  Transform(ang, T("angle 0°", 26).move_to(ang)), run_time=1)
        self.at("The matrix is singular")
        s1 = M(r"0\cdot T + 0\cdot C = 20", 38, COR).move_to([-3.4, 2.4, 0])
        self.play(Write(s1))
        self.end()


def curve_pts(ax):
    """An example structural steel curve: strain is not drawn to scale."""
    xs = [0, 2, 2.6, 3.4, 5, 7, 8.5, 9.6]
    ys = [0, 250, 252, 258, 350, 400, 385, 330]
    g = VMobject(color=YEL, stroke_width=6)
    g.set_points_as_corners([ax.c2p(0, 0), ax.c2p(2, 250)])
    rest = VMobject(color=YEL, stroke_width=6).set_points_smoothly([ax.c2p(x, y) for x, y in zip(xs[1:], ys[1:])])
    return g, rest


class Film2(Film):
    def construct(self):
        self.beat("f2a")
        bar = Rectangle(width=6, height=1.1, fill_color=STEEL, fill_opacity=0.9, stroke_width=0).move_to([-2, 0.8, 0])
        l = arrow([-5, 0.8, 0], [-6.6, 0.8, 0], YEL)
        r = arrow([1, 0.8, 0], [2.6, 0.8, 0], YEL)
        fl = M(r"40\ \mathrm{kN}", 34, YEL).next_to(r, UP, buff=0.15)
        self.play(FadeIn(bar), GrowArrow(l), GrowArrow(r), FadeIn(fl))
        self.at("Imagine cutting")
        cut = DashedLine([-2, 1.8, 0], [-2, -0.2, 0], color=COR, stroke_width=5)
        self.play(Create(cut))
        self.at("The cut face")
        face = Square(2.2, color=INK, fill_color=STEEL, fill_opacity=0.9).move_to([4.6, -1, 0])
        a = T("20 mm", 24).next_to(face, DOWN, buff=0.12)
        b = T("20 mm", 24).next_to(face, RIGHT, buff=0.12)
        self.play(FadeIn(face), FadeIn(a), FadeIn(b))
        self.at("so its area")
        ar = M(r"A = 20\times 20 = 400\ \mathrm{mm^2}", 40).move_to([-2, -1.6, 0])
        self.play(Write(ar))
        self.end()

        self.beat("f2b")
        self.play(FadeOut(bar, l, r, fl, cut, ar), run_time=0.5)
        dots = VGroup(*[Dot(face.get_corner(DL) + np.array([0.22 + 0.44 * i, 0.22 + 0.44 * k, 0]), 0.07, color=YEL)
                        for i in range(5) for k in range(5)])
        self.play(FadeIn(dots, lag_ratio=0.05))
        e1 = M(r"\sigma = \frac{F}{A} = \frac{40\,000\ \mathrm{N}}{400\ \mathrm{mm^2}}", 48).move_to([-2, 1, 0])
        self.at("Forty thousand")
        self.play(Write(e1))
        self.at("gives one hundred")
        e2 = M(r"\sigma = 100\ \mathrm{N/mm^2} = 100\ \mathrm{MPa}", 48, YEL).move_to([-2, -1, 0])
        self.play(Write(e2))
        self.end()

        self.beat("f2c")
        self.wipe()
        x0 = -5
        w = ValueTracker(6)
        orig = DashedVMobject(Rectangle(width=6, height=1, color=MUTED).move_to([x0 + 3, 1.2, 0]), 50)
        b2 = always_redraw(lambda: Rectangle(width=w.get_value(), height=1, fill_color=STEEL, fill_opacity=0.9, stroke_width=0).move_to([x0 + w.get_value() / 2, -0.4, 0]))
        L0 = T("original length", 24, MUTED).next_to(orig, RIGHT)
        self.play(FadeIn(orig, L0), FadeIn(b2))
        self.play(w.animate.set_value(7.2), run_time=1.6)
        br = BraceBetweenPoints([x0 + 6, -0.95, 0], [x0 + 7.2, -0.95, 0], color=COR)
        bt = T("stretch (drawn much larger)", 22, COR).next_to(br, DOWN)
        self.play(FadeIn(br, bt))
        self.at("Strain is the stretch")
        e = M(r"\varepsilon = \frac{\Delta L}{L_0}", 50).move_to([5.2, -2.1, 0])
        self.play(Write(e))
        self.end()

        self.beat("f2d")
        self.wipe()
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 450, 100], x_length=7.2, y_length=4.6, tips=False,
                  axis_config={"color": MUTED}, y_axis_config={"include_numbers": True, "font_size": 24}).move_to([-2.3, -0.5, 0])
        xl = T("strain (not to scale)", 21, MUTED).next_to(ax, DOWN, buff=0.15)
        yl = T("stress (MPa)", 21, MUTED).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        line, rest = curve_pts(ax)
        self.play(FadeIn(ax, xl, yl))
        self.at("The first part")
        self.play(Create(line), run_time=1.5)
        self.at("Let go anywhere")
        d = Dot(ax.c2p(0, 0), 0.1, color=INK)
        self.play(FadeIn(d), d.animate.move_to(ax.c2p(1.4, 175)), run_time=1)
        self.play(d.animate.move_to(ax.c2p(0, 0)), run_time=1)
        self.play(FadeOut(d), Create(rest), run_time=1.2)
        self.end()

        self.beat("f2e")
        p, q = ax.c2p(0.5, 62.5), ax.c2p(1.6, 200)
        run = Line(p, [q[0], p[1], 0], color=GRN, stroke_width=5)
        rise = Line([q[0], p[1], 0], q, color=PUR, stroke_width=5)
        self.play(Create(run), Create(rise))
        self.at("In mathematics")
        e = M(r"E = \frac{d\sigma}{d\varepsilon}", 52, PUR).move_to([4.6, 1.4, 0])
        self.play(Write(e))
        self.at("For steel")
        e2 = M(r"E \approx 200\,000\ \mathrm{MPa}", 38).move_to([4.6, 0, 0])
        self.play(Write(e2))
        self.end()

        self.beat("f2f")
        self.play(FadeOut(run, rise, e, e2), run_time=0.4)
        us = Dot(ax.c2p(0.8, 100), 0.12, color=GRN)
        ul = T("our tie, 100", 23, GRN).next_to(us, RIGHT, buff=0.2)
        self.play(FadeIn(us, scale=2), FadeIn(ul))
        self.at("The steel yields")
        y = Dot(ax.c2p(2, 250), 0.12, color=COR)
        yt = T("yield, 250", 23, COR).next_to(y, DR, buff=0.12)
        self.play(FadeIn(y, scale=2), FadeIn(yt))
        self.at("Two hundred and fifty divided")
        e = M(r"\text{factor of safety}", 34).move_to([4.6, 1.2, 0])
        e2 = M(r"\frac{250}{100} = 2.5", 52, GRN).next_to(e, DOWN, buff=0.35)
        self.play(FadeIn(e), Write(e2))
        self.end()

        self.beat("f2g")
        self.play(FadeOut(us, ul, e, e2), run_time=0.4)
        strips = VGroup()
        n = 8
        for i in range(n):
            x = 2 * i / n
            h = 250 * (i + 0.5) / n
            a, b = ax.c2p(x, 0), ax.c2p(x + 2 / n, h)
            strips.add(Rectangle(width=b[0] - a[0], height=b[1] - a[1], fill_color=BLUE_, fill_opacity=0.65,
                                 stroke_color=BG, stroke_width=1).move_to((a + b) / 2))
        self.at("Add up thin strips")
        self.play(LaggedStart(*[GrowFromEdge(s, DOWN) for s in strips], lag_ratio=0.2), run_time=2)
        self.at("That sum is")
        e = M(r"U = \int_0^{\varepsilon_y}\sigma\,d\varepsilon", 46, BLUE_).move_to([4.6, 1.5, 0])
        self.play(Write(e))
        self.at("Up to yield")
        tri = Polygon(ax.c2p(0, 0), ax.c2p(2, 0), ax.c2p(2, 250), fill_color=BLUE_, fill_opacity=0.7, stroke_width=0)
        e2 = M(r"U_r = \tfrac12\,\sigma_y\,\varepsilon_y = \frac{\sigma_y^2}{2E}", 42).move_to([4.6, 0, 0])
        self.play(FadeOut(strips), FadeIn(tri), Write(e2))
        self.at("Your materials notes")
        self.play(FadeIn(T("resilience", 34, BLUE_).move_to([4.6, -1.3, 0])))
        self.end()


def proj(p, c=np.array([-3.4, -2.4, 0]), s=3.0):
    """Oblique view of the unit cube: x comes toward the viewer, y right, z up."""
    x, y, z = p
    return c + s * np.array([y - 0.42 * x + 0.3, z - 0.30 * x + 0.3, 0])


class Film3(Film):
    def construct(self):
        self.beat("f3a")
        E = [((0, 0, 0), (1, 0, 0)), ((0, 0, 0), (0, 1, 0)), ((0, 0, 0), (0, 0, 1)), ((1, 0, 0), (1, 1, 0)), ((1, 0, 0), (1, 0, 1)),
             ((0, 1, 0), (1, 1, 0)), ((0, 1, 0), (0, 1, 1)), ((0, 0, 1), (1, 0, 1)), ((0, 0, 1), (0, 1, 1)), ((1, 1, 0), (1, 1, 1)),
             ((1, 0, 1), (1, 1, 1)), ((0, 1, 1), (1, 1, 1))]

        def cube(c, s=3.0, atoms=True):
            g = VGroup()
            for a, b in E:
                hid = (0, 0, 0) in (a, b)
                ln = Line(proj(a, c, s), proj(b, c, s), color=MUTED, stroke_width=3)
                g.add(DashedVMobject(ln, 14) if hid else ln)
            if atoms:
                for p in [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]:
                    g.add(Dot(proj(p, c, s), 0.13, color=BLUE_))
                for p in [(.5, .5, 0), (.5, .5, 1), (.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]:
                    g.add(Dot(proj(p, c, s), 0.13, color=GRN))
            return g
        bar = Rectangle(width=4, height=0.8, fill_color=STEEL, fill_opacity=0.9, stroke_width=0).move_to([-4.3, 0, 0])
        lens = Circle(0.35, color=YEL).move_to([-3, 0, 0])
        self.play(FadeIn(bar), Create(lens))
        self.at("They sit in")
        c1 = np.array([0.8, -1.9, 0])
        cb = cube(c1, 3.2)
        self.play(Create(Line([-2.65, 0, 0], [0.0, 0, 0], color=YEL, stroke_width=2)), FadeIn(cb, scale=0.4), run_time=1.2)
        self.at("We will use a face")
        t = VGroup(T("atom at each corner", 23, BLUE_), T("atom in each face", 23, GRN)).arrange(DOWN, aligned_edge=LEFT).move_to([-4.3, -1.8, 0])
        self.play(FadeIn(t))
        self.end()

        self.beat("f3b")
        self.wipe()
        rows = VGroup(*[VGroup(*[Dot([-4 + 0.75 * i + (0.375 if k % 2 else 0), -1.8 + 0.65 * k, 0], 0.27,
                                     color=GRN if k >= 3 else BLUE_) for i in range(10)]) for k in range(6)])
        self.play(FadeIn(rows))
        top = VGroup(*rows[3:])
        sl = DashedLine([-5, -0.18, 0], [5, -0.18, 0], color=COR)
        self.play(Create(sl), run_time=0.5)
        self.at("layers of atoms")
        self.play(top.animate.shift(RIGHT * 0.75), run_time=2.2)
        self.at("The question is")
        self.play(GrowArrow(arrow([3.6, 1, 0], [5.6, 1, 0], COR)))
        self.end()

        self.beat("f3c")
        self.wipe()
        a = PI / 6
        A = np.array([-5, -2.4, 0])
        ramp = Polygon(A, A + RIGHT * 6.5, A + RIGHT * 6.5 + UP * 6.5 * np.tan(a), color=STEEL, fill_color="#22384F", fill_opacity=1)
        u, n = np.array([np.cos(a), np.sin(a), 0]), np.array([-np.sin(a), np.cos(a), 0])
        ctr = A + u * 4 + n * 0.55
        blk = Square(1.1, color=YEL, fill_color=YEL, fill_opacity=0.85).rotate(a).move_to(ctr)
        W = 2.4
        wv = arrow(ctr, ctr + DOWN * W, COR)
        self.play(FadeIn(ramp, blk))
        self.at("and its weight")
        self.play(GrowArrow(wv), FadeIn(T("weight W", 24, COR).next_to(wv.get_end(), LEFT, buff=0.25).shift(UP * 0.3)))
        self.at("One part presses")
        n1 = arrow(ctr, ctr - n * W * np.cos(a), BLUE_)
        nl = M(r"W\cos\theta\ \text{into the surface}", 34, BLUE_).move_to([4.3, 0.9, 0])
        self.play(GrowArrow(n1), FadeIn(nl))
        self.at("The other part")
        s1 = arrow(ctr, ctr - u * W * np.sin(a), GRN)
        self.play(GrowArrow(s1), FadeIn(M(r"W\sin\theta\ \text{along the surface}", 34, GRN).move_to([4.3, 0.1, 0])))
        self.at("only that part")
        self.play(Indicate(s1, color=GRN, scale_factor=1.3))
        self.end()

        self.beat("f3d")
        self.wipe()
        cc = np.array([-4.2, -2.2, 0])
        S = 3.6
        P = lambda *p: proj(p, cc, S)
        cb = cube(cc, S, atoms=False)
        lab = VGroup(M("x", 32, MUTED).next_to(P(1, 0, 0), DL, buff=0.08), M("y", 32, MUTED).next_to(P(0, 1, 0), RIGHT, buff=0.12),
                     M("z", 32, MUTED).next_to(P(0, 0, 1), UL, buff=0.08))
        self.play(FadeIn(cb, lab))
        self.at("This triangle")
        tri = Polygon(P(1, 0, 0), P(0, 1, 0), P(0, 0, 1), color=BLUE_, fill_color=BLUE_, fill_opacity=0.4)
        self.play(FadeIn(tri))
        self.at("The arrow standing")
        k = 1 / 3
        nv = arrow(P(k, k, k), P(k + .5, k + .5, k + .5), YEL)
        nl = M(r"\mathbf n", 40, YEL).next_to(nv.get_start(), DOWN, buff=0.12)
        # The [111] arrow is foreshortened in this view, so also show its components.
        self.play(GrowArrow(nv), FadeIn(nl))
        self.at("with components")
        e = M(r"\mathbf n = \begin{bmatrix}1\\1\\1\end{bmatrix}", 44, YEL).move_to([3.6, 1.2, 0])
        self.play(Write(e))
        self.at("They are its Miller")
        e2 = M(r"\text{plane }(1\,1\,1)", 44, BLUE_).move_to([3.6, -0.8, 0])
        self.play(Write(e2))
        self.end()

        self.beat("f3e")
        self.play(FadeOut(e, e2), run_time=0.4)
        pv = arrow(P(0, 0, 0), P(0, 0, 1), COR)
        pl = M(r"\mathbf p", 40, COR).next_to(P(0, 0, .55), LEFT, buff=0.12)
        self.play(GrowArrow(pv), FadeIn(pl))
        self.at("A dot product compares")
        f = M(r"\cos\phi = \frac{\mathbf p\cdot\mathbf n}{|\mathbf p||\mathbf n|}", 40).move_to([3.7, 1.9, 0])
        self.play(Write(f))
        self.at("Pull with normal")
        v1 = M(r"\cos\phi = \frac{0+0+1}{(1)(\sqrt3)} = \frac{1}{\sqrt3}", 38, YEL).move_to([3.7, 0.3, 0])
        self.play(Write(v1))
        self.at("Pull with the slip")
        sv = arrow(P(0, 1, 0), P(0, 0, 1), GRN)
        sl = M(r"\mathbf s=(0,-1,1)", 32, GRN).next_to(P(0, .22, .78), RIGHT, buff=0.2)
        v2 = M(r"\cos\lambda = \frac{0+0+1}{(1)(\sqrt2)} = \frac{1}{\sqrt2}", 38, GRN).move_to([3.7, -1.3, 0])
        self.play(GrowArrow(sv), FadeIn(sl), Write(v2))
        self.end()

        self.beat("f3f")
        self.wipe()
        e0 = M(r"\tau = \frac{F\cos\lambda}{A/\cos\phi}", 52).move_to([0, 1.6, 0])
        self.play(Write(e0))
        self.at("The other appears")
        e1 = M(r"\tau = \sigma\,\cos\phi\,\cos\lambda", 52, YEL).move_to([0, 0, 0])
        self.play(Write(e1))
        self.at("Multiply them")
        e2 = M(r"\tau = 100\cdot\frac{1}{\sqrt3}\cdot\frac{1}{\sqrt2} = 40.8\ \mathrm{MPa}", 48, GRN).move_to([0, -1.7, 0])
        self.play(Write(e2))
        self.end()

        self.beat("f3g")
        self.wipe()
        th = ValueTracker(15)
        c = np.array([-4.2, -0.4, 0])

        def tilted():
            t = th.get_value() * DEGREES
            half = 0.7
            d = half * np.tan(t)
            top_ = Polygon(c + [-half, 2.2, 0], c + [half, 2.2, 0], c + [half, d, 0], c + [-half, -d, 0], stroke_width=0, fill_color=STEEL, fill_opacity=0.95)
            bot = Polygon(c + [-half, -2.2, 0], c + [half, -2.2, 0], c + [half, d, 0], c + [-half, -d, 0], stroke_width=0, fill_color="#5F7891", fill_opacity=0.95)
            return VGroup(top_, bot, Line(c + [-half, -d, 0], c + [half, d, 0], color=YEL, stroke_width=7),
                          arrow(c + UP * 2.2, c + UP * 3, COR), arrow(c + DOWN * 2.2, c + DOWN * 3, COR),
                          T(f"{th.get_value():.0f}°", 28, YEL).next_to(c + [half, d, 0], RIGHT))
        pic = always_redraw(tilted)
        ax = Axes(x_range=[0, 90, 15], y_range=[0, 60, 10], x_length=6, y_length=3.8, tips=False,
                  axis_config={"color": MUTED, "include_numbers": True, "font_size": 23}).move_to([2.7, -0.8, 0])
        f = lambda x: 50 * np.sin(2 * np.radians(x))
        gr = ax.plot(f, x_range=[0, 90], color=GRN)
        xl = T("tilt of the plane (degrees)", 20, MUTED).next_to(ax, DOWN, buff=0.25)
        yl = T("slip stress (MPa)", 20, GRN).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        d = always_redraw(lambda: Dot(ax.c2p(th.get_value(), f(th.get_value())), 0.1, color=INK))
        self.play(FadeIn(pic, ax, xl, yl), Create(gr))
        self.add(d)
        self.at("the slip stress is half")
        e = M(r"\tau = \tfrac12\,\sigma\sin 2\theta", 42).move_to([4, 2.3, 0])
        self.play(Write(e), th.animate.set_value(80), run_time=3)
        self.at("Its slope is zero")
        self.play(th.animate.set_value(45), run_time=1.5)
        self.play(Create(Line(ax.c2p(28, 50), ax.c2p(62, 50), color=COR, stroke_width=5)))
        self.end()


class Film4(Film):
    def construct(self):
        self.beat("f4a")
        X = lambda x: -4.4 + 2.2 * x
        yb = 1.9
        beam = Rectangle(width=8.8, height=0.22, fill_color=STEEL, fill_opacity=1, stroke_width=0).move_to([0, yb, 0])
        sup = VGroup(*[Triangle(color=INK, fill_color="#22384F", fill_opacity=1).scale(0.2).move_to([X(x), yb - 0.3, 0]) for x in (0, 4)])
        self.play(FadeIn(beam, sup))
        self.at("The load is spread")
        ld = VGroup(*[Arrow([X(x), yb + 0.75, 0], [X(x), yb + 0.12, 0], buff=0, color=COR, stroke_width=4, max_tip_length_to_length_ratio=0.3) for x in np.linspace(0, 4, 13)])
        lt = T("10 kN per metre", 22, COR).next_to(ld, RIGHT, buff=0.2).set_max_width(2.3)
        self.play(FadeIn(ld, shift=DOWN * 0.2), FadeIn(lt))
        self.at("so each support")
        rs = VGroup(*[VGroup(arrow([X(x) , yb - 1.35, 0], [X(x), yb - 0.5, 0], GRN), T("20 kN", 22, GRN).next_to([X(x), yb - 1.1, 0], RIGHT if x == 0 else LEFT, buff=0.15)) for x in (0, 4)])
        self.play(FadeIn(rs, shift=UP * 0.2))
        self.end()

        def ax(y, r, step, h, c, name):
            a = Axes(x_axis_config={"include_numbers": c != BLUE_}, x_range=[0, 4, 1], y_range=[-r if c == BLUE_ else 0, r, step], x_length=8.8, y_length=h, tips=False,
                     axis_config={"color": MUTED, "font_size": 20}, y_axis_config={"include_numbers": True}).move_to([0, y, 0])
            a.shift(RIGHT * (X(0) - a.c2p(0, 0)[0]))
            return a, T(name, 21, c).move_to([5.75, y, 0]).set_max_width(2.2)
        self.beat("f4b")
        self.play(FadeOut(rs), run_time=0.4)
        v, vn = ax(0.05, 20, 10, 1.9, BLUE_, "shear V (kN)")
        self.play(FadeIn(v, vn))
        self.at("You start with")
        t = ValueTracker(0.001)
        vg = always_redraw(lambda: v.plot(lambda x: 20 - 10 * x, x_range=[0, t.get_value()], color=BLUE_, stroke_width=5))
        wk = always_redraw(lambda: Line([X(t.get_value()), yb + 0.8, 0], [X(t.get_value()), -1.0, 0], color=YEL, stroke_width=2))
        self.add(vg, wk)
        self.at("Every metre")
        self.play(t.animate.set_value(4), run_time=5, rate_func=linear)
        self.end()

        self.beat("f4c")
        m, mn = ax(-2.4, 20, 10, 1.7, PUR, "moment M (kN m)")
        self.play(FadeIn(m, mn))
        vg.clear_updaters(); wk.clear_updaters(); self.remove(wk)
        q = ValueTracker(0.01)
        area = always_redraw(lambda: VGroup(
            v.get_area(v.plot(lambda x: 20 - 10 * x, x_range=[0, 4]), x_range=[0, min(q.get_value(), 2)], color=GRN, opacity=0.55),
            *([v.get_area(v.plot(lambda x: 20 - 10 * x, x_range=[0, 4]), x_range=[2, q.get_value()], color=COR, opacity=0.55)] if q.get_value() > 2.01 else [])))
        mg = always_redraw(lambda: m.plot(lambda x: 20 * x - 5 * x * x, x_range=[0, q.get_value()], color=PUR, stroke_width=5))
        self.add(area, mg)
        self.at("It climbs")
        self.play(q.animate.set_value(2), run_time=3, rate_func=linear)
        self.at("The peak is")
        pk = Dot(m.c2p(2, 20), 0.1, color=YEL)
        self.play(FadeIn(pk, scale=2), Create(DashedLine(v.c2p(2, 0), m.c2p(2, 20), color=YEL)))
        self.play(q.animate.set_value(4), run_time=1.6, rate_func=linear)
        self.end()

        self.beat("f4d")
        for g in (area, mg):
            g.clear_updaters()
        self.at("Integrate to go")
        dn = arrow([-6.3, 2, 0], [-6.3, -2.6, 0], GRN)
        dl = T("integrate", 22, GRN).rotate(PI / 2).next_to(dn, LEFT, buff=0.08)
        self.play(GrowArrow(dn), FadeIn(dl))
        self.at("Differentiate to come")
        up = arrow([-5.75, -2.6, 0], [-5.75, 2, 0], COR)
        ul = T("differentiate", 22, COR).rotate(PI / 2).next_to(up, RIGHT, buff=0.04)
        self.play(GrowArrow(up), FadeOut(dl), run_time=0.8)
        key = VGroup(T("down: integrate", 21, GRN), T("up: differentiate", 21, COR)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([-5.4, 3.1, 0])
        self.play(FadeIn(key))
        self.at("A maximum moment")
        self.play(Indicate(pk, scale_factor=2.2), FadeIn(M(r"\frac{dM}{dx}=V=0", 30, YEL).move_to([5.75, -1.2, 0])))
        self.end()

        self.beat("f4e")
        self.wipe()
        # Sagging beam piece: top fibres shorten, bottom fibres lengthen.
        R = 6.0
        cen = np.array([-2.6, 6.2, 0])
        arcs = VGroup()
        for i, y in enumerate(np.linspace(-0.9, 0.9, 7)):
            col = interpolate_color(ManimColor(INK), ManimColor(COR if y > 0 else BLUE_), abs(y) / 0.9)
            arcs.add(Arc(R + (-y), -PI / 2 - 0.42, 0.84, arc_center=cen, color=col, stroke_width=9))
        self.play(FadeIn(arcs))
        self.play(FadeIn(T("squeezed", 26, COR).move_to([-2.6, 1.75, 0])), FadeIn(T("stretched", 26, BLUE_).move_to([-2.6, -1.35, 0])))
        self.at("Along the middle")
        self.play(Indicate(arcs[3], color=YEL, scale_factor=1.02))
        self.at("The stress grows")
        o = np.array([4.2, 0.2, 0])
        prof = VGroup(Line(o + DOWN * 1.8, o + UP * 1.8, color=MUTED),
                      Polygon(o, o + UP * 1.7, o + UP * 1.7 + LEFT * 1.5, color=COR, fill_color=COR, fill_opacity=0.5),
                      Polygon(o, o + DOWN * 1.7, o + DOWN * 1.7 + RIGHT * 1.5, color=BLUE_, fill_color=BLUE_, fill_opacity=0.5))
        yb_ = DoubleArrow(o + RIGHT * 0.35, o + UP * 1.7 + RIGHT * 0.35, buff=0, color=YEL, stroke_width=4, max_tip_length_to_length_ratio=0.12)
        self.play(FadeIn(prof), FadeIn(yb_), FadeIn(M("y", 38, YEL).next_to(yb_, RIGHT, buff=0.1)))
        self.play(Write(M(r"\sigma = \frac{My}{I}", 46).move_to([4.2, -2.6, 0])))
        self.end()

        self.beat("f4f")
        self.wipe()
        c = np.array([-4.2, -0.4, 0])
        n = 12
        st = VGroup()
        for i in range(n):
            y = -2 + 4 * (i + .5) / n
            st.add(Rectangle(width=2, height=4 / n, stroke_color=BG, stroke_width=1, fill_color=YEL, fill_opacity=0.12 + 0.85 * (y / 2) ** 2).move_to(c + UP * y))
        self.play(LaggedStart(*[FadeIn(s) for s in st], lag_ratio=0.08))
        ce = DashedLine(c + LEFT * 1.4, c + RIGHT * 1.4, color=INK)
        dims = VGroup(T("100 mm", 20, MUTED).next_to(st, DOWN, buff=0.12), T("200 mm", 20, MUTED).rotate(PI / 2).next_to(st, LEFT, buff=0.45))
        self.play(Create(ce), FadeIn(dims))
        self.at("This integral")
        e = M(r"I = \int y^2\,dA = \frac{bh^3}{12}", 46, YEL).move_to([2.8, 2.0, 0])
        self.play(Write(e))
        self.at("Turn this plank")
        flat = Rectangle(width=4, height=2, fill_color=YEL, fill_opacity=0.35, stroke_color=YEL).move_to([2.8, -0.4, 0])
        self.play(FadeIn(flat))
        self.at("and I becomes")
        r = M(r"\frac{100(200)^3}{200(100)^3} = 4", 40, GRN).move_to([2.8, -2.5, 0])
        self.play(Write(r))
        self.end()

        self.beat("f4g")
        self.wipe()

        def slab(x, col, name):
            b = Rectangle(width=3.4, height=1.1, fill_color=col, fill_opacity=0.9, stroke_width=0).move_to([x, 0.4, 0])
            return b, T(name, 28, INK).next_to(b, UP, buff=0.35)
        b1, n1 = slab(-4.5, "#C9B79C", "ceramic")
        b2, n2 = slab(0, STEEL, "steel")
        b3 = VGroup(Rectangle(width=3.4, height=0.18, fill_color=BLUE_, fill_opacity=1, stroke_width=0).move_to([4.5, 0.86, 0]),
                    Rectangle(width=3.4, height=0.74, fill_color="#5b4a2f", fill_opacity=1, stroke_width=0).move_to([4.5, 0.4, 0]),
                    Rectangle(width=3.4, height=0.18, fill_color=BLUE_, fill_opacity=1, stroke_width=0).move_to([4.5, -0.06, 0]))
        n3 = T("sandwich panel", 28).next_to(b3, UP, buff=0.35)
        self.at("A ceramic")
        self.play(FadeIn(b1, n1))
        self.at("a small crack")
        cr = VMobject(color=COR, stroke_width=6).set_points_as_corners([[-4.5, -0.15, 0], [-4.42, 0.15, 0], [-4.56, 0.45, 0], [-4.46, 0.95, 0]])
        self.play(Create(cr), FadeIn(T("sudden fracture", 23, COR).move_to([-4.5, -0.75, 0])), run_time=0.8)
        self.at("Steel stretches")
        bent = ArcBetweenPoints([-1.7, 0.6, 0], [1.7, 0.6, 0], angle=0.7, color=STEEL, stroke_width=70)
        self.play(FadeIn(b2, n2))
        self.play(Transform(b2, bent), FadeIn(T("bends first", 23, GRN).move_to([0, -0.95, 0])))
        self.at("A sandwich panel")
        self.play(FadeIn(b3, n3), FadeIn(T("strong skins, light core", 23, BLUE_).move_to([4.5, -0.75, 0])))
        self.end()


class Film5(Film):
    def construct(self):
        self.beat("f5a")
        h = hoist([-6, -1.2, 0], 30, 3.6)
        ax0 = Axes(x_range=[0, 6, 1], y_range=[0, 120, 50], x_length=6, y_length=2.6, tips=False, axis_config={"color": MUTED},
                   y_axis_config={"include_numbers": True, "font_size": 22}).move_to([3, 0, 0])
        lb = VGroup(T("stress in the tie (MPa)", 21, YEL).next_to(ax0, UP, buff=0.15), T("lifts", 21, MUTED).next_to(ax0, DOWN, buff=0.15))
        self.play(FadeIn(h, ax0, lb))
        self.play(Create(ax0.plot(lambda x: 50 - 50 * np.cos(2 * PI * x), x_range=[0, 6, 0.02], color=YEL)), run_time=5, rate_func=linear)
        self.end()

        A = 100 * 1e7 ** 0.1
        S = lambda N: A * N ** -0.1
        self.beat("f5b")
        self.wipe()
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 300, 100], x_length=5.2, y_length=3.8, tips=False,
                  axis_config={"color": MUTED, "include_numbers": True, "font_size": 23}).move_to([-3.6, -0.5, 0])
        lb = VGroup(T("S (MPa), ordinary axes", 21, YEL).next_to(ax, UP, buff=0.15), T("N (millions of cycles)", 21, MUTED).next_to(ax, DOWN, buff=0.25))
        VGroup(ax, lb).shift(RIGHT * 3.6)
        self.play(FadeIn(ax, lb))
        self.at("On ordinary axes")
        g = ax.plot(lambda x: S(x * 1e6), x_range=[0.0002, 10, 0.005], color=YEL, stroke_width=5)
        self.play(Create(g), run_time=2.5)
        self.end()

        self.beat("f5c")
        self.play(VGroup(ax, lb, g).animate.shift(LEFT * 3.6), run_time=0.8)
        eq = VGroup(M(r"S = A\,N^{\,b}", 48), M(r"\log S = \log A + b\,\log N", 42, GRN)).arrange(DOWN, buff=0.45).move_to([3.4, 1.8, 0])
        self.at("S equals")
        self.play(Write(eq[0]))
        self.at("Log S equals")
        self.play(Write(eq[1]))
        self.at("That is the equation")
        ax2 = Axes(x_range=[3, 8, 1], y_range=[1.8, 2.6, 0.2], x_length=5, y_length=2.7, tips=False,
                   axis_config={"color": MUTED, "include_numbers": True, "font_size": 22}, y_axis_config={"decimal_number_config": {"num_decimal_places": 1}}).move_to([3.5, -1.4, 0])
        l2 = VGroup(T("log N", 20, MUTED).next_to(ax2, DOWN, buff=0.2), T("log S", 20, GRN).next_to(ax2, UP, buff=0.05).align_to(ax2, LEFT))
        g2 = ax2.plot(lambda x: np.log10(A) - 0.1 * x, x_range=[3, 8], color=GRN, stroke_width=5)
        self.play(FadeIn(ax2, l2), TransformFromCopy(g, g2), run_time=1.5)
        self.end()

        self.beat("f5d")
        self.wipe()
        L = [M(r"S = A\,N^{-1/10}", 46), M(r"N = \left(\frac{A}{S}\right)^{10}", 46), M(r"\frac{N_{\text{new}}}{N_{\text{old}}} = \left(\frac{S}{2S}\right)^{10} = \frac{1}{2^{10}} = \frac{1}{1024}", 46, COR)]
        VGroup(*L).arrange(DOWN, buff=0.55).move_to([0, -0.3, 0])
        self.play(Write(L[0]))
        self.at("Rearrange for N")
        self.play(Write(L[1]))
        self.at("Double the stress")
        self.play(Write(L[2]))
        self.end()

        self.beat("f5e")
        self.wipe()
        body = Rectangle(width=2.8, height=4.4, fill_color=STEEL, fill_opacity=0.9, stroke_width=0).move_to([-4, -0.5, 0])
        a = ValueTracker(0.3)
        cr = always_redraw(lambda: Polygon([-5.4, -0.62, 0], [-5.4, -0.38, 0], [-5.4 + a.get_value(), -0.5, 0], fill_color=BG, fill_opacity=1, stroke_width=0))
        tip = always_redraw(lambda: Dot([-5.4 + a.get_value(), -0.5, 0], 0.06 + 0.07 * a.get_value(), color=COR))
        al = always_redraw(lambda: VGroup(DoubleArrow([-5.4, -1.0, 0], [-5.4 + a.get_value(), -1.0, 0], buff=0, color=YEL, stroke_width=3, tip_length=0.12), M("a", 34, YEL).move_to([-5.4 + a.get_value() / 2, -1.35, 0])))
        self.play(FadeIn(body))
        self.add(cr, tip, al)
        self.play(a.animate.set_value(1.7), run_time=4, rate_func=lambda t: t ** 2)
        self.at("K, which is")
        self.play(Write(M(r"K = \sigma\sqrt{\pi a}", 54).move_to([2.6, 0.9, 0])))
        self.at("When K reaches")
        self.play(Write(M(r"K = K_{Ic}\ \Rightarrow\ \text{fracture}", 46, COR).move_to([2.6, -0.8, 0])))
        self.end()

        self.beat("f5f")
        self.wipe()
        th = ValueTracker(30)
        pic = always_redraw(lambda: hoist([-6, -0.8, 0], th.get_value(), 3.4))
        self.play(FadeIn(pic))
        self.at("Someone lowers")
        self.play(th.animate.set_value(14.4775), run_time=2.4)
        rows = [(r"\sin\theta", r"0.5\to 0.25", PUR), ("T", r"40\to 80\ \mathrm{kN}", BLUE_),
                (r"\sigma", r"100\to 200\ \mathrm{MPa}", YEL), ("N", r"10^7\to \text{about }10^4", COR)]
        for i, ((a_, b_, c_), ph) in enumerate(zip(rows, ["Sine theta halves", "The tension doubles", "The stress doubles", "For our example metal"])):
            y = 1.9 - 1.3 * i
            self.at(ph)
            self.play(FadeIn(M(a_, 46, c_).move_to([0.6, y, 0])), FadeIn(M(b_, 42).move_to([4, y, 0])),
                      *([GrowArrow(Arrow([0.6, y + 0.98, 0], [0.6, y + 0.38, 0], buff=0, color=MUTED, stroke_width=4))] if i else []), run_time=0.7)
        self.end()

        self.beat("f5g")
        self.wipe()
        stops = [("joint", "balance, determinant", BLUE_, "At the joint"), ("bar", "slope, area", YEL, "In the bar"),
                 ("crystal", "dot product", GRN, "In the crystal"), ("beam", "integrals", PUR, "On the beam"), ("calendar", "logarithms", COR, "On the calendar")]
        prev = None
        for i, (a_, b_, c_, ph) in enumerate(stops):
            x = -5.4 + 2.7 * i
            self.at(ph)
            cir = Circle(0.62, color=c_, fill_color=c_, fill_opacity=0.25).move_to([x, 0.7, 0])
            g = VGroup(cir, M(str(i + 1), 44, c_).move_to(cir), T(a_, 27, c_, weight=BOLD).move_to([x, -0.35, 0]), T(b_, 19, INK).move_to([x, -0.9, 0]))
            an = [FadeIn(g, shift=UP * 0.2)]
            if prev is not None:
                an.append(Create(Line([prev + 0.62, 0.7, 0], [x - 0.62, 0.7, 0], color=MUTED)))
            self.play(*an, run_time=0.7)
            prev = x
        self.at("At each stop, ask")
        self.play(FadeIn(T("DPEN102   |   DPEN141   |   DPEN103", 30, INK).move_to([0, -2.3, 0])))
        self.end()
