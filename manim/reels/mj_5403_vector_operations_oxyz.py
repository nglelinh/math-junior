"""Chapter 54 Lesson 03: Biểu thức tọa độ các phép toán vectơ — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, make_point_badge, right_angle_mark, streaming_particles,
)

VO_CUES = [
    (0.4, "Trong hệ tọa độ O x y z, hai phép nhân vectơ giữ vai trò hoàn toàn khác nhau: tích vô hướng và tích có hướng."),
    (8.4, "Trước hết là tích vô hướng u chấm v, tính bằng x một x hai cộng y một y hai cộng z một z hai."),
    (16.2, "Kết quả là một số thực: dương khi góc nhọn, âm khi góc tù, và bằng không đúng lúc hai vectơ vuông góc."),
    (24.4, "Còn tích có hướng u nhân v lại sinh ra một vectơ mới, dựng thẳng đứng vuông góc với cả u lẫn v."),
    (32.8, "Độ dài của vectơ tích có hướng bằng đúng diện tích hình bình hành tạo bởi u và v."),
    (40.2, "Nhớ rõ sự khác biệt này: tích vô hướng để đo góc, còn tích có hướng để tạo vectơ pháp tuyến."),
]


def proj3d(pt, az, el=0.40, scale=1.02, center=(0.0, -0.25)):
    x, y, z = pt
    ca, sa = math.cos(az), math.sin(az)
    ce, se = math.cos(el), math.sin(el)
    xr = x * ca - y * sa
    yr = x * sa + y * ca
    xp = xr
    yp = yr * se + z * ce
    return np.array([center[0] + xp * scale, center[1] + yp * scale, 0.0])


def glow_arrow(p1, p2, color, width=3.6):
    a, b = np.array(p1), np.array(p2)
    if np.linalg.norm(b - a) < 1e-4:
        return VGroup()
    g = VGroup()
    g.add(Line(a, b, stroke_color=color, stroke_width=width * 2.5, stroke_opacity=0.18))
    g.add(Arrow(a, b, buff=0, stroke_color=color, stroke_width=width, max_tip_length_to_length_ratio=0.14, tip_length=0.22))
    return g


class VectorOperationsOxyzScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Phép toán vectơ trong Oxyz",
            "Tích vô hướng đo góc & Tích có hướng tạo pháp tuyến",
        )

        # ACT 1: Dot product & angle theta in 2D-tilted plane (clean visual)
        az = ValueTracker(-0.55)
        theta = ValueTracker(0.55)  # angle of v relative to u in Oxy plane
        cross_show = ValueTracker(0.0)
        phase = ValueTracker(0.0)

        def build_ops():
            a = az.get_value()
            th = theta.get_value()
            cs = cross_show.get_value()

            O = proj3d((0, 0, 0), a)
            u3 = np.array([2.4, 0.0, 0.0])
            v3 = np.array([2.1 * math.cos(th), 2.1 * math.sin(th), 0.0])
            uv3 = u3 + v3
            # Cross product u x v along +z
            n_len = 2.35 * math.sin(th)
            n3 = np.array([0.0, 0.0, max(0.05, n_len)])

            Pu = proj3d(u3, a)
            Pv = proj3d(v3, a)
            Puv = proj3d(uv3, a)
            Pn = proj3d(n3 * cs, a)

            g = VGroup()

            # Subtle reference plane grid on z = 0
            for k in [-2, -1, 0, 1, 2]:
                g.add(Line(proj3d((k, -2.2, 0), a), proj3d((k, 2.5, 0), a), stroke_color=INDIGO, stroke_width=0.9, stroke_opacity=0.20))
                g.add(Line(proj3d((-2.2, k, 0), a), proj3d((2.6, k, 0), a), stroke_color=INDIGO, stroke_width=0.9, stroke_opacity=0.20))

            # Parallelogram spanned by u and v (in Act 2)
            if cs > 0.05:
                g.add(Polygon(O, Pu, Puv, Pv, stroke_color=SKY_BLUE, stroke_width=1.6, stroke_opacity=0.55 * cs, fill_color=SKY_BLUE, fill_opacity=0.18 * cs))

            # Angle arc between u and v in Oxy
            arc_pts = [proj3d((0.85 * math.cos(t), 0.85 * math.sin(t), 0), a) for t in np.linspace(0, th, 24)]
            dot_val = float(np.dot(u3, v3))
            is_perp = abs(th - math.pi / 2) < 0.06
            arc_col = EMERALD if is_perp else (CYAN if dot_val > 0 else CORAL)
            g.add(VMobject(stroke_color=arc_col, stroke_width=2.6, stroke_opacity=0.90).set_points_smoothly(arc_pts))

            if is_perp:
                g.add(right_angle_mark(O, Pu, Pv, EMERALD, size=0.28))

            # Vectors u and v
            g.add(glow_arrow(O, Pu, CYAN, width=3.8))
            g.add(glow_arrow(O, Pv, CORAL, width=3.8))
            g.add(make_point_badge("u", Pu, [0.34, -0.22], CYAN))
            g.add(make_point_badge("v", Pv, [-0.30, 0.24], CORAL))

            # Cross product vector [u, v] rising along Oz
            if cs > 0.05:
                g.add(glow_arrow(O, Pn, GOLD, width=4.6))
                if cs > 0.7:
                    g.add(right_angle_mark(O, Pu, Pn, GOLD, size=0.26))
                    g.add(right_angle_mark(O, Pv, Pn, GOLD, size=0.26))
                    g.add(streaming_particles(O, Pn, phase.get_value(), GOLD_SOFT, seed=43, count=12))
                    lbl_n = Text("[u, v]", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).next_to(Pn, UP, buff=0.18)
                    g.add(lbl_n)

            # Live metric badge at top-left of stage
            if cs < 0.1:
                sign_txt = "u · v = 0  (vuông góc!)" if is_perp else f"u · v = {dot_val:+.2f}"
                g.add(Text(sign_txt, font="Noto Sans", weight=BOLD, font_size=22, color=arc_col).move_to([-1.85, 3.72, 0]))
            else:
                area_val = abs(u3[0] * v3[1])
                g.add(Text(f"|[u, v]| = S_hbh = {area_val:.2f}", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).move_to([-1.65, 3.72, 0]))

            g.add(glow_orb(O, ICE_BLUE, radius=0.084))
            return g

        mob = always_redraw(build_ops)

        self.set_top_info("1. Tích vô hướng:  u · v = x₁x₂ + y₁y₂ + z₁z₂", color="#7dd3fc")
        self.set_pill("u · v > 0 (nhọn)  |  = 0 (vuông)  |  < 0 (tù)", color=CYAN, width=7.4)
        self.play(FadeIn(mob, run_time=1.3), rate_func=EASE)

        # Sweep theta: acute -> 90 deg -> obtuse -> 90 deg
        self.play(theta.animate.set_value(math.pi / 2), run_time=6.4, rate_func=EASE)
        self.wait(1.6)
        self.play(theta.animate.set_value(2.25), run_time=5.4, rate_func=EASE)
        self.wait(1.2)
        self.play(theta.animate.set_value(1.18), az.animate.set_value(-0.72), run_time=4.8, rate_func=EASE)

        # ACT 2: Cross product vector rises perpendicular to u and v
        self.set_top_info("2. Tích có hướng [u, v] ⊥ u  và  [u, v] ⊥ v", color=GOLD, bold=True)
        self.set_pill("|[u, v]| = |u|·|v|·sin(u, v) = S hình bình hành", color=GOLD, width=7.4)
        self.play(cross_show.animate.set_value(1.0), run_time=5.2, rate_func=EASE)

        # Showcase rotation + varying angle to show parallelogram area & cross vector height changing together
        self.play(
            theta.animate.set_value(math.pi / 2),
            az.animate.set_value(-0.35),
            phase.animate.increment_value(12.0),
            run_time=7.8,
            rate_func=EASE,
        )
        self.play(
            theta.animate.set_value(0.95),
            az.animate.set_value(-0.68),
            phase.animate.increment_value(12.0),
            run_time=7.4,
            rate_func=EASE,
        )
        self.wait(1.8)
