"""Chapter 54 Lesson 01: Vectơ trong không gian — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, make_point_badge, glow_line, glow_dashed_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Trong không gian ba chiều, các phép cộng trừ vectơ quen thuộc trong mặt phẳng vẫn giữ nguyên hoàn toàn."),
    (7.8, "Bây giờ hãy xét ba vectơ không đồng phẳng cùng xuất phát từ đỉnh A của một hình hộp: A B, A D và A A phẩy."),
    (16.0, "Bước một, trên mặt đáy, quy tắc hình bình hành cộng A B với A D cho ta đường chéo đáy A C."),
    (23.6, "Bước hai, trong mặt phẳng chéo đứng, ta lại cộng A C với cạnh bên A A phẩy thêm một lần nữa."),
    (31.2, "Tổng ba vectơ cạnh chung gốc A hội tụ chính xác thành đường chéo lớn A C phẩy của hình hộp."),
    (38.8, "Đó chính là quy tắc hình hộp: công cụ nền tảng để phân tích mọi vectơ trong không gian ba chiều."),
]


def proj3d(pt, az, el=0.42, scale=1.08, center=(0.0, 0.15)):
    x, y, z = pt
    ca, sa = math.cos(az), math.sin(az)
    ce, se = math.cos(el), math.sin(el)
    xr = x * ca - y * sa
    yr = x * sa + y * ca
    xp = xr
    yp = yr * se + z * ce
    return np.array([center[0] + xp * scale, center[1] + yp * scale, 0.0])


def glow_arrow(p1, p2, color, width=3.4):
    a, b = np.array(p1), np.array(p2)
    if np.linalg.norm(b - a) < 1e-4:
        return VGroup()
    g = VGroup()
    g.add(Line(a, b, stroke_color=color, stroke_width=width * 2.6, stroke_opacity=0.18))
    g.add(Arrow(
        a, b, buff=0, stroke_color=color, stroke_width=width,
        max_tip_length_to_length_ratio=0.14, tip_length=0.22,
    ))
    return g


class SpaceVectorsScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Vectơ trong không gian",
            "Quy tắc hình hộp: Cộng ba vectơ không đồng phẳng",
        )

        # Parallelepiped vertices centered near origin
        A0 = np.array([-1.35, -1.15, -1.05])
        v_ab = np.array([2.55, 0.15, 0.0])
        v_ad = np.array([0.45, 2.25, 0.0])
        v_aa = np.array([0.30, 0.20, 2.15])

        az = ValueTracker(-0.58)
        stage_step = ValueTracker(0.0)  # 0: edges, 1: AC, 2: AC'
        phase = ValueTracker(0.0)

        def build_box():
            a_val = az.get_value()
            step = stage_step.get_value()

            P = {
                "A": A0,
                "B": A0 + v_ab,
                "D": A0 + v_ad,
                "C": A0 + v_ab + v_ad,
                "A'": A0 + v_aa,
                "B'": A0 + v_ab + v_aa,
                "D'": A0 + v_ad + v_aa,
                "C'": A0 + v_ab + v_ad + v_aa,
            }
            S = {k: proj3d(v, a_val) for k, v in P.items()}

            g = VGroup()

            # Translucent base face when step >= 0.5
            if step >= 0.5:
                op_base = min(1.0, (step - 0.5) * 2.0)
                g.add(Polygon(S["A"], S["B"], S["C"], S["D"], stroke_width=0, fill_color=SKY_BLUE, fill_opacity=0.12 * op_base))
            if step >= 1.5:
                op_diag = min(1.0, (step - 1.5) * 2.0)
                g.add(Polygon(S["A"], S["C"], S["C'"], S["A'"], stroke_width=0, fill_color=GOLD, fill_opacity=0.14 * op_diag))

            # Wireframe edges of parallelepiped
            edges = [
                ("B", "C"), ("D", "C"),
                ("A'", "B'"), ("B'", "C'"), ("C'", "D'"), ("D'", "A'"),
                ("B", "B'"), ("C", "C'"), ("D", "D'"),
            ]
            for u, v in edges:
                g.add(Line(S[u], S[v], stroke_color=INDIGO, stroke_width=1.8, stroke_opacity=0.58))

            # 3 base edge vectors from A
            g.add(glow_arrow(S["A"], S["B"], CYAN, width=3.5))
            g.add(glow_arrow(S["A"], S["D"], EMERALD, width=3.5))
            g.add(glow_arrow(S["A"], S["A'"], CORAL, width=3.5))

            # Step 1: base diagonal AC
            if step >= 0.5:
                op1 = min(1.0, (step - 0.5) * 2.0)
                ac_end = S["A"] + op1 * (S["C"] - S["A"])
                g.add(glow_dashed_line(S["B"], S["C"], CYAN, width=1.8, opacity=0.65 * op1))
                g.add(glow_dashed_line(S["D"], S["C"], EMERALD, width=1.8, opacity=0.65 * op1))
                g.add(glow_arrow(S["A"], ac_end, SKY_BLUE, width=3.6))

            # Step 2: space diagonal AC'
            if step >= 1.5:
                op2 = min(1.0, (step - 1.5) * 2.0)
                acp_end = S["A"] + op2 * (S["C'"] - S["A"])
                g.add(glow_dashed_line(S["C"], S["C'"], CORAL, width=2.0, opacity=0.75 * op2))
                g.add(glow_dashed_line(S["A'"], S["C'"], SKY_BLUE, width=2.0, opacity=0.75 * op2))
                g.add(glow_arrow(S["A"], acp_end, GOLD, width=4.4))
                if op2 > 0.85:
                    g.add(streaming_particles(S["A"], S["C'"], phase.get_value(), GOLD_SOFT, seed=21, count=14))

            # Key orbs & non-overlapping circular badges
            g.add(glow_orb(S["A"], ICE_BLUE, radius=0.086))
            g.add(glow_orb(S["B"], CYAN, radius=0.078))
            g.add(glow_orb(S["D"], EMERALD, radius=0.078))
            g.add(glow_orb(S["A'"], CORAL, radius=0.078))
            g.add(make_point_badge("A", S["A"], [-0.34, -0.26], ICE_BLUE))
            g.add(make_point_badge("B", S["B"], [0.34, -0.24], CYAN))
            g.add(make_point_badge("D", S["D"], [-0.34, 0.24], EMERALD))
            g.add(make_point_badge("A'", S["A'"], [-0.36, 0.26], CORAL))

            if step >= 0.9:
                g.add(glow_orb(S["C"], SKY_BLUE, radius=0.080))
                g.add(make_point_badge("C", S["C"], [0.36, -0.05], SKY_BLUE))
            if step >= 1.9:
                g.add(glow_orb(S["C'"], GOLD, radius=0.092))
                g.add(make_point_badge("C'", S["C'"], [0.36, 0.24], GOLD))

            return g

        box_mob = always_redraw(build_box)

        self.set_top_info("Ba vectơ cạnh chung gốc A:  AB, AD, AA'", color="#7dd3fc")
        self.set_pill("Hình hộp ABCD.A'B'C'D'", color=CYAN, width=5.6)
        self.play(FadeIn(box_mob, run_time=1.4), rate_func=EASE)
        self.play(az.animate.set_value(-0.34), run_time=5.8, rate_func=EASE)

        # Step 1: Base parallelogram rule -> AC
        self.set_top_info("Bước 1 (mặt đáy ABCD):  AB + AD = AC", color=SKY_BLUE, bold=True)
        self.set_pill("AB + AD = AC", color=SKY_BLUE, width=5.2)
        self.play(stage_step.animate.set_value(1.0), az.animate.set_value(-0.52), run_time=6.8, rate_func=EASE)
        self.wait(1.6)

        # Step 2: Diagonal plane -> AC'
        self.set_top_info("Bước 2 (mặt chéo ACC'A'):  AC + AA' = AC'", color=GOLD, bold=True)
        self.set_pill("Quy tắc hình hộp:  AB + AD + AA' = AC'", color=GOLD, width=7.2)
        self.play(stage_step.animate.set_value(2.0), az.animate.set_value(-0.74), run_time=7.2, rate_func=EASE)

        # Smooth showcase rotation with streaming golden particles along AC'
        self.play(
            az.animate.set_value(-0.28),
            phase.animate.increment_value(14.0),
            run_time=10.5,
            rate_func=EASE,
        )
        self.play(
            az.animate.set_value(-0.56),
            phase.animate.increment_value(12.0),
            run_time=9.2,
            rate_func=EASE,
        )
        self.wait(1.8)
