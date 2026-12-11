"""Chapter 52 Lesson 05: Ứng dụng đạo hàm vào tối ưu thực tiễn — Mathalon Studio style."""
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, BG_DARK, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, make_point_badge, glow_line, glow_dashed_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Mọi bài toán tối ưu thực tiễn đều là cuộc kéo co giữa hai xu hướng đối nghịch."),
    (6.2, "Giả sử ta có một tấm bìa vuông cạnh mười hai, cắt bốn góc vuông cạnh x rồi gấp thành hộp không nắp."),
    (13.8, "Nếu cắt x quá nhỏ, đáy hộp rất rộng nhưng thành hộp lại quá thấp nên thể tích bé."),
    (21.2, "Ngược lại, nếu cắt x quá lớn, hộp cao lên nhưng phần đáy lại co nhỏ gần như bằng không."),
    (28.8, "Thể tích V bằng x nhân mười hai trừ hai x bình phương tạo ra một đường cong có đỉnh cực đại duy nhất."),
    (36.8, "Đạo hàm bằng không ngay tại x bằng hai — điểm cân bằng hoàn hảo giữa chiều cao và diện tích đáy."),
    (44.4, "Lúc đó thể tích đạt lớn nhất bằng một trăm hai mươi tám. Đạo hàm biến bài toán khó thành điểm rơi chính xác."),
]


class OptimizationRealworldScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Tối ưu thực tiễn bằng Đạo hàm",
            "Cắt góc tấm bìa 12 × 12 để hộp có thể tích lớn nhất",
        )

        # Top sub-stage: 2D square sheet 12x12 centered at (0, 2.05), side = 3.24 -> scale 0.27 per unit
        sheet_cx, sheet_cy = 0.0, 2.05
        sheet_s = 3.24  # represents 12 units -> 0.27/unit
        u_scale = sheet_s / 12.0

        # Bottom sub-stage: Graph V(x) = x(12 - 2x)^2 on x in [0, 6], V in [0, 128]
        gx0, gy0 = -3.0, -3.55
        gsx = 6.0 / 6.0  # 1.0 per x-unit -> x in [0,6] maps to [-3.0, 3.0]
        gsy = 2.65 / 128.0  # V=128 maps to height 2.65 -> y = -0.90

        def V(x):
            return x * ((12.0 - 2.0 * x) ** 2)

        def dV(x):
            return (12.0 - 2.0 * x) * (12.0 - 6.0 * x)

        def to_g(x, v):
            return np.array([gx0 + x * gsx, gy0 + v * gsy, 0.0])

        # Static graph axes + full curve
        x_ax = Arrow(to_g(-0.2, 0), to_g(6.35, 0), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.035)
        y_ax = Arrow(to_g(0, -8), to_g(0, 146), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.04)
        lx = Text("x", font="Noto Serif", slant=ITALIC, font_size=21, color=TEXT_SUB).next_to(x_ax.get_end(), DOWN, buff=0.10)
        ly = Text("V(x)", font="Noto Serif", slant=ITALIC, font_size=21, color=TEXT_SUB).next_to(y_ax.get_end(), RIGHT, buff=0.10)
        lbl0 = Text("0", font="Noto Sans", font_size=18, color=TEXT_SUB).next_to(to_g(0, 0), DOWN + LEFT, buff=0.08)
        lbl6 = Text("6", font="Noto Sans", font_size=18, color=TEXT_SUB).next_to(to_g(6, 0), DOWN, buff=0.12)

        xs = np.linspace(0.0, 6.0, 180)
        pts_v = [to_g(x, V(x)) for x in xs]
        v_glow = VMobject(stroke_color=SKY_BLUE, stroke_width=6.8, stroke_opacity=0.22).set_points_smoothly(pts_v)
        v_core = VMobject(stroke_color=ICE_BLUE, stroke_width=3.1, stroke_opacity=0.96).set_points_smoothly(pts_v)

        # Dynamic x tracker
        xt = ValueTracker(0.55)
        phase = ValueTracker(0.0)

        def build_sheet():
            x = xt.get_value()
            dx = x * u_scale
            half = sheet_s / 2.0
            outer = Square(side_length=sheet_s, stroke_color=ICE_BLUE, stroke_width=2.4, fill_color="#0f1d38", fill_opacity=0.55).move_to([sheet_cx, sheet_cy, 0])
            base_s = max(0.05, sheet_s - 2.0 * dx)
            is_opt = abs(x - 2.0) < 0.08
            base_col = GOLD if is_opt else CYAN
            base = Square(side_length=base_s, stroke_color=base_col, stroke_width=2.6, fill_color=base_col, fill_opacity=0.22).move_to([sheet_cx, sheet_cy, 0])
            corners = VGroup()
            for sx_s in (-1, 1):
                for sy_s in (-1, 1):
                    c = Square(side_length=dx, stroke_color=CORAL, stroke_width=2.0, fill_color=CORAL, fill_opacity=0.35)
                    c.move_to([sheet_cx + sx_s * (half - dx / 2.0), sheet_cy + sy_s * (half - dx / 2.0), 0])
                    corners.add(c)
            # Crisp corner orbs & side label
            info = Text(f"x = {x:.2f}  |  đáy = {12 - 2*x:.1f}  |  V = {V(x):.1f}", font="Noto Sans", weight=BOLD, font_size=20, color=GOLD if is_opt else ICE_BLUE).move_to([0.0, 0.05, 0.0])
            return VGroup(outer, corners, base, info)

        def build_graph_mover():
            x = xt.get_value()
            v = V(x)
            dv = dV(x)
            col = GOLD if abs(dv) < 3.0 else (EMERALD if dv > 0 else CORAL)
            pt = to_g(x, v)
            p_base = to_g(x, 0)
            drop = glow_dashed_line(p_base, pt, col, width=2.2, opacity=0.85)
            # Tangent vector in screen space
            vec = np.array([1.0 * gsx, dv * gsy, 0.0])
            vec = vec / np.linalg.norm(vec) * 0.95
            tline = glow_line(pt - vec, pt + vec, col, width=2.8)
            orb = glow_orb(pt, col, radius=0.084)
            return VGroup(drop, tline, orb)

        sheet_dyn = always_redraw(build_sheet)
        graph_mover = always_redraw(build_graph_mover)

        self.set_top_info("V(x) = x(12 − 2x)²   trên   (0; 6)", color="#7dd3fc")
        self.set_caption("Cắt 4 góc vuông cạnh x từ tấm bìa vuông 12 × 12")
        self.play(FadeIn(sheet_dyn, run_time=1.2), FadeIn(x_ax, y_ax, lx, ly, lbl0, lbl6, run_time=1.0), rate_func=EASE)
        self.play(Create(v_glow, run_time=1.8), Create(v_core, run_time=1.8), FadeIn(graph_mover, run_time=0.8), rate_func=EASE)
        self.wait(1.8)

        # Small x demo
        self.set_pill("x nhỏ → Đáy rộng, thành thấp → V nhỏ", color=EMERALD, width=6.9)
        self.set_caption("Cắt x nhỏ: hộp nông nên thể tích chưa lớn")
        self.play(xt.animate.set_value(0.85), run_time=3.2, rate_func=EASE)
        self.wait(1.6)

        # Large x demo (sweep past peak to x = 4.9)
        self.set_pill("x quá lớn → Đáy co nhỏ → V sụt mạnh", color=CORAL, width=6.9)
        self.set_caption("Cắt x quá lớn: đáy hộp teo nhỏ, thể tích tụt nhanh")
        self.play(xt.animate.set_value(4.85), run_time=6.8, rate_func=EASE)
        self.wait(1.6)

        # Glide smoothly back to exact optimum x = 2.0
        self.set_caption("Tìm điểm cân bằng hoàn hảo nơi đạo hàm V'(x) = 0")
        self.play(xt.animate.set_value(2.0), run_time=6.4, rate_func=EASE)

        # Lock optimal peak at (2, 128) with golden horizontal tangent + streaming particles
        p_opt = to_g(2.0, 128.0)
        p_opt_x = to_g(2.0, 0.0)
        v_opt = glow_dashed_line(p_opt_x, p_opt, GOLD, width=2.8, opacity=0.95)
        h_opt = glow_line(p_opt - np.array([1.35, 0, 0]), p_opt + np.array([1.35, 0, 0]), GOLD, width=3.0, opacity=0.96)
        parts = always_redraw(lambda: streaming_particles(p_opt - np.array([1.35, 0, 0]), p_opt + np.array([1.35, 0, 0]), phase.get_value(), GOLD_SOFT, seed=88, count=14))
        orb_opt = glow_orb(p_opt, GOLD, radius=0.092)
        lbl_x2 = Text("2", font="Noto Sans", weight=BOLD, font_size=21, color=GOLD).next_to(p_opt_x, DOWN, buff=0.12)
        lbl_vmax = Text("Vmax = 128", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).next_to(p_opt, UP, buff=0.16)

        self.set_pill("V'(2) = 0   ⇒   x = 2,   Vmax = 128", color=GOLD, width=6.8)
        self.set_caption("Tại x = 2, tiếp tuyến nằm ngang: thể tích đạt cực đại 128")
        self.play(Create(v_opt, run_time=0.8), Create(h_opt, run_time=0.9), FadeIn(orb_opt, lbl_x2, lbl_vmax, parts, run_time=0.8), rate_func=EASE)
        self.play(phase.animate.increment_value(16.0), run_time=9.6, rate_func=linear)
