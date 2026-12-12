"""Chapter 53 Lesson 01: Nguyên hàm và hằng số C — Mathalon Studio style."""
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, make_point_badge, glow_line, glow_dashed_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Tại sao nguyên hàm của một hàm số luôn phải cộng thêm hằng số C?"),
    (5.8, "Đạo hàm cho biết độ dốc của tiếp tuyến tại mỗi hoành độ x."),
    (11.4, "Khi ta nhấc tịnh tiến toàn bộ đường cong y bằng x bình lên trên hoặc hạ xuống dưới, hình dáng của nó không đổi."),
    (19.6, "Tất cả tạo thành một gia đình vô số đường cong song song theo phương thẳng đứng."),
    (25.8, "Hãy kiểm tra tại cùng hoành độ x bằng một: ba tiếp tuyến trên ba đường cong khác nhau hoàn toàn song song."),
    (33.8, "Độ dốc đều bằng hai, nên đạo hàm của chúng giống hệt nhau bất kể hằng số C bằng bao nhiêu."),
    (41.0, "Chỉ khi biết thêm một điểm đi qua, như điểm A tọa độ một hai, ta mới ghim được duy nhất một đường cong với C bằng một."),
]


class AntiderivativeScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Nguyên hàm & Hằng số C",
            "Gia đình đường cong song song & điều kiện ban đầu",
        )

        ox, oy = 0.0, -0.35
        sx, sy = 1.25, 0.85

        def to_pt(x, y):
            return np.array([ox + x * sx, oy + y * sy, 0.0])

        x_axis = Arrow(to_pt(-2.8, 0), to_pt(2.8, 0), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.04)
        y_axis = Arrow(to_pt(0, -3.5), to_pt(0, 4.9), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.035)
        lx = Text("x", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(x_axis.get_end(), DOWN, buff=0.12)
        ly = Text("y", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(y_axis.get_end(), RIGHT, buff=0.12)

        self.set_top_info("f(x) = 2x   ⇒   F(x) = x² + C", color="#7dd3fc")
        self.play(FadeIn(x_axis, y_axis, lx, ly, run_time=0.8), rate_func=EASE)

        def make_parabola(c_val, color=ICE_BLUE, glow_col=SKY_BLUE, op=0.95):
            xs = np.linspace(-2.0, 2.0, 140)
            pts = [to_pt(x, 0.75 * x * x + c_val) for x in xs if -3.4 <= 0.75 * x * x + c_val <= 4.75]
            return VGroup(
                VMobject(stroke_color=glow_col, stroke_width=6.2, stroke_opacity=0.22 * op).set_points_smoothly(pts),
                VMobject(stroke_color=color, stroke_width=2.9, stroke_opacity=op).set_points_smoothly(pts),
            )

        c_tr = ValueTracker(0.0)
        live_curve = always_redraw(lambda: make_parabola(c_tr.get_value(), ICE_BLUE, SKY_BLUE, 0.96))
        c_readout = always_redraw(lambda: Text(
            f"C = {c_tr.get_value():+.1f}", font="Noto Sans", weight=BOLD, font_size=23, color=CYAN
        ).move_to(to_pt(-1.95, 3.85)))

        self.set_pill("Tịnh tiến theo trục Oy:  F(x) = x² + C", color=CYAN, width=6.9)
        self.play(FadeIn(live_curve, c_readout, run_time=1.2), rate_func=EASE)
        self.wait(1.6)

        # Slide C up and down, leaving family ghosts behind
        ghosts = VGroup()
        self.play(c_tr.animate.set_value(1.8), run_time=3.6, rate_func=EASE)
        g_top = make_parabola(1.8, INDIGO, INDIGO, 0.55)
        ghosts.add(g_top)
        self.add(g_top)

        self.play(c_tr.animate.set_value(-1.6), run_time=4.4, rate_func=EASE)
        g_bot = make_parabola(-1.6, INDIGO, INDIGO, 0.55)
        ghosts.add(g_bot)
        self.add(g_bot)

        self.play(c_tr.animate.set_value(0.0), run_time=3.2, rate_func=EASE)
        g_mid = make_parabola(0.0, INDIGO, INDIGO, 0.55)
        ghosts.add(g_mid)
        self.add(g_mid)

        # Show vertical line x = 1 and 3 parallel tangents on C = -1.6, 0.0, 1.8
        x0 = 1.0
        vline = glow_dashed_line(to_pt(x0, -3.2), to_pt(x0, 4.5), GOLD, width=2.2, opacity=0.82)
        lbl_x1 = Text("x = 1", font="Noto Sans", weight=BOLD, font_size=20, color=GOLD).next_to(to_pt(x0, -3.2), DOWN, buff=0.10)

        tans = VGroup()
        slope = 1.5 * x0  # d/dx (0.75 x^2) at x=1 -> 1.5
        t_vec = np.array([1.0 * sx, slope * sy, 0.0])
        t_vec = t_vec / np.linalg.norm(t_vec) * 0.95
        for cv in (-1.6, 0.0, 1.8):
            pt = to_pt(x0, 0.75 * x0 * x0 + cv)
            tans.add(glow_line(pt - t_vec, pt + t_vec, EMERALD, width=2.8))
            tans.add(glow_orb(pt, EMERALD, radius=0.082))

        self.set_pill("Tại x = 1: mọi tiếp tuyến song song  (F'(1) = 2)", color=EMERALD, width=7.1)
        self.play(Create(vline, run_time=1.0), FadeIn(lbl_x1, run_time=0.6), rate_func=EASE)
        self.play(FadeIn(tans, run_time=1.6), rate_func=EASE)
        self.wait(4.6)

        # Pin unique curve with initial condition A(1, 2) -> C = 1.0 (in scaled y: 0.75 + 1.0 = 1.75)
        self.play(FadeOut(tans, run_time=0.8), rate_func=EASE)
        pA = to_pt(1.0, 0.75 + 1.0)
        orbA = glow_orb(pA, GOLD, radius=0.092)
        badgeA = make_point_badge("A", pA, [0.42, -0.22], GOLD)
        lblA = Text("A(1; 2)", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).next_to(badgeA, RIGHT, buff=0.12)

        self.set_pill("Ghim qua A(1; 2)  ⇒  C = 1  (duy nhất!)", color=GOLD, width=6.9)
        self.play(FadeIn(orbA, badgeA, lblA, run_time=1.0), rate_func=EASE)
        self.play(c_tr.animate.set_value(1.0), run_time=3.6, rate_func=EASE)

        # Highlight locked golden curve
        locked = make_parabola(1.0, GOLD, GOLD_SOFT, 1.0)
        phase = ValueTracker(0.0)
        t_pin = glow_line(pA - t_vec, pA + t_vec, GOLD, width=2.8)
        parts = always_redraw(lambda: streaming_particles(pA - t_vec, pA + t_vec, phase.get_value(), GOLD_SOFT, seed=31, count=12))
        self.play(FadeIn(locked, t_pin, parts, run_time=1.0), rate_func=EASE)
        self.play(phase.animate.increment_value(12.0), run_time=6.4, rate_func=linear)
