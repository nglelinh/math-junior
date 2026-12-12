"""Chapter 53 Lesson 02: Tích phân — Tổng Riemann & Newton-Leibniz — Mathalon Studio style."""
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, glow_line, glow_dashed_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Làm thế nào để tính chính xác diện tích một hình thang cong không có cạnh thẳng?"),
    (6.2, "Ý tưởng của Riemann rất đơn giản: chia đoạn từ a đến b thành nhiều dải hình chữ nhật nhỏ."),
    (13.0, "Với bốn hình chữ nhật, phần răng cưa còn thô. Tăng lên tám rồi hai mươi dải, sai số co nhỏ nhanh chóng."),
    (21.2, "Khi số hình chữ nhật tiến ra vô hạn, phần răng cưa biến mất và tổng diện tích hội tụ về đúng diện tích thật."),
    (29.4, "Mỗi khi nhích biên phải thêm một lát siêu mảnh dx, diện tích tăng thêm đúng bằng f x nhân dx."),
    (37.4, "Suy ra đạo hàm của hàm diện tích chính là f x — biến bài toán diện tích thành tìm nguyên hàm."),
    (44.8, "Nhờ công thức Newton Leibniz, tích phân từ a đến b chỉ đơn giản là F tại b trừ F tại a."),
]


class DefiniteIntegralScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Tích phân xác định",
            "Từ tổng hình chữ nhật Riemann đến Newton – Leibniz",
        )

        ox, oy = -0.6, -2.35
        sx, sy = 1.45, 1.45

        def f(x):
            return 0.28 * (x - 0.5) ** 2 + 1.05 + 0.35 * np.sin(1.2 * x)

        def to_pt(x, y):
            return np.array([ox + x * sx, oy + y * sy, 0.0])

        a, b = -1.4, 2.6

        x_axis = Arrow(to_pt(-2.1, 0), to_pt(3.15, 0), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.04)
        y_axis = Arrow(to_pt(0, -0.5), to_pt(0, 4.1), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.04)
        lx = Text("x", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(x_axis.get_end(), DOWN, buff=0.12)
        ly = Text("y", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(y_axis.get_end(), RIGHT, buff=0.12)

        xs = np.linspace(-1.85, 2.95, 180)
        pts = [to_pt(x, f(x)) for x in xs]
        c_glow = VMobject(stroke_color=SKY_BLUE, stroke_width=7.0, stroke_opacity=0.24).set_points_smoothly(pts)
        c_core = VMobject(stroke_color=ICE_BLUE, stroke_width=3.2, stroke_opacity=0.96).set_points_smoothly(pts)

        wall_a = glow_dashed_line(to_pt(a, 0), to_pt(a, f(a)), INDIGO, width=2.2, opacity=0.9)
        wall_b = glow_dashed_line(to_pt(b, 0), to_pt(b, f(b)), INDIGO, width=2.2, opacity=0.9)
        la = Text("a", font="Noto Serif", slant=ITALIC, weight=BOLD, font_size=24, color=INDIGO).next_to(to_pt(a, 0), DOWN, buff=0.14)
        lb = Text("b", font="Noto Serif", slant=ITALIC, weight=BOLD, font_size=24, color=INDIGO).next_to(to_pt(b, 0), DOWN, buff=0.14)

        self.set_top_info("Diện tích hình thang cong dưới y = f(x) trên [a; b]", color="#7dd3fc")
        self.play(FadeIn(x_axis, y_axis, lx, ly, la, lb, run_time=0.8), Create(wall_a, run_time=0.8), Create(wall_b, run_time=0.8), rate_func=EASE)
        self.play(Create(c_glow, run_time=1.6), Create(c_core, run_time=1.6), rate_func=EASE)

        def make_riemann(n, fill_col=CYAN, stroke_op=0.85, fill_op=0.28):
            rects = VGroup()
            dx = (b - a) / n
            for i in range(n):
                xm = a + (i + 0.5) * dx
                h = f(xm)
                p0 = to_pt(a + i * dx, 0)
                p1 = to_pt(a + (i + 1) * dx, 0)
                p2 = to_pt(a + (i + 1) * dx, h)
                p3_ = to_pt(a + i * dx, h)
                rects.add(Polygon(p0, p1, p2, p3_, stroke_color=fill_col, stroke_width=1.4 if n <= 20 else 0.6, stroke_opacity=stroke_op, fill_color=fill_col, fill_opacity=fill_op))
            return rects

        r4 = make_riemann(4, CYAN, 0.9, 0.25)
        self.set_pill("Tổng Riemann:  n = 4  hình chữ nhật", color=CYAN, width=6.8)
        self.play(FadeIn(r4, run_time=1.4), rate_func=EASE)
        self.wait(2.4)

        r8 = make_riemann(8, CYAN, 0.85, 0.28)
        self.set_pill("Chia mịn hơn:  n = 8  hình chữ nhật", color=CYAN, width=6.8)
        self.play(Transform(r4, r8, run_time=1.8), rate_func=EASE)
        self.wait(2.0)

        r20 = make_riemann(20, SKY_BLUE, 0.72, 0.30)
        self.set_pill("Chia mịn hơn nữa:  n = 20  (sai số co nhỏ)", color=SKY_BLUE, width=6.9)
        self.play(Transform(r4, r20, run_time=2.0), rate_func=EASE)
        self.wait(2.2)

        # Exact smooth shaded area
        xs_ab = np.linspace(a, b, 120)
        poly_pts = [to_pt(a, 0)] + [to_pt(x, f(x)) for x in xs_ab] + [to_pt(b, 0)]
        exact_area = Polygon(*poly_pts, stroke_width=0, fill_color=SKY_BLUE, fill_opacity=0.28)
        self.set_pill("n → ∞  (Δx → 0)  ⇒  Diện tích chính xác S", color=EMERALD, width=7.0)
        self.play(FadeOut(r4, run_time=0.9), FadeIn(exact_area, run_time=1.2), rate_func=EASE)
        self.wait(2.6)

        # Fundamental Theorem intuition: sweeping slice ΔS ≈ f(x)·dx
        self.play(FadeOut(exact_area, run_time=0.7), rate_func=EASE)
        x_sw = ValueTracker(a + 0.15)
        phase = ValueTracker(0.0)

        def build_sweep():
            xv = x_sw.get_value()
            xs_sub = np.linspace(a, xv, max(6, int((xv - a) * 35)))
            p_sub = [to_pt(a, 0)] + [to_pt(x, f(x)) for x in xs_sub] + [to_pt(xv, 0)]
            fill = Polygon(*p_sub, stroke_width=0, fill_color=SKY_BLUE, fill_opacity=0.26)
            dx_w = 0.14
            h = f(xv)
            sl = Polygon(
                to_pt(xv, 0), to_pt(xv + dx_w, 0), to_pt(xv + dx_w, h), to_pt(xv, h),
                stroke_color=GOLD, stroke_width=2.0, fill_color=GOLD, fill_opacity=0.42,
            )
            edge = glow_line(to_pt(xv, 0), to_pt(xv, h), GOLD, width=2.8)
            orb = glow_orb(to_pt(xv, h), GOLD, radius=0.084)
            parts = streaming_particles(to_pt(xv, 0), to_pt(xv, h), phase.get_value(), GOLD_SOFT, seed=62, count=8)
            lbl_ds = Text("ΔS ≈ f(x)·dx", font="Noto Sans", weight=BOLD, font_size=20, color=GOLD).next_to(to_pt(xv, h), UP, buff=0.18)
            return VGroup(fill, sl, edge, parts, orb, lbl_ds)

        sweeper = always_redraw(build_sweep)
        self.set_pill("ΔS / Δx → f(x)   ⇒   S'(x) = f(x)", color=GOLD, width=6.9)
        self.play(FadeIn(sweeper, run_time=0.6), rate_func=EASE)
        self.play(x_sw.animate.set_value(b - 0.15), phase.animate.increment_value(12.0), run_time=7.8, rate_func=EASE)

        self.set_top_info("Công thức Newton – Leibniz", color=GOLD, bold=True)
        self.set_pill("∫ₐᵇ f(x) dx  =  F(b) − F(a)", color=GOLD, width=6.8)
        self.play(phase.animate.increment_value(10.0), run_time=6.4, rate_func=linear)
