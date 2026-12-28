"""Chapter 56 Lesson 01: Khoảng biến thiên & Khoảng tứ phân vị — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, BG_DARK, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_MAIN, TEXT_SUB,
    glow_orb, glow_line, glow_dashed_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Làm sao đo độ phân tán của một mẫu số liệu ghép nhóm mà không bị đánh lừa bởi giá trị ngoại lệ?"),
    (7.6, "Khoảng biến thiên R lấy ngay đầu mút phải trừ đầu mút trái của các nhóm có tần số dương. Tính rất nhanh, nhưng cực kì nhạy cảm."),
    (17.2, "Hãy quan sát điều xảy ra khi xuất hiện duy nhất một giá trị ngoại lệ ở xa: khoảng biến thiên R lập tức bị kéo giãn phồng to gấp nhiều lần."),
    (27.0, "Ngược lại, khoảng tứ phân vị delta Q bằng Q 3 trừ Q 1 cắt bỏ hai mươi lăm phần trăm ở hai đầu, giữ lại đúng lõi năm mươi phần trăm ở giữa."),
    (36.8, "Nhờ thế, dù ngoại lệ kéo xa tới đâu, lõi tứ phân vị vẫn đứng vững không hề dịch chuyển, đồng thời tạo mốc Q 3 cộng một phẩy năm delta Q để phát hiện ngoại lệ."),
]


class RangeIQRScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Khoảng biến thiên & Tứ phân vị",
            "Độ bền vững của lõi 50% trước giá trị ngoại lệ",
        )

        # Axis mapping: value v in [0, 100] -> x in [-3.4, 3.4]
        def vx(v):
            return -3.4 + (v / 100.0) * 6.8

        y_axis = -0.35

        # Glowing horizontal number line
        axis = glow_line([vx(0), y_axis], [vx(100), y_axis], ICE_BLUE, width=2.4, opacity=0.85)
        ticks = VGroup()
        for val in [0, 20, 40, 60, 80, 100]:
            tx = vx(val)
            ticks.add(Line([tx, y_axis - 0.12, 0], [tx, y_axis + 0.12, 0], stroke_color=TEXT_SUB, stroke_width=1.6))
            ticks.add(Text(str(val), font="Noto Sans", font_size=18, color=TEXT_SUB).move_to([tx, y_axis - 0.36, 0]))

        # Grouped histogram bars for main cluster (salaries 6..26 million, peaking at 10..18)
        bins = [(6, 10, 0.9), (10, 14, 2.1), (14, 18, 2.55), (18, 22, 1.75), (22, 26, 0.75)]
        bars = VGroup()
        for a, b, h in bins:
            w = vx(b) - vx(a) - 0.04
            cx = (vx(a) + vx(b)) / 2
            rect = RoundedRectangle(
                corner_radius=0.06, width=w, height=h,
                stroke_color=SKY_BLUE, stroke_width=1.8, stroke_opacity=0.92,
                fill_color=SKY_BLUE, fill_opacity=0.28,
            ).move_to([cx, y_axis + h / 2 + 0.04, 0])
            bars.add(rect)

        # Q1 = 11.5, Q2 = 15.2, Q3 = 19.0 (invariant even with 1 outlier)
        q1_x, q2_x, q3_x = vx(11.5), vx(15.2), vx(19.0)
        y_box = -1.65

        iqr_box = RoundedRectangle(
            corner_radius=0.10, width=q3_x - q1_x, height=0.68,
            stroke_color=EMERALD, stroke_width=2.8, stroke_opacity=0.96,
            fill_color=EMERALD, fill_opacity=0.26,
        ).move_to([(q1_x + q3_x) / 2, y_box, 0])
        med_line = glow_line([q2_x, y_box - 0.34], [q2_x, y_box + 0.34], GOLD, width=3.0)

        q1_lbl = Text("Q₁", font="Noto Sans", weight=BOLD, font_size=20, color=EMERALD).move_to([q1_x, y_box - 0.62, 0])
        q3_lbl = Text("Q₃", font="Noto Sans", weight=BOLD, font_size=20, color=EMERALD).move_to([q3_x, y_box - 0.62, 0])
        iqr_lbl = Text("ΔQ = Q₃ − Q₁ (50% ở giữa)", font="Noto Sans", weight=BOLD, font_size=20, color=EMERALD).move_to([0.3, y_box - 1.18, 0])

        # Dynamic outlier position tracker
        max_v = ValueTracker(26.0)
        phase = ValueTracker(0.0)

        def build_range_overlay():
            mv = max_v.get_value()
            x_min = vx(6.0)
            x_max = vx(mv)
            g = VGroup()

            # Range bracket above the histogram
            y_rng = 3.15
            g.add(glow_dashed_line([x_min, y_axis + 0.08], [x_min, y_rng], CORAL, width=1.8, opacity=0.75))
            g.add(glow_dashed_line([x_max, y_axis + 0.08], [x_max, y_rng], CORAL, width=1.8, opacity=0.75))
            g.add(glow_line([x_min, y_rng], [x_max, y_rng], CORAL, width=3.4))
            g.add(glow_orb([x_min, y_rng], CORAL, radius=0.072))
            g.add(glow_orb([x_max, y_rng], CORAL, radius=0.078))
            if mv > 32:
                g.add(streaming_particles([x_min, y_rng], [x_max, y_rng], phase.get_value(), color=CORAL, seed=11, count=14))

            r_val = mv - 6.0
            r_txt = Text(f"R = {r_val:.0f}", font="Noto Sans", weight=BOLD, font_size=24, color=CORAL)
            r_txt.move_to([max(-2.1, min(2.3, (x_min + x_max) / 2)), y_rng + 0.42, 0])
            g.add(r_txt)

            # Outlier orb on axis when mv > 27
            if mv > 27.0:
                g.add(glow_orb([x_max, y_axis + 0.28], CORAL, radius=0.10))
                out_tag = Text("Ngoại lệ!", font="Noto Sans", weight=BOLD, font_size=20, color=CORAL)
                out_tag.move_to([min(3.0, x_max), y_axis + 0.78, 0])
                g.add(out_tag)

            # Whisker lines from Q1 to min and Q3 to max
            g.add(glow_line([x_min, y_box], [q1_x, y_box], ICE_BLUE, width=2.0, opacity=0.72))
            g.add(glow_line([q3_x, y_box], [x_max, y_box], CORAL if mv > 35 else ICE_BLUE, width=2.0, opacity=0.78))
            return g

        range_mob = always_redraw(build_range_overlay)

        # ACT 1: Clean data cluster
        self.set_top_info("Mẫu dữ liệu tập trung đều quanh 6 – 26", color="#7dd3fc")
        self.set_pill("R = aₖ₊₁ − a₁   (chỉ nhìn 2 đầu mút)", color=CYAN, width=6.9)
        self.play(FadeIn(axis, ticks, bars, run_time=1.3), rate_func=EASE)
        self.play(FadeIn(range_mob, run_time=1.1), rate_func=EASE)
        self.wait(11.5)

        # ACT 2: Single outlier shoots out to 95!
        self.set_top_info("Thêm 1 giá trị ngoại lệ = 95 → R phồng to!", color=CORAL, bold=True)
        self.set_pill("1 ngoại lệ kéo R từ 20 → 89!", color=CORAL, width=6.8)
        self.play(
            max_v.animate.set_value(95.0),
            phase.animate.set_value(6.0),
            run_time=6.8,
            rate_func=EASE,
        )
        self.play(phase.animate.set_value(10.0), run_time=4.2, rate_func=linear)

        # ACT 3: IQR core stays rock solid + outlier fence
        self.set_top_info("Lõi tứ phân vị ΔQ = Q₃ − Q₁ hoàn toàn bền vững!", color=EMERALD, bold=True)
        self.set_pill("ΔQ = Q₃ − Q₁  |  Ngoại lệ: x > Q₃ + 1,5·ΔQ", color=EMERALD, width=7.4)
        self.play(FadeIn(iqr_box, med_line, q1_lbl, q3_lbl, iqr_lbl, run_time=1.3), rate_func=EASE)

        fence_x = vx(19.0 + 1.5 * 7.5)  # 30.25
        fence_line = glow_dashed_line([fence_x, y_box - 0.55], [fence_x, 2.65], GOLD, width=2.6, opacity=0.95)
        fence_lbl = Text("Ngưỡng Q₃ + 1,5ΔQ", font="Noto Sans", weight=BOLD, font_size=19, color=GOLD).move_to([fence_x + 1.35, 2.35, 0])
        self.play(FadeIn(fence_line, fence_lbl, run_time=1.1), rate_func=EASE)
        self.play(
            phase.animate.set_value(18.0),
            iqr_box.animate.set_fill(EMERALD, opacity=0.40),
            run_time=10.5,
            rate_func=EASE,
        )
        self.wait(3.0)
