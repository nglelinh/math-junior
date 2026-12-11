"""Chapter 54 Lesson 02: Hệ trục tọa độ Oxyz — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, make_point_badge, glow_dashed_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Để gắn địa chỉ số cho mọi điểm trong không gian, ta dựng hệ trục O x y z gồm ba trục đôi một vuông góc tại gốc O."),
    (8.6, "Trên ba trục lần lượt đặt ba vectơ đơn vị i, j, k có độ dài bằng một và vuông góc từng đôi một."),
    (16.2, "Lấy một điểm M bất kì. Hạ hình chiếu vuông góc lên ba trục, ta đọc được hoành độ x, tung độ y và cao độ z."),
    (24.6, "Theo quy tắc hình hộp, vectơ O M chính là đường chéo của hình hộp chữ nhật có ba cạnh x, y, z."),
    (32.8, "Khi di chuyển điểm M trong không gian, hình hộp chiếu co giãn nhịp nhàng, còn bộ ba tọa độ cập nhật ngay tức thì."),
    (41.2, "Nhờ đó, mọi bài toán hình học không gian đều quy về đại số với bộ ba số thực x, y, z."),
]


def proj3d(pt, az, el=0.38, scale=0.88, center=(-0.25, -0.45)):
    x, y, z = pt
    ca, sa = math.cos(az), math.sin(az)
    ce, se = math.cos(el), math.sin(el)
    xr = x * ca - y * sa
    yr = x * sa + y * ca
    xp = xr
    yp = yr * se + z * ce
    return np.array([center[0] + xp * scale, center[1] + yp * scale, 0.0])


def glow_arrow(p1, p2, color, width=3.2):
    a, b = np.array(p1), np.array(p2)
    if np.linalg.norm(b - a) < 1e-4:
        return VGroup()
    g = VGroup()
    g.add(Line(a, b, stroke_color=color, stroke_width=width * 2.5, stroke_opacity=0.18))
    g.add(Arrow(a, b, buff=0, stroke_color=color, stroke_width=width, max_tip_length_to_length_ratio=0.14, tip_length=0.20))
    return g


class OxyzCoordinatesScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Hệ trục tọa độ Oxyz",
            "Gắn địa chỉ (x; y; z) cho mọi điểm bằng ba vectơ đơn vị",
        )

        az = ValueTracker(-0.62)
        mx = ValueTracker(2.4)
        my = ValueTracker(2.0)
        mz = ValueTracker(2.2)
        show_box = ValueTracker(0.0)
        phase = ValueTracker(0.0)

        def build_scene():
            a = az.get_value()
            x, y, z = mx.get_value(), my.get_value(), mz.get_value()
            sb = show_box.get_value()

            O = proj3d((0, 0, 0), a)
            Ax = proj3d((4.1, 0, 0), a)
            Ay = proj3d((0, 4.1, 0), a)
            Az = proj3d((0, 0, 3.8), a)

            g = VGroup()

            # Subtle Oxy floor grid
            for k in range(1, 4):
                g.add(Line(proj3d((k, 0, 0), a), proj3d((k, 3.6, 0), a), stroke_color=INDIGO, stroke_width=1.0, stroke_opacity=0.22))
                g.add(Line(proj3d((0, k, 0), a), proj3d((3.6, k, 0), a), stroke_color=INDIGO, stroke_width=1.0, stroke_opacity=0.22))

            # Coordinate axes
            g.add(Arrow(O, Ax, buff=0, stroke_color="#64748b", stroke_width=2.2, max_tip_length_to_length_ratio=0.05))
            g.add(Arrow(O, Ay, buff=0, stroke_color="#64748b", stroke_width=2.2, max_tip_length_to_length_ratio=0.05))
            g.add(Arrow(O, Az, buff=0, stroke_color="#64748b", stroke_width=2.2, max_tip_length_to_length_ratio=0.05))

            g.add(Text("x", font="Noto Serif", slant=ITALIC, font_size=22, color=CYAN).next_to(Ax, DOWN, buff=0.10))
            g.add(Text("y", font="Noto Serif", slant=ITALIC, font_size=22, color=EMERALD).next_to(Ay, RIGHT, buff=0.10))
            g.add(Text("z", font="Noto Serif", slant=ITALIC, font_size=22, color=CORAL).next_to(Az, UP, buff=0.10))

            # Unit vectors i, j, k
            pi = proj3d((1.1, 0, 0), a)
            pj = proj3d((0, 1.1, 0), a)
            pk = proj3d((0, 0, 1.1), a)
            g.add(glow_arrow(O, pi, CYAN, width=3.6))
            g.add(glow_arrow(O, pj, EMERALD, width=3.6))
            g.add(glow_arrow(O, pk, CORAL, width=3.6))

            g.add(Text("i", font="Noto Sans", weight=BOLD, font_size=19, color=CYAN).next_to(pi, DOWN, buff=0.14))
            g.add(Text("j", font="Noto Sans", weight=BOLD, font_size=19, color=EMERALD).next_to(pj, DOWN, buff=0.14))
            g.add(Text("k", font="Noto Sans", weight=BOLD, font_size=19, color=CORAL).next_to(pk, LEFT, buff=0.14))

            if sb > 0.05:
                Px = proj3d((x, 0, 0), a)
                Py = proj3d((0, y, 0), a)
                Pz = proj3d((0, 0, z), a)
                Pxy = proj3d((x, y, 0), a)
                Pxz = proj3d((x, 0, z), a)
                Pyz = proj3d((0, y, z), a)
                PM = proj3d((x, y, z), a)

                # Translucent rectangular box faces
                g.add(Polygon(O, Px, Pxy, Py, stroke_width=0, fill_color=SKY_BLUE, fill_opacity=0.10 * sb))
                g.add(Polygon(Pz, Pxz, PM, Pyz, stroke_width=0, fill_color=GOLD, fill_opacity=0.08 * sb))

                # Dashed projection edges
                for u, v, c in [
                    (Px, Pxy, CYAN), (Py, Pxy, EMERALD),
                    (Pxy, PM, CORAL), (Pz, Pxz, CYAN),
                    (Pz, Pyz, EMERALD), (Pxz, PM, EMERALD),
                    (Pyz, PM, CYAN), (Px, Pxz, CORAL), (Py, Pyz, CORAL),
                ]:
                    g.add(glow_dashed_line(u, v, c, width=1.6, opacity=0.58 * sb, dash_length=0.11))

                # Golden position vector OM
                om_end = O + sb * (PM - O)
                g.add(glow_arrow(O, om_end, GOLD, width=4.4))
                if sb > 0.85:
                    g.add(streaming_particles(O, PM, phase.get_value(), GOLD_SOFT, seed=31, count=14))

                # Projection orbs
                g.add(glow_orb(Px, CYAN, radius=0.068))
                g.add(glow_orb(Py, EMERALD, radius=0.068))
                g.add(glow_orb(Pz, CORAL, radius=0.068))
                g.add(glow_orb(PM, GOLD, radius=0.094))
                g.add(make_point_badge("M", PM, [0.36, 0.28], GOLD))

                # Coordinate readout badge inside top-left of stage
                coord_lbl = Text(
                    f"M({x:.1f}; {y:.1f}; {z:.1f})",
                    font="Noto Sans", weight=BOLD, font_size=22, color=GOLD,
                ).move_to([-2.35, 3.72, 0])
                g.add(coord_lbl)

            g.add(glow_orb(O, ICE_BLUE, radius=0.082))
            g.add(make_point_badge("O", O, [-0.32, -0.26], ICE_BLUE))
            return g

        mob = always_redraw(build_scene)

        self.set_top_info("Hệ trực chuẩn Oxyz:  |i| = |j| = |k| = 1", color="#7dd3fc")
        self.set_pill("i ⊥ j ⊥ k   tại gốc O(0; 0; 0)", color=CYAN, width=6.2)
        self.play(FadeIn(mob, run_time=1.3), rate_func=EASE)
        self.play(az.animate.set_value(-0.42), run_time=8.5, rate_func=EASE)

        # Reveal point M and rectangular box
        self.set_top_info("Chiếu vuông góc lên 3 trục → hoành x, tung y, cao z", color=GOLD, bold=True)
        self.set_pill("OM = x·i + y·j + z·k  ⇔  M(x; y; z)", color=GOLD, width=7.2)
        self.play(show_box.animate.set_value(1.0), az.animate.set_value(-0.68), run_time=7.8, rate_func=EASE)
        self.wait(1.6)

        # Smoothly move M around 3D space while gently rotating
        self.play(
            mx.animate.set_value(3.1),
            my.animate.set_value(1.4),
            mz.animate.set_value(2.8),
            az.animate.set_value(-0.46),
            phase.animate.increment_value(12.0),
            run_time=9.2,
            rate_func=EASE,
        )
        self.play(
            mx.animate.set_value(1.6),
            my.animate.set_value(3.0),
            mz.animate.set_value(1.9),
            az.animate.set_value(-0.72),
            phase.animate.increment_value(12.0),
            run_time=9.2,
            rate_func=EASE,
        )
        self.play(
            mx.animate.set_value(2.5),
            my.animate.set_value(2.2),
            mz.animate.set_value(2.4),
            az.animate.set_value(-0.58),
            phase.animate.increment_value(10.0),
            run_time=7.2,
            rate_func=EASE,
        )
        self.wait(1.8)
