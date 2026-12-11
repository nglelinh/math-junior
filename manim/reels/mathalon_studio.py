"""Mathalon-inspired motion-first Manim Studio helpers for math-junior (9:16 vertical)."""
import math
import random
import numpy as np
from manim import *

# Standard 9:16 Vertical Reel Config
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 30
config.background_color = "#060914"

BG_DARK = "#060914"
STAGE_BG = "#081022"
GRID_COL = "#10203a"
STAGE_BORDER = "#1e3a5f"

ICE_BLUE = "#e0f2fe"
INDIGO = "#a5b4fc"
CYAN = "#22d3ee"
SKY_BLUE = "#60a5fa"
EMERALD = "#34d399"
CORAL = "#fb7185"
GOLD = "#fbbf24"
GOLD_SOFT = "#fef08a"
TEXT_MAIN = "#eef2ff"
TEXT_SUB = "#8ea4c8"

# Smooth, unhurried easing curve
EASE = rate_functions.ease_in_out_sine


def p3(xy):
    return np.array([float(xy[0]), float(xy[1]), 0.0])


def make_stage():
    """Return subtle digital-grid stage background + border."""
    grid = VGroup()
    for x in np.arange(-4.0, 4.1, 0.5):
        grid.add(Line([x, -4.4, 0], [x, 4.4, 0], stroke_color=GRID_COL, stroke_width=1.0, stroke_opacity=0.52))
    for y in np.arange(-4.0, 4.1, 0.5):
        grid.add(Line([-4.1, y, 0], [4.1, y, 0], stroke_color=GRID_COL, stroke_width=1.0, stroke_opacity=0.52))
    border = RoundedRectangle(
        corner_radius=0.28, width=8.2, height=8.8,
        stroke_color=STAGE_BORDER, stroke_width=1.6, stroke_opacity=0.68,
        fill_color=STAGE_BG, fill_opacity=0.38,
    )
    return VGroup(border, grid)


def make_header(title_text, subtitle_text):
    """Fixed Mathalon-style serif header + clean sans subtitle (no chapter/lesson numbers)."""
    title = Text(title_text, font="Noto Serif", weight=BOLD, font_size=37, color=TEXT_MAIN)
    if title.width > 8.1:
        title.scale_to_fit_width(8.1)
    title.move_to([0, 6.65, 0])
    sub = Text(subtitle_text, font="Noto Sans", font_size=24, color=TEXT_SUB)
    if sub.width > 7.8:
        sub.scale_to_fit_width(7.8)
    sub.next_to(title, DOWN, buff=0.18)
    wm = Text("math-junior", font="Noto Sans", font_size=18, color=TEXT_SUB).set_opacity(0.42)
    wm.move_to([3.15, -7.25, 0])
    return VGroup(title, sub, wm)


def make_pill(text, color=GOLD, width=6.4):
    bg = RoundedRectangle(
        corner_radius=0.28, width=width, height=0.64,
        stroke_color=color, stroke_width=1.8, stroke_opacity=0.90,
        fill_color="#0b1224", fill_opacity=0.92,
    ).move_to([0, -5.05, 0])
    txt = Text(text, font="Noto Sans", weight=BOLD, font_size=22, color=color)
    if txt.width > width - 0.45:
        txt.scale_to_fit_width(width - 0.45)
    txt.move_to(bg.get_center())
    return VGroup(bg, txt)


def make_top_info(text, color="#7dd3fc", bold=False):
    t = Text(text, font="Noto Sans", weight=BOLD if bold else NORMAL, font_size=22, color=color)
    if t.width > 8.0:
        t.scale_to_fit_width(8.0)
    t.move_to([0, 4.72, 0])
    return t


def make_caption_text(text):
    cap = Text(text, font="Noto Sans", weight=BOLD, font_size=26, color=WHITE, line_spacing=1.25)
    if cap.width > 7.9:
        cap.scale_to_fit_width(7.9)
    cap.move_to([0, -6.25, 0])
    return cap


def glow_orb(pt, color, radius=0.082):
    """Crisp, compact glowing orb with bright white core and tight halo."""
    pt3 = p3(pt)
    g = VGroup()
    for r_mul, op in [(2.0, 0.16), (1.4, 0.34)]:
        g.add(Circle(radius=radius * r_mul, stroke_width=0, fill_color=color, fill_opacity=op).move_to(pt3))
    core = Circle(
        radius=radius,
        stroke_color=WHITE,
        stroke_width=1.9,
        fill_color=color,
        fill_opacity=0.95,
    ).move_to(pt3)
    center_dot = Dot(pt3, radius=radius * 0.34, color=WHITE).set_opacity(0.95)
    g.add(core, center_dot)
    return g


def make_point_badge(letter, pt, offset_vec, color):
    """Circular dark badge around a vertex/point letter so it never collides with lines."""
    pos = p3(pt) + np.array([offset_vec[0], offset_vec[1], 0.0])
    bg = Circle(radius=0.19, stroke_color=color, stroke_width=1.4, fill_color=BG_DARK, fill_opacity=0.90).move_to(pos)
    txt = Text(letter, font="Noto Sans", weight=BOLD, font_size=21, color=color).move_to(pos)
    return VGroup(bg, txt)


def glow_line(p1, p2, color, width=2.8, opacity=1.0):
    a, b = p3(p1), p3(p2)
    g = VGroup()
    if np.linalg.norm(b - a) < 1e-4:
        return g
    for w_mul, op_mul in [(3.2, 0.14), (1.85, 0.32)]:
        g.add(Line(a, b, stroke_color=color, stroke_width=width * w_mul, stroke_opacity=op_mul * opacity))
    g.add(Line(a, b, stroke_color=color, stroke_width=width, stroke_opacity=opacity))
    return g


def glow_dashed_line(p1, p2, color, width=2.2, opacity=0.9, dash_length=0.14):
    a, b = p3(p1), p3(p2)
    if np.linalg.norm(b - a) < 1e-4:
        return VGroup()
    return DashedLine(a, b, dash_length=dash_length, stroke_color=color, stroke_width=width, stroke_opacity=opacity)


def right_angle_mark(vertex, dir1_pt, dir2_pt, color, size=0.20, opacity=0.90):
    v, d1, d2 = p3(vertex), p3(dir1_pt), p3(dir2_pt)
    v1, v2 = d1 - v, d2 - v
    n1, n2 = np.linalg.norm(v1), np.linalg.norm(v2)
    if n1 < 1e-4 or n2 < 1e-4:
        return VGroup()
    u1, u2 = (v1 / n1) * size, (v2 / n2) * size
    return VMobject(stroke_color=color, stroke_width=2.0, stroke_opacity=opacity).set_points_as_corners([
        v + u1, v + u1 + u2, v + u2
    ])


def streaming_particles(p1, p2, phase_val, color=GOLD_SOFT, seed=42, count=14):
    """Gentle glowing dust particles drifting along segment p1->p2."""
    rng = random.Random(seed)
    a, b = p3(p1), p3(p2)
    u = b - a
    L = np.linalg.norm(u)
    if L < 1e-4:
        return VGroup()
    n_vec = np.array([-u[1], u[0], 0.0]) / L
    parts = VGroup()
    for _ in range(count):
        s0 = rng.uniform(0.05, 0.95)
        lat = rng.uniform(-0.10, 0.10)
        spd = rng.uniform(0.6, 1.25)
        s = (s0 + phase_val * 0.11 * spd) % 1.0
        pos = a + s * u + lat * n_vec
        if abs(pos[0]) < 3.95 and abs(pos[1]) < 4.25:
            parts.add(Dot(pos, radius=0.026, color=color).set_opacity(0.76 * math.sin(s * math.pi)))
    return parts


class MathalonScene(Scene):
    """Base Scene with stage, header, top info, pill badge, and smooth caption switcher."""

    def setup_layout(self, title_text, subtitle_text):
        self.add(make_stage(), make_header(title_text, subtitle_text))
        self.top_info = make_top_info("")
        self.add(self.top_info)
        self.pill_holder = VGroup()
        self.add(self.pill_holder)
        self.cap_holder = VGroup()
        self.add(self.cap_holder)

    def set_top_info(self, text, color="#7dd3fc", bold=False):
        self.top_info.become(make_top_info(text, color=color, bold=bold))

    def set_pill(self, text, color=GOLD, width=6.4, animate=True):
        new_pill = make_pill(text, color=color, width=width)
        if len(self.pill_holder) > 0:
            old = self.pill_holder[0]
            if animate:
                self.play(FadeOut(old, run_time=0.25), FadeIn(new_pill, run_time=0.35), rate_func=EASE)
            else:
                self.remove(old)
                self.add(new_pill)
            self.pill_holder.remove(old)
        else:
            if animate:
                self.play(FadeIn(new_pill, run_time=0.45), rate_func=EASE)
            else:
                self.add(new_pill)
        self.pill_holder.add(new_pill)

    def set_caption(self, text, rt=0.35):
        new_cap = make_caption_text(text)
        if len(self.cap_holder) > 0:
            old = self.cap_holder[0]
            self.play(FadeOut(old, run_time=0.22), FadeIn(new_cap, run_time=rt), rate_func=EASE)
            self.cap_holder.remove(old)
        else:
            self.play(FadeIn(new_cap, run_time=rt), rate_func=EASE)
        self.cap_holder.add(new_cap)
