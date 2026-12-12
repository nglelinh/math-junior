"""Chapter 55 Lesson 01: Phương trình mặt phẳng — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, make_point_badge, right_angle_mark, streaming_particles,
)

VO_CUES = [
    (0.4, "Hãy tưởng tượng một tấm kính phẳng trong không gian và một cây đinh cắm thẳng đứng vuông góc với mặt kính: đó là vectơ pháp tuyến n."),
    (9.4, "Khi ta nghiêng cây đinh n theo hướng nào, cả tấm kính tự động xoay theo để luôn giữ vuông góc với n."),
    (17.2, "Nhưng có vô số tấm kính song song cùng vuông góc với n. Để chọn duy nhất một mặt phẳng, ta ghim nó qua điểm M không."),
    (25.8, "Bây giờ, lấy một điểm M bất kì di chuyển trên tấm kính. Vectơ M không M luôn nằm gọn trong mặt phẳng."),
    (33.4, "Vì thế nó luôn vuông góc với pháp tuyến n, nghĩa là tích vô hướng n chấm M không M bằng không."),
    (40.8, "Khai triển tích vô hướng ấy ra, ta thu được ngay phương trình tổng quát A x cộng B y cộng C z cộng D bằng không."),
]


def proj3d(pt, az=-0.52, el=0.38, scale=1.08, center=(0.0, 0.10)):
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
    g.add(Line(a, b, stroke_color=color, stroke_width=width * 2.6, stroke_opacity=0.18))
    g.add(Arrow(a, b, buff=0, stroke_color=color, stroke_width=width, max_tip_length_to_length_ratio=0.14, tip_length=0.22))
    return g


class PlaneEquationScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Phương trình mặt phẳng",
            "Vectơ pháp tuyến khóa hướng, điểm M₀ ghim vị trí",
        )

        tilt = ValueTracker(0.0)        # tilts normal vector & plane together
        show_par = ValueTracker(0.0)    # ghost parallel planes
        m_ang = ValueTracker(0.35)      # moving point M on plane
        show_m = ValueTracker(0.0)
        phase = ValueTracker(0.0)

        def get_basis(t_val):
            # Normal tilts in x-z plane by angle t_val
            n = np.array([math.sin(t_val), 0.12 * math.sin(t_val), math.cos(t_val)])
            n = n / np.linalg.norm(n)
            u = np.cross(np.array([0.0, 1.0, 0.0]), n)
            u = u / np.linalg.norm(u)
            v = np.cross(n, u)
            return n, u, v

        def build_plane():
            t_val = tilt.get_value()
            sp = show_par.get_value()
            sm = show_m.get_value()
            ma = m_ang.get_value()

            n, u, v = get_basis(t_val)
            M0 = np.array([0.0, 0.0, 0.0])

            def plane_corners(offset_n=0.0, half=2.25):
                c0 = M0 + offset_n * n
                pts = [
                    c0 - half * u - half * v,
                    c0 + half * u - half * v,
                    c0 + half * u + half * v,
                    c0 - half * u + half * v,
                ]
                return [proj3d(p) for p in pts]

            g = VGroup()

            # Parallel ghost planes sliding along n
            if sp > 0.02:
                for off in (-1.05, 1.05):
                    g.add(Polygon(
                        *plane_corners(off * sp, half=1.95),
                        stroke_color=INDIGO, stroke_width=1.4, stroke_opacity=0.45 * sp,
                        fill_color=INDIGO, fill_opacity=0.07 * sp,
                    ))

            # Main glass plane (P)
            corners = plane_corners(0.0, half=2.30)
            g.add(Polygon(
                *corners,
                stroke_color=SKY_BLUE, stroke_width=2.4, stroke_opacity=0.88,
                fill_color=SKY_BLUE, fill_opacity=0.18,
            ))
            # Subtle grid lines on plane (P)
            for s in (-1.15, 0.0, 1.15):
                g.add(Line(proj3d(s * u - 2.30 * v), proj3d(s * u + 2.30 * v), stroke_color=SKY_BLUE, stroke_width=1.0, stroke_opacity=0.25))
                g.add(Line(proj3d(-2.30 * u + s * v), proj3d(2.30 * u + s * v), stroke_color=SKY_BLUE, stroke_width=1.0, stroke_opacity=0.25))

            pM0 = proj3d(M0)
            pN = proj3d(M0 + 2.15 * n)

            # Moving point M on plane & vector M0M
            if sm > 0.05:
                M3 = M0 + 1.65 * (math.cos(ma) * u + math.sin(ma) * v)
                pM = proj3d(M3)
                g.add(glow_arrow(pM0, pM, CYAN, width=3.8))
                g.add(right_angle_mark(pM0, pM, pN, EMERALD, size=0.26))
                g.add(glow_orb(pM, CYAN, radius=0.084))
                g.add(make_point_badge("M", pM, [0.34, -0.22], CYAN))

            # Golden normal vector n
            g.add(glow_arrow(pM0, pN, GOLD, width=4.6))
            g.add(streaming_particles(pM0, pN, phase.get_value(), GOLD_SOFT, seed=51, count=12))
            g.add(Text("n = (A; B; C)", font="Noto Sans", weight=BOLD, font_size=21, color=GOLD).next_to(pN, UP, buff=0.14))

            g.add(glow_orb(pM0, GOLD, radius=0.090))
            g.add(make_point_badge("M₀", pM0, [-0.38, -0.24], GOLD))
            return g

        mob = always_redraw(build_plane)

        self.set_top_info("Pháp tuyến n ⊥ (P)  →  khóa chặt độ nghiêng mặt phẳng", color="#7dd3fc")
        self.set_pill("n = (A; B; C) ⊥ (P)", color=GOLD, width=5.6)
        self.play(FadeIn(mob, run_time=1.3), rate_func=EASE)

        # Tilt normal vector & plane together
        self.play(tilt.animate.set_value(0.45), phase.animate.increment_value(6.0), run_time=5.4, rate_func=EASE)
        self.play(tilt.animate.set_value(-0.38), phase.animate.increment_value(6.0), run_time=5.6, rate_func=EASE)
        self.play(tilt.animate.set_value(0.14), phase.animate.increment_value(4.0), run_time=3.8, rate_func=EASE)

        # Show parallel planes, then pin at M0
        self.set_top_info("Ghim qua điểm M₀(x₀; y₀; z₀) → xác định duy nhất (P)", color=SKY_BLUE, bold=True)
        self.play(show_par.animate.set_value(1.0), run_time=3.2, rate_func=EASE)
        self.wait(1.4)
        self.play(show_par.animate.set_value(0.0), run_time=2.8, rate_func=EASE)

        # Reveal moving point M on (P) with n . M0M = 0
        self.set_top_info("Mọi điểm M ∈ (P) thỏa mãn:  n · M₀M = 0", color=EMERALD, bold=True)
        self.set_pill("A(x − x₀) + B(y − y₀) + C(z − z₀) = 0", color=CYAN, width=7.2)
        self.play(show_m.animate.set_value(1.0), run_time=2.0, rate_func=EASE)
        self.play(m_ang.animate.set_value(2.6), phase.animate.increment_value(10.0), run_time=8.2, rate_func=EASE)

        self.set_pill("Ax + By + Cz + D = 0   (A² + B² + C² > 0)", color=GOLD, width=7.4)
        self.play(m_ang.animate.set_value(5.4), phase.animate.increment_value(10.0), run_time=8.2, rate_func=EASE)
        self.wait(1.8)
