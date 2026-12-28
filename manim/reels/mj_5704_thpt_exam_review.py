"""Chapter 57 Lesson 04: Ôn thi tốt nghiệp THPT định dạng mới — Mathalon Studio style."""
import math
import numpy as np
from manim import *
from mathalon_studio import (
    MathalonScene, EASE, BG_DARK, ICE_BLUE, INDIGO, CYAN, SKY_BLUE,
    EMERALD, CORAL, GOLD, GOLD_SOFT, TEXT_MAIN, TEXT_SUB,
    glow_orb, glow_line, streaming_particles,
)

VO_CUES = [
    (0.4, "Đề thi tốt nghiệp trung học phổ thông môn Toán định dạng mới chia thành ba phần rõ rệt nhằm chống khoanh bừa và đánh giá đúng năng lực."),
    (10.0, "Phần một gồm mười hai câu trắc nghiệm bốn lựa chọn chiếm ba điểm. Phần hai gồm bốn câu Đúng Sai chiếm bốn điểm. Phần ba gồm sáu câu trả lời ngắn chiếm ba điểm."),
    (21.2, "Điểm dễ mất oan nhất nằm ở phần hai Đúng Sai: thang điểm luỹ tiến nhảy vọt từ không phẩy một lên không phẩy hai lăm, không phẩy năm, rồi một điểm trọn vẹn."),
    (32.0, "Nghĩa là chỉ cần sai một ý duy nhất trong bốn ý, bạn lập tức mất nửa số điểm của câu đó. Hãy kiểm chứng độc lập từng ý một."),
    (41.2, "Và để chinh phục điểm chín cộng, hãy rà soát đồng bộ bốn mạch trụ cột lớp mười hai: Hàm số, Tích phân, Hình học O x y z, và Xác suất thống kê."),
]


class THPTExamReviewScene(MathalonScene):
    def construct(self):
        self.setup_layout(
            "Chiến lược thi THPT mới",
            "Cấu trúc 3 phần (3 – 4 – 3 điểm) & 4 mạch trụ cột",
        )

        # ACT 1: 3-Part Score Breakdown Bars (y in [-2.6, 3.2])
        parts_data = [
            ("Phần I: Trắc nghiệm 4 chọn 1", "12 câu  •  3,0 điểm", 3.0, CYAN, 2.35),
            ("Phần II: Trắc nghiệm Đúng / Sai", "4 câu × 4 ý  •  4,0 điểm", 4.0, GOLD, 0.35),
            ("Phần III: Trả lời ngắn (điền số)", "6 câu  •  3,0 điểm", 3.0, CORAL, -1.65),
        ]

        part_cards = VGroup()
        for title, sub, pts, col, yc in parts_data:
            card = RoundedRectangle(
                corner_radius=0.18, width=7.2, height=1.45,
                stroke_color=col, stroke_width=2.2, stroke_opacity=0.88,
                fill_color="#0b152c", fill_opacity=0.72,
            ).move_to([0.0, yc, 0])
            t1 = Text(title, font="Noto Sans", weight=BOLD, font_size=22, color=col).move_to([-0.2, yc + 0.34, 0])
            t2 = Text(sub, font="Noto Sans", font_size=19, color=TEXT_MAIN).move_to([-0.2, yc - 0.08, 0])
            bar_w = (pts / 4.0) * 5.8
            bar = RoundedRectangle(
                corner_radius=0.06, width=bar_w, height=0.18,
                stroke_width=0, fill_color=col, fill_opacity=0.85,
            ).move_to([-2.9 + bar_w / 2, yc - 0.48, 0])
            part_cards.add(VGroup(card, t1, t2, bar))

        self.set_top_info("Tổng điểm 10,0 chia làm 3 phần chống đoán mò", color="#7dd3fc")
        self.set_pill("Phần I: 3đ   |   Phần II: 4đ   |   Phần III: 3đ", color=CYAN, width=7.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.25) for c in part_cards], lag_ratio=0.35, run_time=2.4), rate_func=EASE)
        self.wait(16.8)

        # Fade out Act 1 -> ACT 2: Part II Progressive Scoring Staircase
        self.play(FadeOut(part_cards, run_time=0.8), rate_func=EASE)

        steps = [(1, 0.10, TEXT_SUB), (2, 0.25, SKY_BLUE), (3, 0.50, GOLD), (4, 1.00, EMERALD)]
        y_base = -2.25
        xs = [-2.55, -0.85, 0.85, 2.55]

        ax_s = glow_line([-3.55, y_base], [3.55, y_base], ICE_BLUE, width=2.2, opacity=0.85)
        stair_bars = VGroup()
        pts_curve = []
        for (cnt, score, col), x in zip(steps, xs):
            h = score * 4.75
            b = RoundedRectangle(
                corner_radius=0.10, width=1.18, height=h,
                stroke_color=col, stroke_width=2.4, stroke_opacity=0.95,
                fill_color=col, fill_opacity=0.32,
            ).move_to([x, y_base + h / 2 + 0.04, 0])
            top_pt = np.array([x, y_base + h + 0.04, 0])
            pts_curve.append(top_pt)
            s_lbl = Text(f"{score:.2f}đ", font="Noto Sans", weight=BOLD, font_size=22, color=col).move_to([x, y_base + h + 0.42, 0])
            c_lbl = Text(f"Đúng {cnt} ý", font="Noto Sans", font_size=18, color=TEXT_MAIN).move_to([x, y_base - 0.38, 0])
            stair_bars.add(VGroup(b, s_lbl, c_lbl))

        # Drop-off callout between 4 ý (1.0) and 3 ý (0.5)
        drop_arr = Arrow([xs[3] - 0.25, y_base + 4.75, 0], [xs[2] + 0.25, y_base + 2.45, 0], color=CORAL, stroke_width=4.5, buff=0.05)
        drop_txt = Text("Sai 1 ý → mất 0,5đ!", font="Noto Sans", weight=BOLD, font_size=21, color=CORAL).move_to([0.25, 2.35, 0])

        self.set_top_info("Thang điểm luỹ tiến Phần II (Đúng / Sai — 4 ý)", color=GOLD, bold=True)
        self.set_pill("0,10 → 0,25 → 0,50 → 1,00  (Kiểm chứng độc lập!)", color=CORAL, width=7.4)
        self.play(FadeIn(ax_s, run_time=0.6), rate_func=EASE)
        self.play(LaggedStart(*[FadeIn(sb, shift=UP * 0.2) for sb in stair_bars], lag_ratio=0.30, run_time=2.4), rate_func=EASE)
        self.wait(6.5)
        self.play(GrowArrow(drop_arr, run_time=0.9), FadeIn(drop_txt, run_time=0.8), rate_func=EASE)
        self.wait(8.5)

        # Fade out Act 2 -> ACT 3: 4 Grade-12 Pillars converging to 10.0 Orb
        self.play(FadeOut(ax_s, stair_bars, drop_arr, drop_txt, run_time=0.8), rate_func=EASE)

        center = np.array([0.0, 0.35, 0.0])
        pillars = [
            ("Hàm số &\nTối ưu", [-2.15, 2.25, 0.0], CYAN),
            ("Nguyên hàm &\nTích phân", [2.15, 2.25, 0.0], EMERALD),
            ("Hình học\nOxyz", [-2.15, -1.55, 0.0], GOLD),
            ("Thống kê &\nXác suất", [2.15, -1.55, 0.0], CORAL),
        ]

        nodes = VGroup()
        spokes = VGroup()
        for label, pos, col in pillars:
            p = np.array(pos)
            spokes.add(glow_line(p, center, col, width=2.8, opacity=0.78))
            box = RoundedRectangle(
                corner_radius=0.22, width=2.85, height=1.28,
                stroke_color=col, stroke_width=2.4, fill_color=BG_DARK, fill_opacity=0.92,
            ).move_to(p)
            txt = Text(label, font="Noto Sans", weight=BOLD, font_size=21, color=col, line_spacing=1.15).move_to(p)
            nodes.add(VGroup(box, txt))

        hub_bg = Circle(radius=0.72, stroke_color=GOLD, stroke_width=3.2, fill_color="#0b152c", fill_opacity=0.96).move_to(center)
        hub_txt = Text("10,0", font="Noto Serif", weight=BOLD, font_size=30, color=GOLD).move_to(center)
        hub = VGroup(hub_bg, hub_txt)

        phase = ValueTracker(0.0)
        streams = always_redraw(lambda: VGroup(*[
            streaming_particles(pos, center, phase.get_value(), color=col, seed=idx + 10, count=8)
            for idx, (_, pos, col) in enumerate(pillars)
        ]))

        self.set_top_info("4 mạch kiến thức trọng tâm Lớp 12", color=EMERALD, bold=True)
        self.set_pill("Chắc nền Phần I • Độc lập Phần II • Chuẩn đơn vị Phần III", color=EMERALD, width=7.6)
        self.play(FadeIn(spokes, nodes, hub, streams, run_time=1.3), rate_func=EASE)
        self.play(phase.animate.set_value(16.0), run_time=9.0, rate_func=linear)
        self.wait(1.5)
