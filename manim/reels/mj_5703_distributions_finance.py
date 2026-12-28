"""Chapter 57 Lesson 03: Phân phối nhị thức & Toán tài chính — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, BG_DARK, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_MAIN, TEXT_SUB,
    glow_orb, glow_line, glow_dashed_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Trong xác suất và tài chính, hai công cụ quyền lực nhất giúp ra quyết định là phân phối nhị thức và lãi kép theo thời gian."),
    (9.0, "Khi lặp lại n phép thử độc lập, mỗi lần thành công với xác suất p, số lần thành công tuân theo phân phối nhị thức B n p."),
    (18.0, "Hãy nhìn phân phối dịch chuyển mượt mà khi p tăng từ không phẩy hai lên không phẩy tám: đỉnh phân phối luôn đi theo kì vọng E X bằng n nhân p."),
    (28.0, "Chuyển sang toán tài chính: với lãi kép, tiền lãi mỗi kì lại nhập vào vốn gốc để tiếp tục sinh lãi, tạo nên đường cong mũ A n bằng A không nhân một cộng r mũ n."),
    (38.6, "Và ngược lại, một khoản tiền F nhận được trong tương lai luôn có giá trị hiện tại nhỏ hơn, tính bằng F chia cho một cộng r mũ n."),
]


class DistributionsFinanceScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Phân phối nhị thức & Tài chính",
            "Kì vọng E(X) = np & Sức mạnh tăng trưởng lãi kép",
        )

        # ACT 1: Dynamic Binomial Distribution B(n=10, p)
        n = 10
        p_tr = ValueTracker(0.20)
        y_base = -1.75
        xs = np.linspace(-3.25, 3.25, n + 1)

        axis1 = glow_line([-3.65, y_base], [3.65, y_base], ICE_BLUE, width=2.2, opacity=0.85)
        k_labels = VGroup(*[
            Text(str(k), font="Noto Sans", font_size=17, color=TEXT_SUB).move_to([xs[k], y_base - 0.34, 0])
            for k in range(n + 1)
        ])

        def build_binom():
            p = p_tr.get_value()
            g = VGroup()
            for k in range(n + 1):
                prob = math.comb(n, k) * (p ** k) * ((1.0 - p) ** (n - k))
                h = max(0.05, prob * 11.2)  # peak ~0.30 -> h ~ 3.36
                bar = RoundedRectangle(
                    corner_radius=0.05, width=0.46, height=h,
                    stroke_color=EMERALD, stroke_width=1.8, stroke_opacity=0.92,
                    fill_color=EMERALD, fill_opacity=0.32,
                ).move_to([xs[k], y_base + h / 2 + 0.03, 0])
                g.add(bar)

            ex = n * p
            sd = math.sqrt(n * p * (1.0 - p))
            ex_x = -3.25 + (ex / n) * 6.50
            g.add(glow_dashed_line([ex_x, y_base - 0.12], [ex_x, 3.25], GOLD, width=2.6, opacity=0.95))
            g.add(glow_orb([ex_x, 3.25], GOLD, radius=0.075))
            ex_lbl = Text(f"E(X) = {ex:.1f}", font="Noto Sans", weight=BOLD, font_size=21, color=GOLD).move_to([max(-2.4, min(2.4, ex_x)), 3.62, 0])
            g.add(ex_lbl)

            stat_bg = RoundedRectangle(
                corner_radius=0.16, width=6.4, height=0.74,
                stroke_color=CYAN, stroke_width=1.8, fill_color=BG_DARK, fill_opacity=0.90,
            ).move_to([0.0, -3.00, 0])
            stat_txt = Text(
                f"n = 10   |   p = {p:.2f}   |   σ = {sd:.2f}",
                font="Noto Sans", weight=BOLD, font_size=22, color=CYAN,
            ).move_to(stat_bg.get_center())
            g.add(stat_bg, stat_txt)
            return g

        binom_mob = always_redraw(build_binom)

        self.set_top_info("Phân phối nhị thức B(n; p): P(X = k) = Cₙᵏ pᵏ (1−p)ⁿ⁻ᵏ", color="#7dd3fc")
        self.set_pill("E(X) = np    |    V(X) = np(1 − p)", color=EMERALD, width=6.9)
        self.play(FadeIn(axis1, k_labels, binom_mob, run_time=1.3), rate_func=EASE)
        self.wait(11.5)

        self.set_top_info("Đỉnh phân phối dịch chuyển bám sát kì vọng E(X) = np", color=GOLD, bold=True)
        self.play(p_tr.animate.set_value(0.50), run_time=5.5, rate_func=EASE)
        self.wait(1.2)
        self.play(p_tr.animate.set_value(0.80), run_time=5.5, rate_func=EASE)
        self.wait(1.5)

        # Fade out Act 1 -> ACT 2: Compound Interest vs Simple Interest + Present Value discount
        self.play(FadeOut(axis1, k_labels, binom_mob, run_time=0.8), rate_func=EASE)

        # Coordinate axes for time t in [0, 15] years, value in [0, 4.5] (in A0 units)
        x0, x1 = -3.2, 3.2
        y0, y1 = -2.2, 3.4

        def pt(t, val):
            return np.array([x0 + (t / 15.0) * (x1 - x0), y0 + (val / 4.5) * (y1 - y0), 0.0])

        ax_x = glow_line([x0, y0], [x1 + 0.3, y0], ICE_BLUE, width=2.2, opacity=0.85)
        ax_y = glow_line([x0, y0], [x0, y1 + 0.25], ICE_BLUE, width=2.2, opacity=0.85)
        lbl_t = Text("Thời gian n (năm)", font="Noto Sans", font_size=18, color=TEXT_SUB).move_to([1.8, y0 - 0.42, 0])
        lbl_a = Text("Giá trị Aₙ", font="Noto Sans", font_size=18, color=TEXT_SUB).move_to([x0 + 0.95, y1 + 0.15, 0])

        # Simple interest line: 1 + 0.10 * t (at t=15 -> 2.5)
        pts_simple = [pt(t, 1.0 + 0.10 * t) for t in np.linspace(0, 15, 40)]
        curve_simple = VMobject(stroke_color=TEXT_SUB, stroke_width=2.6, stroke_opacity=0.72).set_points_as_corners(pts_simple)
        lbl_simple = Text("Lãi đơn", font="Noto Sans", font_size=19, color=TEXT_SUB).move_to(pt(12.2, 1.85))

        # Compound interest curve: (1.10)^t (at t=15 -> 4.177)
        t_tr = ValueTracker(0.05)

        def build_compound():
            tmax = t_tr.get_value()
            ts = np.linspace(0.0, tmax, 60)
            pts = [pt(t, (1.10 ** t)) for t in ts]
            g = VGroup()
            if len(pts) >= 2:
                g.add(VMobject(stroke_color=GOLD, stroke_width=8.0, stroke_opacity=0.18).set_points_as_corners(pts))
                g.add(VMobject(stroke_color=GOLD, stroke_width=3.4, stroke_opacity=0.96).set_points_as_corners(pts))
                g.add(glow_orb(pts[-1], GOLD, radius=0.095))
            return g

        comp_mob = always_redraw(build_compound)
        orb_a0 = glow_orb(pt(0, 1.0), CYAN, radius=0.088)
        lbl_a0 = Text("A₀ (PV)", font="Noto Sans", weight=BOLD, font_size=19, color=CYAN).move_to(pt(1.5, 0.72))

        self.set_top_info("Lãi kép (10%/năm): lãi nhập gốc tăng tốc theo hàm mũ!", color=GOLD, bold=True)
        self.set_pill("Aₙ = A₀(1 + r)ⁿ   |   Liên tục: A₀·eʳᵗ", color=GOLD, width=7.2)
        self.play(FadeIn(ax_x, ax_y, lbl_t, lbl_a, curve_simple, lbl_simple, orb_a0, lbl_a0, comp_mob, run_time=1.2), rate_func=EASE)
        self.play(t_tr.animate.set_value(15.0), run_time=7.8, rate_func=EASE)

        lbl_f = Text("F = Aₙ", font="Noto Sans", weight=BOLD, font_size=21, color=GOLD).move_to(pt(13.2, 4.35))
        self.play(FadeIn(lbl_f, run_time=0.6), rate_func=EASE)

        # Reverse discounting arrow: F -> PV
        pv_arrow = CurvedArrow(pt(14.5, 4.05), pt(0.4, 1.12), angle=0.45, color=CYAN, stroke_width=3.2)
        pv_lbl = Text("Chiết khấu về hiện tại: PV = F / (1 + r)ⁿ", font="Noto Sans", weight=BOLD, font_size=19, color=CYAN).move_to([-0.15, 2.85, 0])

        self.set_top_info("Quy đổi dòng tiền tương lai F về giá trị hiện tại PV", color=CYAN, bold=True)
        self.set_pill("PV = F / (1 + r)ⁿ", color=CYAN, width=6.6)
        self.play(Create(pv_arrow, run_time=1.8), FadeIn(pv_lbl, run_time=1.2), rate_func=EASE)
        self.wait(7.5)
