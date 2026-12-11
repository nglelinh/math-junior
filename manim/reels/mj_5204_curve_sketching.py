"""Chapter 52 Lesson 04: Khảo sát và vẽ đồ thị hàm số — Mathalon Studio style."""
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, BG_DARK, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_SUB,
    glow_orb, make_point_badge, glow_line, glow_dashed_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Mỗi họ hàm số đều có một dấu vân tay hình học và một tâm đối xứng bí mật."),
    (6.2, "Với hàm bậc ba, nhìn nhánh ngoài cùng bên phải: nhánh đi lên khi a dương, và lật đi xuống khi a âm."),
    (14.0, "Đặc biệt, mọi đồ thị bậc ba đều nhận điểm uốn I — nơi đạo hàm cấp hai bằng không — làm tâm đối xứng."),
    (22.2, "Nối hai điểm bất kỳ đối xứng nhau qua I, chúng luôn xoay cân bằng hoàn hảo quanh tâm vàng này."),
    (29.8, "Sang hàm phân thức bậc nhất trên bậc nhất: giao điểm của tiệm cận đứng và tiệm cận ngang chính là tâm đối xứng."),
    (38.0, "Còn với hàm bậc hai trên bậc nhất, giao điểm của tiệm cận đứng và tiệm cận xiên cũng là tâm đối xứng."),
    (45.4, "Nhận diện tâm đối xứng giúp bạn kiểm tra chéo và vẽ đồ thị chuẩn xác ngay từ cái nhìn đầu tiên."),
]


class CurveSketchingScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Dấu vân tay của Đồ thị",
            "Nhận diện dạng đồ thị & tâm đối xứng",
        )

        ox, oy = 0.0, 0.0
        sx, sy = 1.05, 1.05

        def to_pt(x, y):
            return np.array([ox + x * sx, oy + y * sy, 0.0])

        x_axis = Arrow(to_pt(-3.5, 0), to_pt(3.5, 0), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.04)
        y_axis = Arrow(to_pt(0, -3.5), to_pt(0, 3.5), buff=0, stroke_color="#475569", stroke_width=2.0, max_tip_length_to_length_ratio=0.04)
        lbl_x = Text("x", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(x_axis.get_end(), DOWN, buff=0.12)
        lbl_y = Text("y", font="Noto Serif", slant=ITALIC, font_size=22, color=TEXT_SUB).next_to(y_axis.get_end(), RIGHT, buff=0.12)
        self.play(FadeIn(x_axis, y_axis, lbl_x, lbl_y, run_time=0.8), rate_func=EASE)

        # ACT 1: Cubic y = a*(0.45 x^3 - 1.35 x) with animated a from +1 to -1 and back to +1
        a_val = ValueTracker(1.0)
        xs = np.linspace(-2.3, 2.3, 180)

        def cubic_y(x, a):
            return a * (0.45 * (x ** 3) - 1.35 * x)

        cubic_curve = always_redraw(lambda: VGroup(
            VMobject(stroke_color=EMERALD if a_val.get_value() >= 0 else CORAL, stroke_width=7.0, stroke_opacity=0.22).set_points_smoothly([to_pt(x, cubic_y(x, a_val.get_value())) for x in xs]),
            VMobject(stroke_color=ICE_BLUE, stroke_width=3.2, stroke_opacity=0.96).set_points_smoothly([to_pt(x, cubic_y(x, a_val.get_value())) for x in xs]),
        ))

        self.set_top_info("Họ 1: Hàm bậc ba   y = ax³ + bx² + cx + d", color="#7dd3fc")
        self.set_pill("a > 0  →  Nhánh phải đi LÊN (↗)", color=EMERALD, width=6.6)
        self.set_caption("Nhánh ngoài cùng bên phải tiết lộ ngay dấu của hệ số a")
        self.play(FadeIn(cubic_curve, run_time=1.2), rate_func=EASE)
        self.wait(1.8)

        # Flip a from +1 to -1 smoothly
        self.set_pill("a < 0  →  Nhánh phải đi XUỐNG (↘)", color=CORAL, width=6.6)
        self.play(a_val.animate.set_value(-1.0), run_time=3.4, rate_func=EASE)
        self.wait(1.2)
        self.play(a_val.animate.set_value(1.0), run_time=2.6, rate_func=EASE)

        # Highlight Inflection Point I = (0, 0) as center of symmetry
        pI = to_pt(0, 0)
        orbI = glow_orb(pI, GOLD, radius=0.092)
        badgeI = make_point_badge("I", pI, [0.38, -0.34], GOLD)

        t_sym = ValueTracker(1.65)
        phase = ValueTracker(0.0)

        def build_sym_pair():
            x = t_sym.get_value()
            y = cubic_y(x, 1.0)
            pP = to_pt(x, y)
            pQ = to_pt(-x, -y)
            chord = glow_line(pQ, pP, GOLD, width=2.4, opacity=0.88)
            parts = streaming_particles(pQ, pP, phase.get_value(), GOLD_SOFT, seed=19, count=12)
            oP = glow_orb(pP, CYAN, radius=0.082)
            oQ = glow_orb(pQ, CYAN, radius=0.082)
            bP = make_point_badge("P", pP, [0.34, 0.28], CYAN)
            bQ = make_point_badge("P'", pQ, [-0.36, -0.28], CYAN)
            return VGroup(chord, parts, oP, oQ, bP, bQ)

        sym_pair = always_redraw(build_sym_pair)
        self.set_pill("Điểm uốn I (y'' = 0)  là  TÂM ĐỐI XỨNG", color=GOLD, width=6.9)
        self.set_caption("Mọi cặp điểm P, P' luôn đối xứng hoàn hảo qua điểm uốn I")
        self.play(FadeIn(orbI, badgeI, sym_pair, run_time=1.0), rate_func=EASE)
        self.play(t_sym.animate.set_value(0.75), phase.animate.increment_value(10.0), run_time=5.4, rate_func=EASE)
        self.play(t_sym.animate.set_value(1.95), phase.animate.increment_value(8.0), run_time=4.2, rate_func=EASE)

        # ACT 2: Hyperbola (ax+b)/(cx+d) centered at I = (0.6, 0.5)
        act1 = VGroup(cubic_curve, orbI, badgeI, sym_pair)
        self.play(FadeOut(act1, run_time=0.9), rate_func=EASE)

        cx, cy = 0.5, 0.45
        va = glow_dashed_line(to_pt(cx, -3.3), to_pt(cx, 3.3), CORAL, width=2.4, opacity=0.9)
        ha = glow_dashed_line(to_pt(-3.3, cy), to_pt(3.3, cy), CYAN, width=2.4, opacity=0.9)
        pI2 = to_pt(cx, cy)
        orbI2 = glow_orb(pI2, GOLD, radius=0.092)
        badgeI2 = make_point_badge("I", pI2, [-0.36, 0.34], GOLD)

        def hyp(x):
            return cy + 1.15 / (x - cx)

        hl_pts = [to_pt(x, hyp(x)) for x in np.linspace(-3.2, cx - 0.34, 120) if abs(hyp(x)) <= 3.35]
        hr_pts = [to_pt(x, hyp(x)) for x in np.linspace(cx + 0.34, 3.2, 120) if abs(hyp(x)) <= 3.35]
        hyp_grp = VGroup(
            VMobject(stroke_color=SKY_BLUE, stroke_width=6.6, stroke_opacity=0.22).set_points_smoothly(hl_pts),
            VMobject(stroke_color=ICE_BLUE, stroke_width=3.1, stroke_opacity=0.95).set_points_smoothly(hl_pts),
            VMobject(stroke_color=SKY_BLUE, stroke_width=6.6, stroke_opacity=0.22).set_points_smoothly(hr_pts),
            VMobject(stroke_color=ICE_BLUE, stroke_width=3.1, stroke_opacity=0.95).set_points_smoothly(hr_pts),
        )

        self.set_top_info("Họ 2: Phân thức (ax + b)/(cx + d)  —  Không cực trị", color=CYAN, bold=True)
        self.set_pill("Tâm đối xứng I = giao điểm TCĐ & TCN", color=GOLD, width=6.9)
        self.set_caption("Hai nhánh hyperbol đối xứng nhau qua giao điểm hai tiệm cận")
        self.play(Create(va, run_time=0.8), Create(ha, run_time=0.8), Create(hyp_grp, run_time=1.4), FadeIn(orbI2, badgeI2, run_time=0.8), rate_func=EASE)

        t_h = ValueTracker(0.7)
        sym_h = always_redraw(lambda: VGroup(
            glow_line(to_pt(cx - t_h.get_value(), hyp(cx - t_h.get_value())), to_pt(cx + t_h.get_value(), hyp(cx + t_h.get_value())), GOLD, width=2.4),
            glow_orb(to_pt(cx + t_h.get_value(), hyp(cx + t_h.get_value())), EMERALD, radius=0.080),
            glow_orb(to_pt(cx - t_h.get_value(), hyp(cx - t_h.get_value())), EMERALD, radius=0.080),
        ))
        self.play(FadeIn(sym_h, run_time=0.5), rate_func=EASE)
        self.play(t_h.animate.set_value(2.15), run_time=4.4, rate_func=EASE)

        # ACT 3: Oblique rational y = 0.65 x + 0.9 / x centered at O(0,0)
        act2 = VGroup(va, ha, hyp_grp, orbI2, badgeI2, sym_h)
        self.play(FadeOut(act2, run_time=0.9), rate_func=EASE)

        va3 = glow_dashed_line(to_pt(0, -3.3), to_pt(0, 3.3), CORAL, width=2.4, opacity=0.9)
        ob3 = glow_line(to_pt(-3.2, -2.08), to_pt(3.2, 2.08), GOLD, width=2.6, opacity=0.92)
        pI3 = to_pt(0, 0)
        orbI3 = glow_orb(pI3, GOLD, radius=0.092)
        badgeI3 = make_point_badge("I", pI3, [0.36, -0.34], GOLD)

        def rat2(x):
            return 0.65 * x + 0.9 / x

        r2_l = [to_pt(x, rat2(x)) for x in np.linspace(-3.2, -0.32, 130) if abs(rat2(x)) <= 3.35]
        r2_r = [to_pt(x, rat2(x)) for x in np.linspace(0.32, 3.2, 130) if abs(rat2(x)) <= 3.35]
        r2_grp = VGroup(
            VMobject(stroke_color=INDIGO, stroke_width=6.6, stroke_opacity=0.24).set_points_smoothly(r2_l),
            VMobject(stroke_color=ICE_BLUE, stroke_width=3.1, stroke_opacity=0.95).set_points_smoothly(r2_l),
            VMobject(stroke_color=INDIGO, stroke_width=6.6, stroke_opacity=0.24).set_points_smoothly(r2_r),
            VMobject(stroke_color=ICE_BLUE, stroke_width=3.1, stroke_opacity=0.95).set_points_smoothly(r2_r),
        )

        # Extrema at x = +- sqrt(0.9/0.65) = +- 1.1767
        xe = float(np.sqrt(0.9 / 0.65))
        pE1 = to_pt(xe, rat2(xe))
        pE2 = to_pt(-xe, rat2(-xe))
        ext_chord = glow_line(pE2, pE1, GOLD, width=2.4, opacity=0.9)
        parts_e = always_redraw(lambda: streaming_particles(pE2, pE1, phase.get_value(), GOLD_SOFT, seed=51, count=14))
        oE1 = glow_orb(pE1, CYAN, radius=0.084)
        oE2 = glow_orb(pE2, EMERALD, radius=0.084)

        self.set_top_info("Họ 3: Phân thức (ax² + bx + c)/(mx + n)", color=INDIGO, bold=True)
        self.set_pill("Tâm đối xứng I = giao điểm TCĐ & TCX", color=GOLD, width=6.9)
        self.set_caption("Hai cực trị cũng đối xứng nhau qua giao điểm TCĐ và TCX")
        self.play(Create(va3, run_time=0.8), Create(ob3, run_time=1.0), Create(r2_grp, run_time=1.6), FadeIn(orbI3, badgeI3, run_time=0.8), rate_func=EASE)
        self.play(Create(ext_chord, run_time=1.0), FadeIn(oE1, oE2, parts_e, run_time=0.8), rate_func=EASE)
        self.play(phase.animate.increment_value(12.0), run_time=6.4, rate_func=linear)
