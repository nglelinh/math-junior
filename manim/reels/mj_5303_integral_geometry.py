"""Chapter 53 Lesson 03: Ứng dụng hình học của tích phân — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, glow_line, glow_dashed_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Mọi công thức diện tích và thể tích bằng tích phân đều xuất phát từ một ý tưởng: cắt lát mỏng rồi cộng dồn."),
    (7.6, "Để tính diện tích giữa hai đường cong f x và g x, hãy dựng một dải dọc siêu mảnh rộng dx."),
    (14.8, "Chiều cao mỗi dải luôn là trị tuyệt đối f x trừ g x. Quét dải dọc từ a đến b, ta phủ kín trọn vẹn phần diện tích."),
    (23.4, "Sang không gian ba chiều: khi quay đồ thị quanh trục Ox, mỗi lát dọc biến thành một đĩa tròn bán kính f x."),
    (32.0, "Diện tích mỗi đĩa tròn là pi nhân f x bình phương, nhân độ dày dx cho ra thể tích một lát mỏng."),
    (39.6, "Xếp chồng vô số đĩa tròn liên tiếp từ a đến b, ta thu được công thức thể tích khối tròn xoay quen thuộc."),
]


class IntegralGeometryScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Ứng dụng hình học Tích phân",
            "Cắt lát mỏng rồi cộng dồn: Diện tích & Khối tròn xoay",
        )

        # ACT 1: Area between f(x) = 1.6 - 0.35 x^2 and g(x) = 0.35 x^2 - 1.2 (intersect at x = +-2)
        ox, oy = 0.0, 0.25
        sx, sy = 1.32, 1.15

        def to_pt(x, y):
            return np.array([ox + x * sx, oy + y * sy, 0.0])

        def f1(x):
            return 1.6 - 0.35 * x * x

        def g1(x):
            return 0.35 * x * x - 1.2

        x_ax = Arrow(to_pt(-2.75, 0), to_pt(2.75, 0), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.04)
        y_ax = Arrow(to_pt(0, -2.6), to_pt(0, 2.75), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.04)
        lx = Text("x", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(x_ax.get_end(), DOWN, buff=0.12)
        ly = Text("y", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(y_ax.get_end(), RIGHT, buff=0.12)

        xs = np.linspace(-2.45, 2.45, 160)
        cf = VGroup(
            VMobject(stroke_color=CYAN, stroke_width=6.6, stroke_opacity=0.22).set_points_smoothly([to_pt(x, f1(x)) for x in xs]),
            VMobject(stroke_color=CYAN, stroke_width=3.0, stroke_opacity=0.96).set_points_smoothly([to_pt(x, f1(x)) for x in xs]),
        )
        cg = VGroup(
            VMobject(stroke_color=CORAL, stroke_width=6.6, stroke_opacity=0.22).set_points_smoothly([to_pt(x, g1(x)) for x in xs]),
            VMobject(stroke_color=CORAL, stroke_width=3.0, stroke_opacity=0.96).set_points_smoothly([to_pt(x, g1(x)) for x in xs]),
        )

        # Intersections at x = +-2, y = 0.2
        pL = to_pt(-2.0, 0.2)
        pR = to_pt(2.0, 0.2)
        oL = glow_orb(pL, GOLD, radius=0.086)
        oR = glow_orb(pR, GOLD, radius=0.086)

        self.set_top_info("1. Diện tích hình phẳng giới hạn bởi f(x) và g(x)", color="#7dd3fc")
        self.play(FadeIn(x_ax, y_ax, lx, ly, run_time=0.8), Create(cf, run_time=1.4), Create(cg, run_time=1.4), FadeIn(oL, oR, run_time=0.8), rate_func=EASE)

        # Sweeping vertical strip dx from -2 to +2
        x_tr = ValueTracker(-1.92)
        phase = ValueTracker(0.0)

        def build_area_sweep():
            xv = x_tr.get_value()
            xs_s = np.linspace(-2.0, xv, max(6, int((xv + 2.0) * 28)))
            poly_p = [to_pt(x, f1(x)) for x in xs_s] + [to_pt(x, g1(x)) for x in reversed(xs_s)]
            fill = Polygon(*poly_p, stroke_width=0, fill_color=SKY_BLUE, fill_opacity=0.26)
            p_top = to_pt(xv, f1(xv))
            p_bot = to_pt(xv, g1(xv))
            strip = glow_line(p_bot, p_top, GOLD, width=3.4)
            parts = streaming_particles(p_bot, p_top, phase.get_value(), GOLD_SOFT, seed=17, count=8)
            ot = glow_orb(p_top, CYAN, radius=0.072)
            ob = glow_orb(p_bot, CORAL, radius=0.072)
            return VGroup(fill, strip, parts, ot, ob)

        area_sweep = always_redraw(build_area_sweep)
        self.set_pill("S  =  ∫ₐᵇ |f(x) − g(x)| dx", color=GOLD, width=6.6)
        self.play(FadeIn(area_sweep, run_time=0.5), rate_func=EASE)
        self.play(x_tr.animate.set_value(1.92), phase.animate.increment_value(12.0), run_time=8.2, rate_func=EASE)
        self.wait(1.6)

        # ACT 2: Solid of Revolution around Ox
        act1 = VGroup(x_ax, y_ax, lx, ly, cf, cg, oL, oR, area_sweep)
        self.play(FadeOut(act1, run_time=0.9), rate_func=EASE)

        # New centered axes for solid of revolution: x in [-2.6, 2.8]
        rx0, ry0 = -2.2, 0.25
        rsx, rsy = 1.15, 1.15

        def to_r(x, y):
            return np.array([rx0 + x * rsx, ry0 + y * rsy, 0.0])

        def rad(x):
            return 0.72 + 0.58 * np.sin(0.85 * x + 0.35) + 0.18 * x

        rx_ax = Arrow(to_r(-0.4, 0), to_r(4.45, 0), buff=0, stroke_color="#64748b", stroke_width=2.2, max_tip_length_to_length_ratio=0.035)
        rlx = Text("Ox", font="Noto Sans", weight=BOLD, font_size=21, color=TEXT_SUB).next_to(rx_ax.get_end(), DOWN, buff=0.14)

        xs_r = np.linspace(0.0, 3.8, 120)
        top_c = VMobject(stroke_color=ICE_BLUE, stroke_width=3.0).set_points_smoothly([to_r(x, rad(x)) for x in xs_r])
        bot_c = VMobject(stroke_color=SKY_BLUE, stroke_width=2.2, stroke_opacity=0.65).set_points_smoothly([to_r(x, -rad(x)) for x in xs_r])

        def make_disk(xv, col=CYAN, fill_op=0.14, stroke_w=1.8):
            r = rad(xv) * rsy
            ell = Ellipse(width=0.42 * r, height=2.0 * r, stroke_color=col, stroke_width=stroke_w, fill_color=col, fill_opacity=fill_op)
            ell.move_to(to_r(xv, 0))
            return ell

        end_l = make_disk(0.0, INDIGO, 0.10, 1.8)
        end_r = make_disk(3.8, INDIGO, 0.10, 1.8)

        self.set_top_info("2. Khối tròn xoay quanh Ox — Xếp chồng các đĩa tròn", color=GOLD, bold=True)
        self.set_pill("Mỗi lát cắt là đĩa tròn:  dV = π [f(x)]² dx", color=CYAN, width=7.0)
        self.play(FadeIn(rx_ax, rlx, run_time=0.8), Create(top_c, run_time=1.4), Create(bot_c, run_time=1.4), FadeIn(end_l, end_r, run_time=0.8), rate_func=EASE)

        # Stack glowing translucent rings + active golden sweeping disk
        rings = VGroup(*[make_disk(xv, SKY_BLUE, 0.06, 1.1) for xv in np.linspace(0.35, 3.45, 11)])
        self.play(LaggedStart(*[FadeIn(rg) for rg in rings], lag_ratio=0.12, run_time=2.6), rate_func=EASE)

        xd = ValueTracker(0.2)

        def build_disk():
            xv = xd.get_value()
            d_ell = make_disk(xv, GOLD, 0.34, 2.8)
            p_c = to_r(xv, 0)
            p_t = to_r(xv, rad(xv))
            rad_seg = glow_line(p_c, p_t, GOLD, width=2.8)
            o_c = glow_orb(p_c, GOLD, radius=0.072)
            o_t = glow_orb(p_t, GOLD, radius=0.082)
            lbl_r = Text("R = f(x)", font="Noto Sans", weight=BOLD, font_size=20, color=GOLD).next_to(p_t, UP, buff=0.16)
            return VGroup(d_ell, rad_seg, o_c, o_t, lbl_r)

        live_disk = always_redraw(build_disk)
        self.play(FadeIn(live_disk, run_time=0.6), rate_func=EASE)
        self.play(xd.animate.set_value(3.55), run_time=7.6, rate_func=EASE)

        self.set_pill("V  =  π ∫ₐᵇ [f(x)]² dx", color=GOLD, width=6.6)
        self.play(xd.animate.set_value(1.9), run_time=4.8, rate_func=EASE)
        self.wait(2.2)
