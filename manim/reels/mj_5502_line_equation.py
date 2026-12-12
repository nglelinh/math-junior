"""Chapter 55 Lesson 02: Phương trình đường thẳng — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, make_point_badge, glow_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Khác với mặt phẳng cần vectơ vuông góc, một đường thẳng trong không gian được dẫn hướng bởi vectơ chỉ phương u nằm dọc theo nó."),
    (9.4, "Bắt đầu từ một điểm cố định M không, muốn tới bất kì điểm M nào trên đường thẳng, ta chỉ cần bước t lần theo vectơ u."),
    (18.0, "Khi tham số t thay đổi liên tục từ âm sang dương, điểm M lướt trọn vẹn suốt chiều dài đường thẳng d."),
    (26.0, "Tách theo từng trục x, y, z, ta có ngay phương trình tham số: mọi điểm trên đường thẳng thu gọn về đúng một ẩn t."),
    (34.6, "Khi cả ba thành phần a, b, c đều khác không, rút t rồi cho bằng nhau sẽ ra phương trình chính tắc quen thuộc."),
    (42.4, "Đó là bí quyết tham số hóa: biến một điểm ba tọa độ thành một biến số duy nhất t."),
]


def proj3d(pt, az, el=0.38, scale=0.95, center=(-0.2, -0.25)):
    x, y, z = pt
    ca, sa = math.cos(az), math.sin(az)
    ce, se = math.cos(el), math.sin(el)
    xr = x * ca - y * sa
    yr = x * sa + y * ca
    xp = xr
    yp = yr * se + z * ce
    return np.array([center[0] + xp * scale, center[1] + yp * scale, 0.0])


def glow_arrow(p1, p2, color, width=3.8):
    a, b = np.array(p1), np.array(p2)
    if np.linalg.norm(b - a) < 1e-4:
        return VGroup()
    g = VGroup()
    g.add(Line(a, b, stroke_color=color, stroke_width=width * 2.5, stroke_opacity=0.18))
    g.add(Arrow(a, b, buff=0, stroke_color=color, stroke_width=width, max_tip_length_to_length_ratio=0.14, tip_length=0.22))
    return g


class LineEquationScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Phương trình đường thẳng",
            "Đi qua M₀ và trượt t bước dọc theo vectơ chỉ phương u",
        )

        az = ValueTracker(-0.58)
        t_val = ValueTracker(1.0)
        phase = ValueTracker(0.0)

        M0 = np.array([0.8, 0.7, 1.0])
        u = np.array([1.05, 0.85, 0.75])

        def build_line():
            a = az.get_value()
            tv = t_val.get_value()

            O = proj3d((0, 0, 0), a)
            Ax = proj3d((3.5, 0, 0), a)
            Ay = proj3d((0, 3.5, 0), a)
            Az = proj3d((0, 0, 3.4), a)

            g = VGroup()

            # Subtle Oxyz axes
            g.add(Arrow(O, Ax, buff=0, stroke_color="#475569", stroke_width=1.8, max_tip_length_to_length_ratio=0.05))
            g.add(Arrow(O, Ay, buff=0, stroke_color="#475569", stroke_width=1.8, max_tip_length_to_length_ratio=0.05))
            g.add(Arrow(O, Az, buff=0, stroke_color="#475569", stroke_width=1.8, max_tip_length_to_length_ratio=0.05))
            g.add(Text("x", font="Noto Serif", slant=ITALIC, font_size=20, color=TEXT_SUB).next_to(Ax, DOWN, buff=0.08))
            g.add(Text("y", font="Noto Serif", slant=ITALIC, font_size=20, color=TEXT_SUB).next_to(Ay, RIGHT, buff=0.08))
            g.add(Text("z", font="Noto Serif", slant=ITALIC, font_size=20, color=TEXT_SUB).next_to(Az, UP, buff=0.08))

            # Full 3D line d
            p_start = proj3d(M0 - 2.1 * u, a)
            p_end = proj3d(M0 + 2.5 * u, a)
            g.add(glow_line(p_start, p_end, SKY_BLUE, width=2.8, opacity=0.82))
            g.add(streaming_particles(p_start, p_end, phase.get_value(), GOLD_SOFT, seed=52, count=14))

            pM0 = proj3d(M0, a)
            pU = proj3d(M0 + u, a)
            pM = proj3d(M0 + tv * u, a)

            # Direction vector u at M0
            g.add(glow_arrow(pM0, pU, CYAN, width=4.0))
            g.add(Text("u", font="Noto Sans", weight=BOLD, font_size=21, color=CYAN).next_to((pM0 + pU) / 2, UL, buff=0.14))

            # Displacement vector M0M = t*u
            if abs(tv) > 0.12:
                g.add(glow_arrow(pM0, pM, GOLD, width=4.2))

            g.add(glow_orb(pM0, ICE_BLUE, radius=0.088))
            g.add(make_point_badge("M₀", pM0, [0.36, -0.26], ICE_BLUE))

            g.add(glow_orb(pM, GOLD, radius=0.092))
            g.add(make_point_badge("M", pM, [-0.34, 0.28], GOLD))

            # Live parameter readout at top-left of stage
            g.add(Text(f"t = {tv:+.2f}", font="Noto Sans", weight=BOLD, font_size=24, color=GOLD).move_to([-2.65, 3.72, 0]))
            return g

        mob = always_redraw(build_line)

        self.set_top_info("M(t) = M₀ + t·u   (t ∈ ℝ)", color="#7dd3fc")
        self.set_pill("M₀M = t·u   với VTCP u = (a; b; c) ≠ 0", color=CYAN, width=7.2)
        self.play(FadeIn(mob, run_time=1.3), rate_func=EASE)
        self.wait(2.2)

        # Sweep parameter t smoothly from +1.0 -> +2.1 -> -1.6 -> +1.4
        self.play(t_val.animate.set_value(2.15), phase.animate.increment_value(8.0), run_time=7.0, rate_func=EASE)
        self.play(t_val.animate.set_value(-1.65), az.animate.set_value(-0.36), phase.animate.increment_value(10.0), run_time=9.2, rate_func=EASE)

        self.set_top_info("Phương trình tham số:  x = x₀+at,  y = y₀+bt,  z = z₀+ct", color=GOLD, bold=True)
        self.set_pill("x = x₀ + at  |  y = y₀ + bt  |  z = z₀ + ct", color=GOLD, width=7.4)
        self.play(t_val.animate.set_value(1.55), az.animate.set_value(-0.74), phase.animate.increment_value(10.0), run_time=9.5, rate_func=EASE)

        self.set_top_info("Khi a, b, c ≠ 0  →  rút t cho ra phương trình chính tắc", color=EMERALD, bold=True)
        self.set_pill("(x − x₀)/a  =  (y − y₀)/b  =  (z − z₀)/c", color=EMERALD, width=7.2)
        self.play(t_val.animate.set_value(0.85), az.animate.set_value(-0.52), phase.animate.increment_value(10.0), run_time=10.5, rate_func=EASE)
        self.wait(2.0)
