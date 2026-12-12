"""Chapter 52 Lesson 02: Giá trị lớn nhất và giá trị nhỏ nhất — Mathalon Studio style."""
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, BG_DARK, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, make_point_badge, glow_line, glow_dashed_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Nhiều bạn hay nhầm cực đại với giá trị lớn nhất, nhưng chúng hoàn toàn khác nhau."),
    (6.2, "Xét một hàm liên tục trên đoạn đóng từ a đến b, bị chặn bởi hai bức tường biên."),
    (12.6, "Bên trong đoạn có một đỉnh cực đại cục bộ ở x bằng âm một và một đáy cực tiểu ở x bằng một."),
    (20.0, "Nhưng hãy nhìn đầu mút bên phải: đường cong vọt lên cao hơn hẳn ngọn đồi cực đại ở giữa."),
    (27.6, "Quét thanh ngang từ thấp lên cao, chạm điểm thấp nhất tại đáy cực tiểu: đó là giá trị nhỏ nhất."),
    (35.2, "Tiếp tục đẩy thanh ngang lên đỉnh cao nhất trên cả đoạn: nó dừng lại ngay tại đầu mút b."),
    (42.8, "Đó là lý do trên đoạn đóng, ta luôn phải so sánh hai đầu mút cùng các điểm có đạo hàm bằng không."),
]


class GlobalExtremaScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Giá trị lớn nhất & nhỏ nhất",
            "Cực trị cục bộ so với toàn cục trên đoạn [a; b]",
        )

        # f(x) = 0.25 x^3 - 0.75 x on [-2.0, 2.45]
        # f(-2.0) = -0.5, f(-1) = 0.5 (local max), f(1) = -0.5 (local min), f(2.45) = 1.84 (global max!)
        # Adjust slightly: f(x) = 0.28 x^3 - 0.84 x on [-1.85, 2.38]
        # f(-1.85) = -0.22, f(-1) = 0.56 (local max), f(1) = -0.56 (local min & global min), f(2.38) = 1.77 (global max!)
        ox, oy = -0.25, -0.35
        sx, sy = 1.28, 1.55

        def f(x):
            return 0.28 * (x ** 3) - 0.84 * x

        def to_pt(x, y):
            return np.array([ox + x * sx, oy + y * sy, 0.0])

        a, b = -1.85, 2.38

        # Axes
        x_axis = Arrow(to_pt(-2.35, 0), to_pt(2.85, 0), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.04)
        y_axis = Arrow(to_pt(0, -1.65), to_pt(0, 2.35), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.04)
        lbl_x = Text("x", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(x_axis.get_end(), DOWN, buff=0.14)
        lbl_y = Text("y", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(y_axis.get_end(), RIGHT, buff=0.14)

        self.set_top_info("f(x) liên tục trên đoạn đóng [a; b]", color="#7dd3fc")
        self.play(FadeIn(x_axis, y_axis, lbl_x, lbl_y, run_time=0.8), rate_func=EASE)

        # Boundary walls for [a; b]
        wall_a = glow_dashed_line(to_pt(a, -1.45), to_pt(a, 2.15), INDIGO, width=2.2, opacity=0.85)
        wall_b = glow_dashed_line(to_pt(b, -1.45), to_pt(b, 2.15), INDIGO, width=2.2, opacity=0.85)
        lbl_a = Text("a", font="Noto Serif", slant=ITALIC, weight=BOLD, font_size=24, color=INDIGO).next_to(to_pt(a, -1.45), DOWN, buff=0.14)
        lbl_b = Text("b", font="Noto Serif", slant=ITALIC, weight=BOLD, font_size=24, color=INDIGO).next_to(to_pt(b, -1.45), DOWN, buff=0.14)
        band = Polygon(
            to_pt(a, -1.45), to_pt(b, -1.45), to_pt(b, 2.15), to_pt(a, 2.15),
            stroke_width=0, fill_color=INDIGO, fill_opacity=0.06,
        )

        # Curve outside [a,b] faint, inside [a,b] bright
        xs_in = np.linspace(a, b, 200)
        pts_in = [to_pt(x, f(x)) for x in xs_in]
        c_glow = VMobject(stroke_color=SKY_BLUE, stroke_width=7.2, stroke_opacity=0.25).set_points_smoothly(pts_in)
        c_core = VMobject(stroke_color=ICE_BLUE, stroke_width=3.3, stroke_opacity=0.96).set_points_smoothly(pts_in)

        self.set_caption("Đoạn đóng [a; b] giữ trọn sợi dây đồ thị")
        self.play(FadeIn(band, lbl_a, lbl_b, run_time=0.8), Create(wall_a, run_time=0.9), Create(wall_b, run_time=0.9), rate_func=EASE)
        self.play(Create(c_glow, run_time=2.0), Create(c_core, run_time=2.0), rate_func=EASE)

        # Endpoints A and B
        pA = to_pt(a, f(a))
        pB = to_pt(b, f(b))
        orbA = glow_orb(pA, INDIGO, radius=0.082)
        badgeA = make_point_badge("A", pA, [-0.36, 0.34], INDIGO)
        orbB = glow_orb(pB, GOLD, radius=0.088)
        badgeB = make_point_badge("B", pB, [0.36, 0.28], GOLD)

        # Interior extrema C (local max at -1) and D (local min at 1)
        pC = to_pt(-1.0, f(-1.0))
        pD = to_pt(1.0, f(1.0))
        orbC = glow_orb(pC, EMERALD, radius=0.084)
        badgeC = make_point_badge("C", pC, [0.0, 0.42], EMERALD)
        tagC = Text("Cực đại cục bộ", font="Noto Sans", weight=BOLD, font_size=19, color=EMERALD).next_to(badgeC, UP, buff=0.10)

        orbD = glow_orb(pD, CORAL, radius=0.084)
        badgeD = make_point_badge("D", pD, [0.0, -0.42], CORAL)
        tagD = Text("Cực tiểu", font="Noto Sans", weight=BOLD, font_size=19, color=CORAL).next_to(badgeD, DOWN, buff=0.10)

        self.set_pill("4 ứng viên:  A(a),  C(cực đại),  D(cực tiểu),  B(b)", color=SKY_BLUE, width=7.2)
        self.set_caption("Bên trong có cực đại C và cực tiểu D")
        self.play(
            FadeIn(orbC, badgeC, tagC, orbD, badgeD, tagD, run_time=1.2),
            rate_func=EASE,
        )
        self.wait(2.2)

        self.set_caption("Đầu mút B vươn cao hơn hẳn đỉnh cực đại C")
        self.play(FadeIn(orbA, badgeA, orbB, badgeB, run_time=1.0), rate_func=EASE)

        # Compare height C vs B with dashed horizontal line from C
        cmp_line = glow_dashed_line(to_pt(a, f(-1.0)), to_pt(b, f(-1.0)), EMERALD, width=2.0, opacity=0.8)
        self.play(Create(cmp_line, run_time=1.4), rate_func=EASE)
        self.wait(2.4)

        # Horizontal scanning beam from bottom to top
        y_scan = ValueTracker(-1.25)
        phase = ValueTracker(0.0)

        def build_scan():
            yv = y_scan.get_value()
            p1 = to_pt(a - 0.15, yv)
            p2 = to_pt(b + 0.15, yv)
            col = GOLD if yv > 1.55 else (CORAL if abs(yv - f(1.0)) < 0.08 else CYAN)
            return VGroup(
                glow_line(p1, p2, col, width=2.8, opacity=0.92),
                streaming_particles(p1, p2, phase.get_value(), GOLD_SOFT if col == GOLD else col, seed=77, count=12),
            )

        scanner = always_redraw(build_scan)
        self.play(FadeIn(scanner, run_time=0.6), rate_func=EASE)

        # Stop at Global Min y = f(1)
        self.set_caption("Quét từ dưới lên: chạm đáy thấp nhất tại D")
        self.play(y_scan.animate.set_value(f(1.0)), phase.animate.increment_value(6.0), run_time=4.2, rate_func=EASE)

        min_line = glow_line(to_pt(a - 0.12, f(1.0)), to_pt(b + 0.12, f(1.0)), CORAL, width=2.6, opacity=0.92)
        min_lbl = Text("GTNN = m", font="Noto Sans", weight=BOLD, font_size=21, color=CORAL).next_to(to_pt(b + 0.12, f(1.0)), RIGHT, buff=0.10)
        if min_lbl.get_right()[0] > 3.9:
            min_lbl.move_to(to_pt(a + 0.55, f(1.0) - 0.25))
        self.set_pill("GTNN trên [a; b] đạt tại D  (m = f(1))", color=CORAL, width=6.8)
        self.play(Create(min_line, run_time=0.7), FadeIn(min_lbl, run_time=0.7), rate_func=EASE)
        self.play(phase.animate.increment_value(3.0), run_time=2.0, rate_func=linear)

        # Sweep all the way up past C to Global Max at B
        self.set_caption("Quét tiếp lên cao: đỉnh toàn cục nằm ngay tại biên B")
        self.play(y_scan.animate.set_value(f(b)), phase.animate.increment_value(10.0), run_time=6.4, rate_func=EASE)

        max_line = glow_line(to_pt(a - 0.12, f(b)), to_pt(b + 0.12, f(b)), GOLD, width=3.0, opacity=0.98)
        max_lbl = Text("GTLN = M = f(b)", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).move_to(to_pt(-0.2, f(b) + 0.28))
        self.set_pill("GTLN trên [a; b] đạt tại biên B  (M > f(C))", color=GOLD, width=7.1)
        self.play(Create(max_line, run_time=0.8), FadeIn(max_lbl, run_time=0.8), rate_func=EASE)
        self.play(phase.animate.increment_value(8.0), run_time=4.8, rate_func=linear)

        # Final takeaway
        self.set_pill("So sánh f(a), f(b) và các điểm f'(x) = 0", color=GOLD, width=7.0)
        self.set_caption("Trên đoạn đóng, đừng bao giờ quên kiểm tra hai đầu mút!")
        self.play(phase.animate.increment_value(9.0), run_time=5.4, rate_func=linear)
