"""Chapter 56 Lesson 02: Phương sai & Độ lệch chuẩn — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, BG_DARK, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_MAIN, TEXT_SUB,
    glow_orb, glow_line, glow_dashed_line,
)

VO_CUES = [
    (0.4, "Hai máy sản xuất có cùng kích thước trung bình hai mươi hai mi-li-mét, nhưng một máy cực kì ổn định, còn máy kia lại dao động mạnh."),
    (9.2, "Nếu chỉ cộng các độ lệch c i trừ x ngang, các độ lệch âm bên trái và dương bên phải sẽ triệt tiêu nhau về đúng bằng không."),
    (17.8, "Để mọi độ lệch đều đóng góp dương, toán học bình phương từng khoảng cách thành các hình vuông diện tích c i trừ x ngang bình phương."),
    (27.0, "Trung bình cộng các bình phương đó chính là phương sai s bình. Rồi lấy căn bậc hai để trả về đúng đơn vị ban đầu, ta được độ lệch chuẩn s."),
    (36.8, "Quan sát khi dữ liệu dàn trải ra xa giá trị trung bình: các hình vuông phồng to, đẩy độ lệch chuẩn s tăng vọt. s càng nhỏ, hệ thống càng ổn định."),
]


class VarianceStdDevScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Phương sai & Độ lệch chuẩn",
            "Bình phương độ lệch để đo rủi ro quanh trung bình",
        )

        # Group centers c_i: 18, 20, 22, 24, 26 (mean = 22)
        centers = [18, 20, 22, 24, 26]
        xs = [-2.8, -1.4, 0.0, 1.4, 2.8]
        y_base = -1.65

        # Axis & mean vertical line
        axis = glow_line([-3.65, y_base], [3.65, y_base], ICE_BLUE, width=2.2, opacity=0.85)
        x_labels = VGroup(*[
            Text(str(c), font="Noto Sans", font_size=19, color=TEXT_SUB).move_to([x, y_base - 0.36, 0])
            for c, x in zip(centers, xs)
        ])
        mean_line = glow_dashed_line([0.0, y_base - 0.25], [0.0, 3.65], GOLD, width=2.6, opacity=0.92)
        mean_tag = Text("x̄ = 22", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).move_to([0.0, 3.92, 0])

        # Interpolation tracker: t = 0 -> tight (Machine A), t = 1 -> spread (Machine B)
        spread_t = ValueTracker(0.0)
        sq_alpha = ValueTracker(0.0)

        # Frequencies (n = 20):
        # Tight (t=0):  [0, 3, 14, 3, 0]  -> s^2 = (3*4 + 3*4)/20 = 1.20, s = 1.10
        # Spread (t=1): [5, 3,  4, 3, 5]  -> s^2 = (5*16 + 3*4 + 3*4 + 5*16)/20 = 9.20, s = 3.03
        n_tight = np.array([0.0, 3.0, 14.0, 3.0, 0.0])
        n_spread = np.array([5.0, 3.0, 4.0, 3.0, 5.0])

        def build_dist():
            t = spread_t.get_value()
            sa = sq_alpha.get_value()
            freqs = (1.0 - t) * n_tight + t * n_spread
            g = VGroup()

            # Compute live s^2 and s
            devs = np.array([-4.0, -2.0, 0.0, 2.0, 4.0])
            var_val = float(np.sum(freqs * (devs ** 2)) / 20.0)
            std_val = math.sqrt(var_val)

            col = interpolate_color(ManimColor(EMERALD), ManimColor(CORAL), t)
            for i, (x, f) in enumerate(zip(xs, freqs)):
                h = max(0.06, (f / 14.0) * 3.15)
                bar = RoundedRectangle(
                    corner_radius=0.07, width=0.96, height=h,
                    stroke_color=col, stroke_width=2.0, stroke_opacity=0.92,
                    fill_color=col, fill_opacity=0.28,
                ).move_to([x, y_base + h / 2 + 0.03, 0])
                g.add(bar)

                # Geometric deviation squares when sa > 0.02 and i != 2
                if sa > 0.02 and i != 2 and f > 0.35:
                    side = min(1.08, (abs(devs[i]) / 4.0) * 0.95) * (0.55 + 0.45 * (f / 5.0))
                    sq = RoundedRectangle(
                        corner_radius=0.05, width=side, height=side,
                        stroke_color=GOLD, stroke_width=2.0, stroke_opacity=0.92 * sa,
                        fill_color=GOLD, fill_opacity=0.22 * sa,
                    ).move_to([x, y_base + h + side / 2 + 0.16, 0])
                    g.add(sq)

            # Live readout card inside top-left / top-right of stage
            box_bg = RoundedRectangle(
                corner_radius=0.16, width=4.6, height=0.72,
                stroke_color=col, stroke_width=1.6, stroke_opacity=0.85,
                fill_color=BG_DARK, fill_opacity=0.88,
            ).move_to([0.0, -2.95, 0])
            readout = Text(
                f"s² = {var_val:.2f}    |    s = {std_val:.2f} mm",
                font="Noto Sans", weight=BOLD, font_size=22, color=col,
            ).move_to(box_bg.get_center())
            g.add(box_bg, readout)
            return g

        dist_mob = always_redraw(build_dist)

        # Signed deviation arrows (Act 1)
        arr_l = Arrow([0.0, 2.35, 0], [-1.4, 2.35, 0], buff=0.05, color=CORAL, stroke_width=4.0, max_tip_length_to_length_ratio=0.18)
        arr_r = Arrow([0.0, 2.35, 0], [1.4, 2.35, 0], buff=0.05, color=CYAN, stroke_width=4.0, max_tip_length_to_length_ratio=0.18)
        lbl_l = Text("−2", font="Noto Sans", weight=BOLD, font_size=21, color=CORAL).move_to([-0.7, 2.70, 0])
        lbl_r = Text("+2", font="Noto Sans", weight=BOLD, font_size=21, color=CYAN).move_to([0.7, 2.70, 0])
        cancel_lbl = Text("Σ nᵢ(cᵢ − x̄) = 0  (triệt tiêu!)", font="Noto Sans", weight=BOLD, font_size=21, color=TEXT_MAIN).move_to([0.0, 3.22, 0])

        # ACT 1: Tight distribution + signed deviations cancel out
        self.set_top_info("Máy A: dữ liệu co cụm sát trung bình x̄ = 22", color=EMERALD)
        self.set_pill("x̄ giống nhau nhưng độ phân tán rất khác!", color=CYAN, width=7.0)
        self.play(FadeIn(axis, x_labels, mean_line, mean_tag, dist_mob, run_time=1.4), rate_func=EASE)
        self.wait(7.5)

        self.set_top_info("Độ lệch âm (−) và dương (+) tự triệt tiêu về 0", color=CORAL)
        self.play(FadeIn(arr_l, arr_r, lbl_l, lbl_r, cancel_lbl, run_time=1.2), rate_func=EASE)
        self.wait(7.2)
        self.play(FadeOut(arr_l, arr_r, lbl_l, lbl_r, cancel_lbl, run_time=0.8), rate_func=EASE)

        # ACT 2: Square the deviations
        self.set_top_info("Bình phương (cᵢ − x̄)² ≥ 0 → Phương sai s²", color=GOLD, bold=True)
        self.set_pill("s² = (1/n) Σ nᵢ cᵢ² − x̄²   |   s = √s²", color=GOLD, width=7.2)
        self.play(sq_alpha.animate.set_value(1.0), run_time=2.2, rate_func=EASE)
        self.wait(11.0)

        # ACT 3: Morph from tight (Machine A) to spread (Machine B)
        self.set_top_info("Máy B: dữ liệu dạt ra xa → s tăng vọt!", color=CORAL, bold=True)
        self.set_pill("s càng nhỏ → càng ổn định, ít rủi ro", color=EMERALD, width=7.0)
        self.play(spread_t.animate.set_value(1.0), run_time=5.5, rate_func=EASE)
        self.wait(3.2)
        # Pulse back briefly to contrast Machine A vs B
        self.play(spread_t.animate.set_value(0.0), run_time=3.6, rate_func=EASE)
        self.wait(2.5)
