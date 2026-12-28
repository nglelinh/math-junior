"""Chapter 57 Lesson 01: Xác suất có điều kiện — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, BG_DARK, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_MAIN, TEXT_SUB,
    glow_orb, glow_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Khi biết trước một biến cố B đã chắc chắn xảy ra, xác suất của biến cố A thay đổi như thế nào?"),
    (7.8, "Bí mật nằm ở đúng một ý tưởng: thu hẹp không gian mẫu. Mọi kết quả nằm ngoài B đều bị loại bỏ hoàn toàn."),
    (16.2, "Lúc này, chính tập B trở thành không gian mẫu mới, còn phần thuận lợi cho A chỉ là vùng giao A B màu xanh ngọc nằm trong B."),
    (25.4, "Chia tỉ lệ vùng giao A B cho toàn bộ B, ta thu được công thức P của A với điều kiện B bằng P A B chia P B."),
    (34.2, "Với phép thử nhiều bước như rút hai viên bi không hoàn lại, sơ đồ cây nhân xác suất dọc theo nhánh: sáu phần mười nhân năm phần chín."),
    (43.2, "Nhớ kĩ: phần sau dấu gạch đứng là điều kiện đã cho, luôn nằm ở mẫu số của công thức xác suất có điều kiện."),
]


class ConditionalProbScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Xác suất có điều kiện",
            "Thu hẹp không gian mẫu & Quy tắc nhân trên sơ đồ cây",
        )

        # ACT 1 & 2: Venn diagram shrinking Omega -> B
        omega = RoundedRectangle(
            corner_radius=0.26, width=7.2, height=5.8,
            stroke_color=INDIGO, stroke_width=2.0, stroke_opacity=0.75,
            fill_color="#0b152c", fill_opacity=0.55,
        ).move_to([0.0, 0.35, 0])
        om_lbl = Text("Ω (Không gian mẫu)", font="Noto Sans", font_size=20, color=TEXT_SUB).move_to([-2.1, 2.85, 0])

        cA = Circle(radius=1.85, stroke_color=CYAN, stroke_width=3.0, fill_color=CYAN, fill_opacity=0.18).move_to([-1.05, 0.25, 0])
        cB = Circle(radius=1.85, stroke_color=GOLD, stroke_width=3.2, fill_color=GOLD, fill_opacity=0.18).move_to([1.05, 0.25, 0])
        inter = Intersection(cA, cB, stroke_color=EMERALD, stroke_width=3.4, fill_color=EMERALD, fill_opacity=0.45)

        lbl_A = Text("A", font="Noto Sans", weight=BOLD, font_size=28, color=CYAN).move_to([-1.85, 0.25, 0])
        lbl_B = Text("B", font="Noto Sans", weight=BOLD, font_size=28, color=GOLD).move_to([1.85, 0.25, 0])
        lbl_AB = Text("A ∩ B", font="Noto Sans", weight=BOLD, font_size=22, color=EMERALD).move_to([0.0, 0.25, 0])

        self.set_top_info("Ban đầu: xét trên toàn bộ không gian mẫu Ω", color="#7dd3fc")
        self.set_pill("P(A) = n(A) / n(Ω)", color=CYAN, width=6.6)
        self.play(FadeIn(omega, om_lbl, cA, cB, inter, lbl_A, lbl_B, lbl_AB, run_time=1.4), rate_func=EASE)
        self.wait(6.2)

        # Shrink sample space: dim Omega and outside of B, illuminate B & A∩B
        self.set_top_info("Biết B đã xảy ra → loại bỏ mọi phần ngoài B!", color=GOLD, bold=True)
        self.set_pill("B trở thành không gian mẫu mới!", color=GOLD, width=6.8)
        self.play(
            omega.animate.set_stroke(opacity=0.16).set_fill(opacity=0.08),
            om_lbl.animate.set_opacity(0.18),
            cA.animate.set_stroke(opacity=0.16).set_fill(opacity=0.03),
            lbl_A.animate.set_opacity(0.18),
            cB.animate.set_stroke(width=4.2, opacity=1.0).set_fill(opacity=0.28),
            inter.animate.set_fill(opacity=0.72),
            run_time=2.4,
            rate_func=EASE,
        )
        self.wait(6.5)

        # Zoom/center B + A∩B slightly and show formula
        venn_grp = VGroup(omega, om_lbl, cA, cB, inter, lbl_A, lbl_B, lbl_AB)
        self.set_top_info("Tỉ lệ vùng xanh ngọc A∩B trong tập vàng B", color=EMERALD, bold=True)
        self.set_pill("P(A | B) = P(A ∩ B) / P(B)", color=EMERALD, width=7.0)
        self.play(
            VGroup(cB, inter, lbl_B, lbl_AB).animate.shift(LEFT * 0.55).scale(1.12),
            VGroup(omega, om_lbl, cA, lbl_A).animate.set_opacity(0.06),
            run_time=2.0,
            rate_func=EASE,
        )
        self.wait(8.5)

        # Fade out Venn -> ACT 3: Glowing 2-step probability tree (6 blue, 4 red balls, no replacement)
        self.play(FadeOut(venn_grp, run_time=0.8), rate_func=EASE)

        p_root = np.array([-3.0, 0.35, 0.0])
        p_a1 = np.array([-0.2, 1.85, 0.0])
        p_a2 = np.array([-0.2, -1.15, 0.0])
        p_b1 = np.array([2.7, 2.75, 0.0])
        p_b2 = np.array([2.7, 0.95, 0.0])
        p_b3 = np.array([2.7, -0.35, 0.0])
        p_b4 = np.array([2.7, -1.95, 0.0])

        # Branches
        e_r_a1 = glow_line(p_root, p_a1, CYAN, width=3.6)
        e_r_a2 = glow_line(p_root, p_a2, TEXT_SUB, width=2.0, opacity=0.45)
        e_a1_b1 = glow_line(p_a1, p_b1, EMERALD, width=3.8)
        e_a1_b2 = glow_line(p_a1, p_b2, TEXT_SUB, width=1.8, opacity=0.42)
        e_a2_b3 = glow_line(p_a2, p_b3, TEXT_SUB, width=1.8, opacity=0.42)
        e_a2_b4 = glow_line(p_a2, p_b4, TEXT_SUB, width=1.8, opacity=0.42)

        orbs = VGroup(
            glow_orb(p_root, ICE_BLUE, 0.09),
            glow_orb(p_a1, CYAN, 0.09),
            glow_orb(p_a2, CORAL, 0.075),
            glow_orb(p_b1, EMERALD, 0.10),
            glow_orb(p_b2, CORAL, 0.07),
            glow_orb(p_b3, CYAN, 0.07),
            glow_orb(p_b4, CORAL, 0.07),
        )

        # Clean labels away from edges
        t_box = Text("Hộp: 6 Xanh, 4 Đỏ", font="Noto Sans", weight=BOLD, font_size=20, color=ICE_BLUE).move_to([-2.3, 3.45, 0])
        t_p1 = Text("P(X₁) = 6/10", font="Noto Sans", weight=BOLD, font_size=20, color=CYAN).move_to([-1.9, 1.55, 0])
        t_p2 = Text("P(X₂ | X₁) = 5/9", font="Noto Sans", weight=BOLD, font_size=20, color=EMERALD).move_to([1.15, 2.88, 0])
        t_end = Text("2 bi Xanh", font="Noto Sans", weight=BOLD, font_size=20, color=EMERALD).move_to([2.75, 3.25, 0])
        t_d1 = Text("4/10", font="Noto Sans", font_size=18, color=TEXT_SUB).move_to([-1.8, -0.78, 0])
        t_d2 = Text("4/9", font="Noto Sans", font_size=18, color=TEXT_SUB).move_to([1.35, 1.15, 0])

        res_card = RoundedRectangle(
            corner_radius=0.18, width=6.6, height=0.82,
            stroke_color=GOLD, stroke_width=2.0, fill_color=BG_DARK, fill_opacity=0.90,
        ).move_to([0.0, -3.05, 0])
        res_txt = Text("P(X₁ ∩ X₂) = (6/10) × (5/9) = 1/3", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).move_to(res_card.get_center())

        phase = ValueTracker(0.0)
        parts = always_redraw(lambda: VGroup(
            streaming_particles(p_root, p_a1, phase.get_value(), color=CYAN, seed=1, count=10),
            streaming_particles(p_a1, p_b1, phase.get_value(), color=EMERALD, seed=2, count=10),
        ))

        self.set_top_info("Sơ đồ cây: rút 2 bi không hoàn lại (mẫu số 10 → 9)", color=CYAN)
        self.set_pill("P(AB) = P(A) · P(B | A)", color=GOLD, width=6.8)
        self.play(
            FadeIn(e_r_a1, e_r_a2, e_a1_b1, e_a1_b2, e_a2_b3, e_a2_b4, orbs, t_box, t_p1, t_p2, t_end, t_d1, t_d2, parts, run_time=1.4),
            rate_func=EASE,
        )
        self.play(FadeIn(res_card, res_txt, run_time=1.0), rate_func=EASE)
        self.play(phase.animate.set_value(18.0), run_time=13.5, rate_func=linear)
        self.wait(2.2)
