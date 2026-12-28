"""Chapter 57 Lesson 02: Công thức xác suất toàn phần & Công thức Bayes — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, BG_DARK, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_MAIN, TEXT_SUB,
    glow_orb, glow_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Một xét nghiệm chính xác chín mươi lăm phần trăm báo dương tính. Liệu khả năng thực sự mắc bệnh có phải chín mươi lăm phần trăm không?"),
    (9.4, "Xét một nghìn người với tỉ lệ bệnh hiếm chỉ một phần trăm: chỉ có mười người thực sự bệnh, còn tới chín trăm chín mươi người hoàn toàn khoẻ mạnh."),
    (19.0, "Ở nhánh bệnh, chín mươi lăm phần trăm ra dương tính thật, tương đương chín phẩy năm người. Nhưng ở nhánh khoẻ, chỉ bốn phần trăm báo nhầm cũng tạo ra tới ba mươi chín phẩy sáu ca dương tính giả."),
    (31.2, "Cộng cả hai nhánh dương tính lại, ta có xác suất toàn phần P A ứng với bốn mươi chín phẩy một ca dương tính trên một nghìn người."),
    (40.4, "Công thức Bayes lấy riêng nhánh dương tính thật chia cho tổng dương tính: chín phẩy năm chia bốn mươi chín phẩy một, chỉ xấp xỉ mười chín phẩy bốn phần trăm!"),
]


class TotalProbBayesScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Xác suất toàn phần & Bayes",
            "Đảo chiều suy luận từ kết quả về nguyên nhân",
        )

        # Glowing 2-level tree in upper half (y in [0.1, 3.8])
        p_root = np.array([-3.1, 1.95, 0.0])
        p_b = np.array([-0.5, 3.05, 0.0])       # B: Bệnh (1%)
        p_nb = np.array([-0.5, 0.85, 0.0])      # B̅: Khỏe (99%)
        p_tp = np.array([2.55, 3.60, 0.0])      # B -> A (9.5)
        p_fn = np.array([2.55, 2.50, 0.0])      # B -> A̅ (0.5)
        p_fp = np.array([2.55, 1.40, 0.0])      # B̅ -> A (39.6)
        p_tn = np.array([2.55, 0.30, 0.0])      # B̅ -> A̅ (950.4)

        e_r_b = glow_line(p_root, p_b, CORAL, width=3.4)
        e_r_nb = glow_line(p_root, p_nb, SKY_BLUE, width=3.4)
        e_b_tp = glow_line(p_b, p_tp, GOLD, width=3.6)
        e_b_fn = glow_line(p_b, p_fn, TEXT_SUB, width=1.6, opacity=0.38)
        e_nb_fp = glow_line(p_nb, p_fp, CYAN, width=3.6)
        e_nb_tn = glow_line(p_nb, p_tn, TEXT_SUB, width=1.6, opacity=0.38)

        orbs = VGroup(
            glow_orb(p_root, ICE_BLUE, 0.09),
            glow_orb(p_b, CORAL, 0.088),
            glow_orb(p_nb, SKY_BLUE, 0.088),
            glow_orb(p_tp, GOLD, 0.095),
            glow_orb(p_fn, TEXT_SUB, 0.06),
            glow_orb(p_fp, CYAN, 0.095),
            glow_orb(p_tn, TEXT_SUB, 0.06),
        )

        lbl_root = Text("1000\nngười", font="Noto Sans", weight=BOLD, font_size=17, color=ICE_BLUE).move_to([-3.1, 1.28, 0])
        lbl_b = Text("Bệnh: 1% (10)", font="Noto Sans", weight=BOLD, font_size=18, color=CORAL).move_to([-1.85, 2.95, 0])
        lbl_nb = Text("Khỏe: 99% (990)", font="Noto Sans", weight=BOLD, font_size=18, color=SKY_BLUE).move_to([-1.85, 0.92, 0])

        lbl_tp_edge = Text("95%", font="Noto Sans", weight=BOLD, font_size=17, color=GOLD).move_to([0.95, 3.55, 0])
        lbl_tp_end = Text("+ Thật: 9,5", font="Noto Sans", weight=BOLD, font_size=18, color=GOLD).move_to([2.65, 3.98, 0])

        lbl_fp_edge = Text("4% nhầm", font="Noto Sans", weight=BOLD, font_size=17, color=CYAN).move_to([0.95, 1.38, 0])
        lbl_fp_end = Text("+ Giả: 39,6", font="Noto Sans", weight=BOLD, font_size=18, color=CYAN).move_to([2.65, 1.78, 0])

        phase = ValueTracker(0.0)
        parts = always_redraw(lambda: VGroup(
            streaming_particles(p_root, p_b, phase.get_value(), color=CORAL, seed=3, count=8),
            streaming_particles(p_b, p_tp, phase.get_value(), color=GOLD, seed=4, count=8),
            streaming_particles(p_root, p_nb, phase.get_value(), color=SKY_BLUE, seed=5, count=12),
            streaming_particles(p_nb, p_fp, phase.get_value(), color=CYAN, seed=6, count=12),
        ))

        # Proportional comparison bar in lower half (y in [-3.4, -0.5])
        bar_title = Text("Tổng số ca báo Dương tính P(A): 49,1 / 1000", font="Noto Sans", weight=BOLD, font_size=20, color=TEXT_MAIN).move_to([0.0, -0.75, 0])

        total_w = 6.6
        tp_w = total_w * (9.5 / 49.1)   # ~1.28
        fp_w = total_w - tp_w           # ~5.32
        x_left = -total_w / 2

        bar_tp = RoundedRectangle(
            corner_radius=0.10, width=tp_w, height=0.88,
            stroke_color=GOLD, stroke_width=2.6, fill_color=GOLD, fill_opacity=0.45,
        ).move_to([x_left + tp_w / 2, -1.60, 0])
        bar_fp = RoundedRectangle(
            corner_radius=0.10, width=fp_w, height=0.88,
            stroke_color=CYAN, stroke_width=2.4, fill_color=CYAN, fill_opacity=0.25,
        ).move_to([x_left + tp_w + fp_w / 2, -1.60, 0])

        txt_tp = Text("9,5", font="Noto Sans", weight=BOLD, font_size=20, color=GOLD).move_to(bar_tp.get_center())
        txt_fp = Text("39,6 (Dương tính giả áp đảo!)", font="Noto Sans", weight=BOLD, font_size=20, color=CYAN).move_to(bar_fp.get_center())

        bayes_card = RoundedRectangle(
            corner_radius=0.18, width=6.8, height=0.92,
            stroke_color=EMERALD, stroke_width=2.2, fill_color=BG_DARK, fill_opacity=0.92,
        ).move_to([0.0, -3.00, 0])
        bayes_txt = Text("P(Bệnh | +) = 9,5 / (9,5 + 39,6) ≈ 19,4%", font="Noto Sans", weight=BOLD, font_size=22, color=EMERALD).move_to(bayes_card.get_center())

        # ACT 1: Level 1 cause branches
        self.set_top_info("Tầng 1 (Nguyên nhân): Tỉ lệ bệnh nền chỉ 1%", color="#7dd3fc")
        self.set_pill("Bệnh hiếm 1%  |  Độ nhạy 95%  |  Báo nhầm 4%", color=CYAN, width=7.2)
        self.play(FadeIn(e_r_b, e_r_nb, orbs[0], orbs[1], orbs[2], lbl_root, lbl_b, lbl_nb, run_time=1.4), rate_func=EASE)
        self.wait(15.5)

        # ACT 2: Level 2 positive paths + streaming particles
        self.set_top_info("Tầng 2 (Kết quả): Cả hai nhánh đều sinh ra Dương tính!", color=GOLD, bold=True)
        self.set_pill("P(A) = P(B)·P(A|B) + P(B̄)·P(A|B̄)", color=GOLD, width=7.0)
        self.play(
            FadeIn(e_b_tp, e_b_fn, e_nb_fp, e_nb_tn, orbs[3], orbs[4], orbs[5], orbs[6],
                   lbl_tp_edge, lbl_tp_end, lbl_fp_edge, lbl_fp_end, parts, run_time=1.4),
            rate_func=EASE,
        )
        self.play(phase.animate.set_value(12.0), run_time=11.0, rate_func=linear)

        # ACT 3: Total probability bar + Bayes ratio
        self.set_top_info("Xác suất toàn phần P(A) = 4,91% (49,1 / 1000)", color=CYAN, bold=True)
        self.play(FadeIn(bar_title, bar_tp, bar_fp, txt_tp, txt_fp, run_time=1.3), rate_func=EASE)
        self.play(phase.animate.set_value(20.0), run_time=7.5, rate_func=linear)

        self.set_top_info("Công thức Bayes: chỉ ~19,4% thực sự mắc bệnh!", color=EMERALD, bold=True)
        self.set_pill("P(B | A) = P(B)·P(A|B) / P(A) ≈ 19,4%", color=EMERALD, width=7.2)
        self.play(FadeIn(bayes_card, bayes_txt, run_time=1.2), rate_func=EASE)
        self.play(phase.animate.set_value(30.0), run_time=9.0, rate_func=linear)
        self.wait(1.5)
