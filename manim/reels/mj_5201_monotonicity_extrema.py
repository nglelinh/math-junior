"""Chapter 52 Lesson 01: Tính đơn điệu và cực trị của hàm số — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, BG_DARK, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    p3, glow_orb, make_point_badge, glow_line, glow_dashed_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Đạo hàm tại một điểm chính là hệ số góc của tiếp tuyến với đồ thị tại điểm đó."),
    (6.2, "Khi đạo hàm dương, tiếp tuyến hướng lên trên, kéo đồ thị đi lên: hàm số đồng biến."),
    (12.6, "Khi điểm trượt qua đỉnh, tiếp tuyến nằm ngang với đạo hàm bằng không rồi đổi sang dốc xuống."),
    (19.6, "Đạo hàm đổi dấu từ dương sang âm tạo thành cực đại. Khi đạo hàm âm, hàm số nghịch biến."),
    (27.0, "Qua đáy thung lũng, đạo hàm đổi dấu từ âm sang dương, tạo thành điểm cực tiểu."),
    (34.2, "Nhưng hãy cẩn thận: với hàm y bằng x mũ ba, tại gốc tọa độ, tiếp tuyến vẫn nằm ngang."),
    (41.2, "Đạo hàm bằng không nhưng không đổi dấu, đồ thị vẫn tiếp tục đi lên nên không phải cực trị."),
    (48.0, "Ghi nhớ: cực trị chỉ xuất hiện khi đạo hàm đổi dấu đi qua điểm tới hạn."),
]


class MonotonicityExtremaScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Tính đơn điệu và Cực trị",
            "Hệ số góc tiếp tuyến & quy tắc đổi dấu đạo hàm",
        )

        # Stage-centered axes: x in [-2.6, 2.6], y in [-2.2, 2.2]
        ox, oy = 0.0, 0.25
        sx, sy = 1.32, 1.35

        def to_pt(x, y):
            return np.array([ox + x * sx, oy + y * sy, 0.0])

        # Axes
        x_axis = Arrow(to_pt(-2.55, 0), to_pt(2.55, 0), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.04)
        y_axis = Arrow(to_pt(0, -2.05), to_pt(0, 2.05), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.04)
        lbl_x = Text("x", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(x_axis.get_end(), DOWN, buff=0.14)
        lbl_y = Text("y", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(y_axis.get_end(), RIGHT, buff=0.14)
        axes_grp = VGroup(x_axis, y_axis, lbl_x, lbl_y)

        def f(x):
            return (x ** 3) / 3.0 - x

        def df(x):
            return x ** 2 - 1.0

        xs = np.linspace(-2.15, 2.15, 200)
        pts_f = [to_pt(x, f(x)) for x in xs]
        curve_glow = VMobject(stroke_color=SKY_BLUE, stroke_width=7.0, stroke_opacity=0.22).set_points_smoothly(pts_f)
        curve_core = VMobject(stroke_color=ICE_BLUE, stroke_width=3.2, stroke_opacity=0.95).set_points_smoothly(pts_f)
        curve_grp = VGroup(curve_glow, curve_core)

        self.set_top_info("f(x) = x³/3 − x   |   f'(x) = x² − 1", color="#7dd3fc")
        self.play(FadeIn(axes_grp, run_time=0.8), Create(curve_glow, run_time=1.4), Create(curve_core, run_time=1.4), rate_func=EASE)
        self.set_caption("Tiếp tuyến cho biết hướng đi của đồ thị")
        self.wait(1.2)

        # Dynamic sliding orb + tangent line
        xt = ValueTracker(-1.95)
        phase = ValueTracker(0.0)

        def tangent_color(slope):
            if abs(slope) < 0.08:
                return GOLD
            return EMERALD if slope > 0 else CORAL

        def build_mover():
            x = xt.get_value()
            y = f(x)
            m = df(x)
            col = tangent_color(m)
            pt = to_pt(x, y)
            # Tangent direction in screen coords
            dx = 1.0
            dy = m
            vec = np.array([dx * sx, dy * sy, 0.0])
            vec = vec / np.linalg.norm(vec) * 1.15
            tline = glow_line(pt - vec, pt + vec, col, width=3.0)
            orb = glow_orb(pt, col, radius=0.082)
            return VGroup(tline, orb)

        mover = always_redraw(build_mover)
        self.play(FadeIn(mover, run_time=0.7), rate_func=EASE)

        # Slide up to local max x = -1
        self.set_pill("f'(x) > 0  →  Tiếp tuyến đi lên (Đồng biến)", color=EMERALD, width=7.0)
        self.play(xt.animate.set_value(-1.0), run_time=5.2, rate_func=EASE)

        # Lock Local Max at (-1, 2/3)
        p_max = to_pt(-1.0, f(-1.0))
        p_max_x = to_pt(-1.0, 0.0)
        v_max = glow_dashed_line(p_max_x, p_max, GOLD, width=2.4, opacity=0.92)
        orb_max = glow_orb(p_max, GOLD, radius=0.088)
        badge_max = make_point_badge("M", p_max, [-0.36, 0.36], GOLD)
        lbl_max_x = Text("-1", font="Noto Sans", weight=BOLD, font_size=20, color=GOLD).next_to(p_max_x, DOWN, buff=0.14)
        gold_h1 = glow_line(p_max - np.array([1.1, 0, 0]), p_max + np.array([1.1, 0, 0]), GOLD, width=2.6, opacity=0.9)
        part_max = always_redraw(lambda: streaming_particles(p_max - np.array([1.1, 0, 0]), p_max + np.array([1.1, 0, 0]), phase.get_value(), GOLD_SOFT, seed=11, count=10))

        self.set_pill("f'(-1) = 0  (đổi dấu + → −)  →  CỰC ĐẠI", color=GOLD, width=7.0)
        self.set_caption("Đạo hàm đổi dấu từ dương sang âm: Cực đại")
        self.play(Create(v_max, run_time=0.8), FadeIn(orb_max, badge_max, lbl_max_x, gold_h1, part_max, run_time=0.8), rate_func=EASE)
        self.play(phase.animate.increment_value(4.0), run_time=2.4, rate_func=linear)

        # Slide down through decreasing region to x = +1
        self.set_pill("f'(x) < 0  →  Tiếp tuyến đi xuống (Nghịch biến)", color=CORAL, width=7.0)
        self.set_caption("Trên khoảng (-1; 1), đạo hàm âm nên đồ thị đi xuống")
        self.play(xt.animate.set_value(1.0), phase.animate.increment_value(8.0), run_time=6.4, rate_func=EASE)

        # Lock Local Min at (1, -2/3)
        p_min = to_pt(1.0, f(1.0))
        p_min_x = to_pt(1.0, 0.0)
        v_min = glow_dashed_line(p_min_x, p_min, CYAN, width=2.4, opacity=0.92)
        orb_min = glow_orb(p_min, CYAN, radius=0.088)
        badge_min = make_point_badge("m", p_min, [0.36, -0.36], CYAN)
        lbl_min_x = Text("1", font="Noto Sans", weight=BOLD, font_size=20, color=CYAN).next_to(p_min_x, UP, buff=0.14)
        cyan_h2 = glow_line(p_min - np.array([1.1, 0, 0]), p_min + np.array([1.1, 0, 0]), CYAN, width=2.6, opacity=0.9)

        self.set_pill("f'(1) = 0  (đổi dấu − → +)  →  CỰC TIỂU", color=CYAN, width=7.0)
        self.set_caption("Đạo hàm đổi dấu từ âm sang dương: Cực tiểu")
        self.play(Create(v_min, run_time=0.8), FadeIn(orb_min, badge_min, lbl_min_x, cyan_h2, run_time=0.8), rate_func=EASE)

        # Continue up to x = 1.95
        self.play(xt.animate.set_value(1.90), phase.animate.increment_value(6.0), run_time=4.2, rate_func=EASE)

        # Sign strip at bottom inside stage
        strip_y = -3.35
        strip = VGroup(
            glow_line([-3.3, strip_y, 0], [-1.32, strip_y, 0], EMERALD, width=3.2),
            glow_line([-1.32, strip_y, 0], [1.32, strip_y, 0], CORAL, width=3.2),
            glow_line([1.32, strip_y, 0], [3.3, strip_y, 0], EMERALD, width=3.2),
            Text("+  (↗)", font="Noto Sans", weight=BOLD, font_size=21, color=EMERALD).move_to([-2.3, strip_y + 0.34, 0]),
            Text("−  (↘)", font="Noto Sans", weight=BOLD, font_size=21, color=CORAL).move_to([0.0, strip_y + 0.34, 0]),
            Text("+  (↗)", font="Noto Sans", weight=BOLD, font_size=21, color=EMERALD).move_to([2.3, strip_y + 0.34, 0]),
        )
        self.play(FadeIn(strip, run_time=0.9), rate_func=EASE)
        self.wait(1.6)

        # Act 2: Counterexample y = x^3 (f'(0) = 0 without sign change)
        old_scene_objs = VGroup(curve_grp, mover, v_max, orb_max, badge_max, lbl_max_x, gold_h1, part_max, v_min, orb_min, badge_min, lbl_min_x, cyan_h2, strip)
        self.play(FadeOut(old_scene_objs, run_time=1.0), rate_func=EASE)

        def g(x):
            return 0.45 * (x ** 3)

        def dg(x):
            return 1.35 * (x ** 2)

        xs2 = np.linspace(-1.62, 1.62, 180)
        pts_g = [to_pt(x, g(x)) for x in xs2]
        g_glow = VMobject(stroke_color=INDIGO, stroke_width=7.0, stroke_opacity=0.24).set_points_smoothly(pts_g)
        g_core = VMobject(stroke_color=ICE_BLUE, stroke_width=3.2, stroke_opacity=0.95).set_points_smoothly(pts_g)

        self.set_top_info("Phản ví dụ:  g(x) = x³   |   g'(x) = 3x² ≥ 0", color=INDIGO, bold=True)
        self.set_caption("Tại x = 0, tiếp tuyến nằm ngang nhưng không đổi dấu")
        self.play(Create(g_glow, run_time=1.2), Create(g_core, run_time=1.2), rate_func=EASE)

        xt2 = ValueTracker(-1.45)

        def build_mover2():
            x = xt2.get_value()
            y = g(x)
            m = dg(x)
            col = GOLD if abs(m) < 0.06 else EMERALD
            pt = to_pt(x, y)
            vec = np.array([1.0 * sx, m * sy, 0.0])
            vec = vec / np.linalg.norm(vec) * 1.2
            return VGroup(glow_line(pt - vec, pt + vec, col, width=3.0), glow_orb(pt, col, radius=0.082))

        mover2 = always_redraw(build_mover2)
        self.play(FadeIn(mover2, run_time=0.5), rate_func=EASE)
        self.play(xt2.animate.set_value(0.0), run_time=3.4, rate_func=EASE)

        p0 = to_pt(0.0, 0.0)
        orb0 = glow_orb(p0, GOLD, radius=0.088)
        badge0 = make_point_badge("O", p0, [-0.38, 0.36], GOLD)
        h0 = glow_line(p0 - np.array([1.3, 0, 0]), p0 + np.array([1.3, 0, 0]), GOLD, width=2.8)
        self.set_pill("g'(0) = 0  nhưng  + → +  →  KHÔNG CỰC TRỊ", color=CORAL, width=7.2)
        self.play(FadeIn(orb0, badge0, h0, run_time=0.7), rate_func=EASE)
        self.wait(1.0)
        self.play(xt2.animate.set_value(1.45), run_time=3.8, rate_func=EASE)

        self.set_pill("Cực trị  ⇔  f'(x) đổi dấu qua x₀", color=GOLD, width=6.6)
        self.set_caption("Chỉ khi đạo hàm đổi dấu mới có đỉnh hoặc đáy")
        self.wait(4.6)
