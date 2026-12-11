"""Chapter 55 Lesson 03: Công thức tính góc trong Oxyz — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, glow_line, right_angle_mark, streaming_particles,
)

VO_CUES = [
    (0.4, "Làm sao để không bao giờ nhầm giữa sin và cos khi tính góc trong không gian O x y z?"),
    (7.2, "Trước hết, góc hình học luôn quy ước từ không đến chín mươi độ, nên ta luôn đặt trị tuyệt đối ở tử số để kết quả không âm."),
    (16.0, "Khi tính góc giữa hai đường thẳng hoặc hai mặt phẳng, cặp vectơ đại diện cùng loại nằm song song hoặc cùng vuông góc, nên ta dùng cos."),
    (25.2, "Nhưng với đường thẳng d và mặt phẳng P, một bên là chỉ phương u, một bên là pháp tuyến n vuông góc với mặt phẳng."),
    (34.0, "Góc phi giữa đường với mặt và góc giữa u với n luôn cộng lại đúng bằng chín mươi độ."),
    (41.4, "Vì hai góc phụ nhau, sin phi bằng đúng cos góc giữa u và n. Cùng loại dùng cos, khác loại dùng sin."),
]


def glow_arrow(p1, p2, color, width=3.8):
    a, b = np.array(p1), np.array(p2)
    if np.linalg.norm(b - a) < 1e-4:
        return VGroup()
    g = VGroup()
    g.add(Line(a, b, stroke_color=color, stroke_width=width * 2.5, stroke_opacity=0.18))
    g.add(Arrow(a, b, buff=0, stroke_color=color, stroke_width=width, max_tip_length_to_length_ratio=0.14, tip_length=0.22))
    return g


class AngleFormulasScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Công thức tính góc Oxyz",
            "Cùng loại dùng cos, khác loại (đường – mặt) dùng sin",
        )

        # ACT 1: Two intersecting lines -> cos(phi) = |u1 . u2| / (|u1||u2|)
        O = np.array([0.0, 0.25, 0.0])
        ang1 = ValueTracker(0.18)
        ang2 = ValueTracker(0.95)

        def build_act1():
            a1, a2 = ang1.get_value(), ang2.get_value()
            d1 = np.array([math.cos(a1), math.sin(a1), 0.0])
            d2 = np.array([math.cos(a2), math.sin(a2), 0.0])

            g = VGroup()
            g.add(glow_line(O - 3.0 * d1, O + 3.0 * d1, CYAN, width=2.6, opacity=0.72))
            g.add(glow_line(O - 3.0 * d2, O + 3.0 * d2, CORAL, width=2.6, opacity=0.72))
            g.add(glow_arrow(O, O + 2.0 * d1, CYAN, width=4.0))
            g.add(glow_arrow(O, O + 2.0 * d2, CORAL, width=4.0))

            # Acute angle sector always <= 90 deg
            diff = abs(a2 - a1) % math.pi
            if diff <= math.pi / 2:
                arc_start, arc_len = min(a1, a2), diff
                phi_deg = math.degrees(diff)
            else:
                arc_start, arc_len = max(a1, a2), math.pi - diff
                phi_deg = math.degrees(math.pi - diff)

            sector = Sector(radius=1.05, start_angle=arc_start, angle=arc_len, color=GOLD, fill_opacity=0.24, stroke_color=GOLD, stroke_width=2.4).shift(O)
            g.add(sector)
            mid_a = arc_start + arc_len / 2
            lbl_p = Text(f"φ = {phi_deg:.0f}°", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).move_to(O + 1.55 * np.array([math.cos(mid_a), math.sin(mid_a), 0.0]))
            g.add(lbl_p)
            g.add(Text("u₁", font="Noto Sans", weight=BOLD, font_size=21, color=CYAN).move_to(O + 2.35 * d1 + np.array([0, -0.22, 0])))
            g.add(Text("u₂", font="Noto Sans", weight=BOLD, font_size=21, color=CORAL).move_to(O + 2.35 * d2 + np.array([0, 0.24, 0])))
            g.add(glow_orb(O, ICE_BLUE, radius=0.086))
            return g

        act1 = always_redraw(build_act1)
        self.set_top_info("1. Đường – Đường & Mặt – Mặt (cùng loại vectơ → cos)", color="#7dd3fc")
        self.set_pill("cos φ = |u₁ · u₂| / (|u₁|·|u₂|)   (0° ≤ φ ≤ 90°)", color=CYAN, width=7.4)
        self.play(FadeIn(act1, run_time=1.2), rate_func=EASE)
        self.play(ang2.animate.set_value(2.25), run_time=6.8, rate_func=EASE)
        self.play(ang2.animate.set_value(0.82), run_time=6.4, rate_func=EASE)
        self.wait(1.2)
        self.play(FadeOut(act1, run_time=0.8), rate_func=EASE)

        # ACT 2: Line d (u) vs Plane (P) with normal n -> complementary angles!
        phi_tr = ValueTracker(0.58)  # angle between line d and horizontal plane (P)
        phase = ValueTracker(0.0)
        C = np.array([0.0, -0.55, 0.0])

        def build_act2():
            phi = phi_tr.get_value()
            comp = math.pi / 2 - phi
            u_dir = np.array([math.cos(phi), math.sin(phi), 0.0])
            n_dir = np.array([0.0, 1.0, 0.0])

            g = VGroup()

            # Translucent perspective plane (P) centered at C
            p_quad = Polygon(
                C + np.array([-3.1, -0.45, 0.0]),
                C + np.array([2.5, -0.45, 0.0]),
                C + np.array([3.1, 0.45, 0.0]),
                C + np.array([-2.5, 0.45, 0.0]),
                stroke_color=SKY_BLUE, stroke_width=2.2, stroke_opacity=0.85,
                fill_color=SKY_BLUE, fill_opacity=0.16,
            )
            g.add(p_quad)
            g.add(Text("(P)", font="Noto Sans", weight=BOLD, font_size=22, color=SKY_BLUE).move_to(C + np.array([-2.3, -0.18, 0.0])))

            # Projection line on (P) along +x
            g.add(Line(C, C + np.array([2.7, 0.0, 0.0]), stroke_color=SKY_BLUE, stroke_width=2.0, stroke_opacity=0.65))
            g.add(right_angle_mark(C, C + np.array([1.0, 0.0, 0.0]), C + n_dir, ICE_BLUE, size=0.28))

            # Line d and direction vector u
            g.add(glow_line(C - 1.5 * u_dir, C + 3.0 * u_dir, CYAN, width=2.8, opacity=0.75))
            g.add(glow_arrow(C, C + 2.35 * u_dir, CYAN, width=4.2))
            g.add(Text("u", font="Noto Sans", weight=BOLD, font_size=22, color=CYAN).move_to(C + 2.65 * u_dir + np.array([0.18, 0.14, 0.0])))

            # Normal vector n pointing straight up
            g.add(glow_arrow(C, C + 2.85 * n_dir, GOLD, width=4.6))
            g.add(streaming_particles(C, C + 2.85 * n_dir, phase.get_value(), GOLD_SOFT, seed=53, count=10))
            g.add(Text("n ⊥ (P)", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).next_to(C + 2.85 * n_dir, UP, buff=0.14))

            # Two complementary sectors: phi (EMERALD) and 90-phi (CORAL)
            sec_phi = Sector(radius=1.15, start_angle=0.0, angle=phi, color=EMERALD, fill_opacity=0.26, stroke_color=EMERALD, stroke_width=2.4).shift(C)
            sec_comp = Sector(radius=1.15, start_angle=phi, angle=comp, color=CORAL, fill_opacity=0.24, stroke_color=CORAL, stroke_width=2.4).shift(C)
            g.add(sec_phi, sec_comp)

            p_deg = math.degrees(phi)
            c_deg = 90.0 - p_deg
            g.add(Text(f"φ = {p_deg:.0f}°", font="Noto Sans", weight=BOLD, font_size=21, color=EMERALD).move_to(C + 1.85 * np.array([math.cos(phi / 2), math.sin(phi / 2), 0.0])))
            g.add(Text(f"90°−φ = {c_deg:.0f}°", font="Noto Sans", weight=BOLD, font_size=20, color=CORAL).move_to(C + 1.95 * np.array([math.cos(phi + comp / 2), math.sin(phi + comp / 2), 0.0])))

            # Top-left live identity badge
            g.add(Text(f"φ + (90°−φ) = {p_deg:.0f}° + {c_deg:.0f}° = 90°", font="Noto Sans", weight=BOLD, font_size=21, color=GOLD).move_to([-1.25, 3.72, 0]))
            g.add(glow_orb(C, GOLD, radius=0.088))
            return g

        act2 = always_redraw(build_act2)
        self.set_top_info("2. Đường – Mặt (khác loại u & n → hai góc phụ nhau!)", color=GOLD, bold=True)
        self.set_pill("sin φ = cos(90° − φ) = |u · n| / (|u|·|n|)", color=GOLD, width=7.4)
        self.play(FadeIn(act2, run_time=1.2), rate_func=EASE)

        self.play(phi_tr.animate.set_value(1.08), phase.animate.increment_value(10.0), run_time=8.2, rate_func=EASE)
        self.play(phi_tr.animate.set_value(0.36), phase.animate.increment_value(10.0), run_time=8.2, rate_func=EASE)
        self.play(phi_tr.animate.set_value(0.65), phase.animate.increment_value(8.0), run_time=6.4, rate_func=EASE)
        self.wait(2.0)
