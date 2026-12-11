"""Chapter 55 Lesson 04: Phương trình mặt cầu — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, make_point_badge, glow_line, right_angle_mark, streaming_particles,
)

VO_CUES = [
    (0.4, "Mặt cầu tâm I bán kính R là tập hợp mọi điểm M trong không gian luôn cách tâm I một khoảng không đổi bằng R."),
    (8.6, "Bình phương đẳng thức I M bằng R, ta thu được ngay phương trình chính tắc x trừ a bình cộng y trừ b bình cộng z trừ c bình bằng R bình."),
    (18.0, "Bây giờ hãy tưởng tượng một mặt phẳng P đi ngang qua mặt cầu, với khoảng cách từ tâm I tới mặt phẳng là d."),
    (26.0, "Khi d lớn hơn R, mặt phẳng nằm hẳn bên ngoài. Khi d bằng đúng R, mặt phẳng chạm nhẹ tiếp xúc tại đúng một điểm H."),
    (34.6, "Còn khi d nhỏ hơn R, mặt phẳng cắt mặt cầu theo một đường tròn bán kính r nhỏ thỏa mãn Pythagore: r bình cộng d bình bằng R bình."),
    (43.2, "Nhớ tam giác vuông I H M màu vàng này: nó giải quyết gọn gàng mọi bài toán tương giao mặt cầu và mặt phẳng."),
]


class SphereEquationScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Phương trình mặt cầu",
            "Khoảng cách IM = R không đổi & Mặt phẳng cắt mặt cầu",
        )

        C = np.array([0.0, 0.25, 0.0])
        R = 2.35

        # Static glowing wireframe sphere (outer circle + equator + meridians)
        outer = VGroup(
            Circle(radius=R, stroke_color=SKY_BLUE, stroke_width=7.5, stroke_opacity=0.16).move_to(C),
            Circle(radius=R, stroke_color=ICE_BLUE, stroke_width=2.8, stroke_opacity=0.92, fill_color=SKY_BLUE, fill_opacity=0.07).move_to(C),
        )
        equator = Ellipse(width=2 * R, height=0.68 * R, stroke_color=INDIGO, stroke_width=1.4, stroke_opacity=0.45).move_to(C)
        merid1 = Ellipse(width=0.85 * R, height=2 * R, stroke_color=INDIGO, stroke_width=1.3, stroke_opacity=0.38).move_to(C)
        merid2 = Ellipse(width=1.65 * R, height=2 * R, stroke_color=INDIGO, stroke_width=1.2, stroke_opacity=0.30).move_to(C)
        orb_I = glow_orb(C, GOLD, radius=0.090)
        badge_I = make_point_badge("I", C, [-0.34, -0.24], GOLD)

        # ACT 1: Rotating radius IM = R
        ang = ValueTracker(0.45)

        def build_radius():
            a = ang.get_value()
            M = C + R * np.array([math.cos(a), math.sin(a), 0.0])
            seg = glow_line(C, M, GOLD, width=3.4)
            oM = glow_orb(M, CYAN, radius=0.084)
            bM = make_point_badge("M", M, [0.34 * math.cos(a), 0.34 * math.sin(a)], CYAN)
            lbl_R = Text("R", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).move_to((C + M) / 2 + np.array([-0.24 * math.sin(a), 0.24 * math.cos(a), 0.0]))
            return VGroup(seg, oM, bM, lbl_R)

        rad_mob = always_redraw(build_radius)

        self.set_top_info("Tập hợp điểm M(x; y; z) thỏa mãn  IM = R", color="#7dd3fc")
        self.set_pill("(x − a)² + (y − b)² + (z − c)² = R²", color=CYAN, width=7.0)
        self.play(FadeIn(outer, equator, merid1, merid2, orb_I, badge_I, rad_mob, run_time=1.4), rate_func=EASE)
        self.play(ang.animate.set_value(0.45 + 2.0 * math.pi), run_time=11.5, rate_func=EASE)
        self.play(FadeOut(rad_mob, run_time=0.7), rate_func=EASE)

        # ACT 2: Horizontal plane (P) descending from d > R -> d = R -> d < R
        d_tr = ValueTracker(2.95)
        phase = ValueTracker(0.0)

        def build_slice():
            d = d_tr.get_value()
            H = C + np.array([0.0, d, 0.0])
            g = VGroup()

            # Translucent perspective plane (P) at height y = C[1] + d
            pw, ph = 3.15, 0.48
            plane_poly = Polygon(
                H + np.array([-pw, -ph, 0.0]),
                H + np.array([pw - 0.55, -ph, 0.0]),
                H + np.array([pw, ph, 0.0]),
                H + np.array([-(pw - 0.55), ph, 0.0]),
                stroke_color=SKY_BLUE, stroke_width=2.0, stroke_opacity=0.82,
                fill_color=SKY_BLUE, fill_opacity=0.14,
            )
            g.add(plane_poly)

            # Vertical distance segment d = IH
            g.add(glow_line(C, H, EMERALD, width=3.0))
            g.add(glow_orb(H, EMERALD, radius=0.078))
            g.add(Text("d", font="Noto Sans", weight=BOLD, font_size=21, color=EMERALD).next_to((C + H) / 2, LEFT, buff=0.14))

            if d > R + 0.06:
                status = Text("d > R  →  Không cắt", font="Noto Sans", weight=BOLD, font_size=22, color=CORAL).move_to([-1.95, 3.72, 0])
                g.add(status)
            elif abs(d - R) <= 0.06:
                status = Text("d = R  →  Tiếp xúc tại H!", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).move_to([-1.75, 3.72, 0])
                g.add(status)
                g.add(glow_orb(H, GOLD, radius=0.105))
                g.add(make_point_badge("H", H, [0.36, 0.24], GOLD))
            else:
                r_small = math.sqrt(max(0.0, R * R - d * d))
                # Glowing golden intersection circle
                ell = Ellipse(
                    width=2.0 * r_small,
                    height=0.58 * r_small,
                    stroke_color=GOLD, stroke_width=3.2,
                    fill_color=GOLD, fill_opacity=0.22,
                ).move_to(H)
                g.add(ell)
                M = H + np.array([r_small, 0.0, 0.0])
                # Right triangle IHM: R^2 = d^2 + r^2
                g.add(glow_line(H, M, CYAN, width=3.2))
                g.add(glow_line(C, M, GOLD, width=3.6))
                g.add(streaming_particles(C, M, phase.get_value(), GOLD_SOFT, seed=54, count=10))
                g.add(right_angle_mark(H, C, M, EMERALD, size=0.24))
                g.add(glow_orb(M, CYAN, radius=0.082))
                g.add(make_point_badge("H", H, [-0.34, 0.24], EMERALD))
                g.add(make_point_badge("M", M, [0.34, 0.22], CYAN))
                g.add(Text("r", font="Noto Sans", weight=BOLD, font_size=20, color=CYAN).next_to((H + M) / 2, UP, buff=0.10))
                g.add(Text("R", font="Noto Sans", weight=BOLD, font_size=21, color=GOLD).move_to((C + M) / 2 + np.array([0.24, -0.20, 0.0])))
                status = Text("d < R  →  Cắt theo đường tròn r", font="Noto Sans", weight=BOLD, font_size=22, color=GOLD).move_to([-1.45, 3.72, 0])
                g.add(status)

            return g

        slice_mob = always_redraw(build_slice)
        self.set_top_info("Tương giao mặt phẳng (P) & mặt cầu (S)", color=GOLD, bold=True)
        self.set_pill("d > R (ngoài)  |  d = R (tiếp xúc)  |  d < R (cắt)", color=SKY_BLUE, width=7.4)
        self.play(FadeIn(slice_mob, run_time=1.0), rate_func=EASE)

        # Descend to tangent d = R
        self.play(d_tr.animate.set_value(R), run_time=6.4, rate_func=EASE)
        self.wait(2.2)

        # Descend inside d < R -> glowing intersection circle + right triangle IHM
        self.set_pill("Tam giác vuông IHM:   R² = d² + r²", color=GOLD, width=6.6)
        self.play(d_tr.animate.set_value(1.25), phase.animate.increment_value(10.0), run_time=7.8, rate_func=EASE)
        self.play(d_tr.animate.set_value(0.55), phase.animate.increment_value(10.0), run_time=6.8, rate_func=EASE)
        self.play(d_tr.animate.set_value(1.15), phase.animate.increment_value(8.0), run_time=5.4, rate_func=EASE)
        self.wait(2.0)
