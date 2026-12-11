"""Chapter 52 Lesson 03: Đường tiệm cận của đồ thị hàm số — Mathalon Studio style."""
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, BG_DARK, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, make_point_badge, glow_line, glow_dashed_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Đường tiệm cận là những đường thẳng mà đồ thị áp sát vô hạn khi đi ra rất xa."),
    (6.2, "Với hàm phân thức bậc nhất trên bậc nhất, tại x bằng một, mẫu số bằng không làm giá trị y bùng nổ."),
    (13.2, "Hai nhánh đồ thị dựng đứng áp sát bức tường x bằng một: đó là tiệm cận đứng."),
    (19.6, "Khi x chạy ra vô cực, đồ thị hạ dần và ôm sát đường nằm ngang y bằng một: đó là tiệm cận ngang."),
    (27.2, "Còn khi tử có bậc cao hơn mẫu một bậc, phép chia đa thức tách ra một đường thẳng nghiêng."),
    (34.6, "Khi x tiến ra vô cực, phần dư co dần về không, kéo khoảng cách thẳng đứng tới đường vàng về không."),
    (42.4, "Đường thẳng nghiêng đó chính là tiệm cận xiên — la bàn định hướng đồ thị ở vô cực."),
]


class AsymptotesScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Đường tiệm cận đồ thị",
            "Hành vi ở vô cực: Đứng, Ngang và Xiên",
        )

        ox, oy = 0.0, 0.0
        sx, sy = 0.72, 0.72

        def to_pt(x, y):
            return np.array([ox + x * sx, oy + y * sy, 0.0])

        x_axis = Arrow(to_pt(-5.2, 0), to_pt(5.2, 0), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.035)
        y_axis = Arrow(to_pt(0, -5.2), to_pt(0, 5.2), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.035)
        lbl_x = Text("x", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(x_axis.get_end(), DOWN, buff=0.12)
        lbl_y = Text("y", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(y_axis.get_end(), RIGHT, buff=0.12)

        self.play(FadeIn(x_axis, y_axis, lbl_x, lbl_y, run_time=0.8), rate_func=EASE)

        # ACT 1: y = (x + 1) / (x - 1) = 1 + 2/(x - 1)
        def f1(x):
            return 1.0 + 2.0 / (x - 1.0)

        xs_l = np.linspace(-4.8, 0.68, 150)
        xs_r = np.linspace(1.32, 4.8, 150)
        pts_l = [to_pt(x, f1(x)) for x in xs_l if abs(f1(x)) <= 5.2]
        pts_r = [to_pt(x, f1(x)) for x in xs_r if abs(f1(x)) <= 5.2]

        b1_l = VGroup(
            VMobject(stroke_color=SKY_BLUE, stroke_width=6.8, stroke_opacity=0.22).set_points_smoothly(pts_l),
            VMobject(stroke_color=ICE_BLUE, stroke_width=3.1, stroke_opacity=0.95).set_points_smoothly(pts_l),
        )
        b1_r = VGroup(
            VMobject(stroke_color=SKY_BLUE, stroke_width=6.8, stroke_opacity=0.22).set_points_smoothly(pts_r),
            VMobject(stroke_color=ICE_BLUE, stroke_width=3.1, stroke_opacity=0.95).set_points_smoothly(pts_r),
        )

        self.set_top_info("y = (x + 1) / (x − 1) = 1 + 2 / (x − 1)", color="#7dd3fc")
        self.set_caption("Đồ thị gồm hai nhánh phân tách tại x = 1")
        self.play(Create(b1_l, run_time=1.8), Create(b1_r, run_time=1.8), rate_func=EASE)

        # Vertical asymptote x = 1
        va = glow_dashed_line(to_pt(1.0, -5.0), to_pt(1.0, 5.0), CORAL, width=2.8, opacity=0.94)
        va_lbl = Text("TCĐ: x = 1", font="Noto Sans", weight=BOLD, font_size=21, color=CORAL).move_to(to_pt(2.55, 4.55))
        self.set_pill("x → 1⁺  ⇒  y → +∞   |   TCĐ: x = 1", color=CORAL, width=6.8)
        self.play(Create(va, run_time=1.0), FadeIn(va_lbl, run_time=0.7), rate_func=EASE)

        # Orb shooting up along x -> 1+
        t_va = ValueTracker(2.8)
        orb_va = always_redraw(lambda: VGroup(
            glow_line(to_pt(1.0, f1(t_va.get_value())), to_pt(t_va.get_value(), f1(t_va.get_value())), CORAL, width=2.4),
            glow_orb(to_pt(t_va.get_value(), f1(t_va.get_value())), CORAL, radius=0.082),
        ))
        self.play(FadeIn(orb_va, run_time=0.4), rate_func=EASE)
        self.set_caption("Khi x tiến sát 1, đồ thị dựng đứng áp sát bức tường")
        self.play(t_va.animate.set_value(1.42), run_time=4.8, rate_func=EASE)
        self.wait(0.8)

        # Horizontal asymptote y = 1
        ha = glow_dashed_line(to_pt(-5.0, 1.0), to_pt(5.0, 1.0), CYAN, width=2.8, opacity=0.94)
        ha_lbl = Text("TCN: y = 1", font="Noto Sans", weight=BOLD, font_size=21, color=CYAN).move_to(to_pt(-3.3, 1.55))
        self.set_pill("x → ±∞  ⇒  y → 1   |   TCN: y = 1", color=CYAN, width=6.8)
        self.set_caption("Khi x chạy ra xa vô tận, đồ thị ôm sát đường ngang y = 1")
        self.play(FadeOut(orb_va, run_time=0.4), Create(ha, run_time=1.0), FadeIn(ha_lbl, run_time=0.7), rate_func=EASE)

        # Orb gliding right towards +inf with shrinking vertical gap
        t_ha = ValueTracker(1.75)
        orb_ha = always_redraw(lambda: VGroup(
            glow_line(to_pt(t_ha.get_value(), 1.0), to_pt(t_ha.get_value(), f1(t_ha.get_value())), CYAN, width=2.6),
            glow_orb(to_pt(t_ha.get_value(), f1(t_ha.get_value())), CYAN, radius=0.082),
        ))
        self.play(FadeIn(orb_ha, run_time=0.4), rate_func=EASE)
        self.play(t_ha.animate.set_value(4.75), run_time=5.2, rate_func=EASE)
        self.wait(1.0)

        # ACT 2: Oblique asymptote y = 0.75 x + 0.5 + 1.4 / (x + 0.5)
        act1_grp = VGroup(b1_l, b1_r, va, va_lbl, ha, ha_lbl, orb_ha)
        self.play(FadeOut(act1_grp, run_time=1.0), rate_func=EASE)

        def line_obl(x):
            return 0.75 * x + 0.4

        def f2(x):
            return line_obl(x) + 1.4 / (x + 0.4)

        xs2_l = np.linspace(-4.8, -0.76, 150)
        xs2_r = np.linspace(-0.04, 4.8, 150)
        pts2_l = [to_pt(x, f2(x)) for x in xs2_l if abs(f2(x)) <= 5.2]
        pts2_r = [to_pt(x, f2(x)) for x in xs2_r if abs(f2(x)) <= 5.2]

        b2_l = VGroup(
            VMobject(stroke_color=INDIGO, stroke_width=6.8, stroke_opacity=0.22).set_points_smoothly(pts2_l),
            VMobject(stroke_color=ICE_BLUE, stroke_width=3.1, stroke_opacity=0.95).set_points_smoothly(pts2_l),
        )
        b2_r = VGroup(
            VMobject(stroke_color=INDIGO, stroke_width=6.8, stroke_opacity=0.22).set_points_smoothly(pts2_r),
            VMobject(stroke_color=ICE_BLUE, stroke_width=3.1, stroke_opacity=0.95).set_points_smoothly(pts2_r),
        )

        va2 = glow_dashed_line(to_pt(-0.4, -5.0), to_pt(-0.4, 5.0), CORAL, width=2.2, opacity=0.78)
        p_obl_1 = to_pt(-4.8, line_obl(-4.8))
        p_obl_2 = to_pt(4.8, line_obl(4.8))
        obl_line = glow_line(p_obl_1, p_obl_2, GOLD, width=3.0, opacity=0.95)
        obl_lbl = Text("TCX: y = ax + b", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).move_to(to_pt(-2.55, 2.35))

        phase = ValueTracker(0.0)
        parts_obl = always_redraw(lambda: streaming_particles(p_obl_1, p_obl_2, phase.get_value(), GOLD_SOFT, seed=29, count=16))

        self.set_top_info("y = ax + b + r / (mx + n)   (r / (mx + n) → 0)", color=GOLD, bold=True)
        self.set_caption("Phép chia đa thức tách ra đường tiệm cận xiên")
        self.play(Create(va2, run_time=0.8), Create(b2_l, run_time=1.8), Create(b2_r, run_time=1.8), rate_func=EASE)
        self.play(Create(obl_line, run_time=1.4), FadeIn(obl_lbl, parts_obl, run_time=0.9), rate_func=EASE)

        # Sliding orb with vertical gap d(x) -> 0
        t_ob = ValueTracker(0.35)

        def build_gap():
            x = t_ob.get_value()
            yf = f2(x)
            yl = line_obl(x)
            pf = to_pt(x, yf)
            pl = to_pt(x, yl)
            gap = abs(yf - yl)
            seg = glow_line(pl, pf, EMERALD, width=3.0)
            orb_c = glow_orb(pf, EMERALD, radius=0.082)
            orb_l = glow_orb(pl, GOLD, radius=0.068)
            tag = Text(f"Δy = {gap:.2f}", font="Noto Sans", weight=BOLD, font_size=20, color=EMERALD).next_to(pf, LEFT, buff=0.18)
            return VGroup(seg, orb_c, orb_l, tag)

        gap_vis = always_redraw(build_gap)
        self.set_pill("|f(x) − (ax + b)| → 0  khi  x → ±∞", color=GOLD, width=6.8)
        self.set_caption("Khoảng cách thẳng đứng tới tiệm cận xiên co dần về 0")
        self.play(FadeIn(gap_vis, run_time=0.6), rate_func=EASE)
        self.play(t_ob.animate.set_value(4.55), phase.animate.increment_value(12.0), run_time=7.8, rate_func=EASE)

        self.set_pill("Tiệm cận: La bàn định hướng đồ thị ở vô cực", color=GOLD, width=7.1)
        self.play(phase.animate.increment_value(8.0), run_time=4.8, rate_func=linear)
