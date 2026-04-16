"""
GPT-6 200 万 Token 演示 — 示范 Manim 代码（约 80 行）

这段代码就是 E1 视频 s01/s07 里嵌入播放的那段真实成片。
也是 s05 场景里 "Claude 流式写出来" 的那段代码。
"""
from manim import *

# 配色（沿用 gpt6_spud 风格）
BG           = "#0A0E1A"
OPENAI_GREEN = "#10A37F"
SPUD_GOLD    = "#C89B6B"
TEXT_MAIN    = "#E5EAF0"
ACCENT_BLUE  = "#4BA6E0"
FONT         = "Yuanti SC"

config.pixel_height = 810
config.pixel_width = 1440
config.frame_height = 8
config.frame_width = 14.222


class GPT6Demo(Scene):
    """15 秒 GPT-6 Token 量级对比演示"""

    def construct(self):
        self.camera.background_color = BG

        # —— 开场：标题出场 ——
        title = Text("GPT-6", font=FONT, font_size=96,
                     color=OPENAI_GREEN, weight=BOLD)
        subtitle = Text("200 万 Token 是什么概念",
                        font=FONT, font_size=36, color=TEXT_MAIN)
        header = VGroup(title, subtitle).arrange(DOWN, buff=0.5)

        self.play(FadeIn(title, scale=0.5), run_time=0.8)
        self.play(Write(subtitle), run_time=0.6)
        self.wait(1.0)
        self.play(header.animate.to_edge(UP, buff=0.8), run_time=0.5)

        # —— 主体：三条对比尺（label 右对齐 + bar 固定 x 起点）——
        rows_data = [
            ("一本书",   2.0,  "200K",        ACCENT_BLUE),
            ("一部三体", 5.5,  "900K",        SPUD_GOLD),
            ("GPT-6",   10.0,  "2,000,000",   OPENAI_GREEN),
        ]

        bars = VGroup()
        for i, (label, width, num, col) in enumerate(rows_data):
            y = 1.0 - i * 1.2
            lbl = Text(label, font=FONT, font_size=26,
                       color=col, weight=BOLD)
            lbl.move_to([-5.2, y, 0], aligned_edge=RIGHT)
            bar = Rectangle(width=width, height=0.48,
                            fill_color=col, fill_opacity=0.9,
                            stroke_color=col, stroke_width=1.5)
            bar.move_to([-5.0, y, 0], aligned_edge=LEFT)
            num_t = Text(num, font=FONT, font_size=24,
                         color=TEXT_MAIN, weight=BOLD)
            num_t.next_to(bar, RIGHT, buff=0.25)
            bars.add(VGroup(lbl, bar, num_t))

        for row in bars:
            self.play(
                FadeIn(row[0], shift=RIGHT * 0.2),
                GrowFromEdge(row[1], LEFT),
                FadeIn(row[2], shift=LEFT * 0.2),
                run_time=0.7,
            )

        # —— 强调最大值 ——
        emphasis = SurroundingRectangle(
            bars[-1], color=OPENAI_GREEN, buff=0.12, stroke_width=3
        )
        self.play(Create(emphasis), run_time=0.5)
        self.play(emphasis.animate.set_stroke(opacity=0), run_time=0.3)

        # —— 收尾金句 ——
        punch = Text("两部三体  一次读完",
                     font=FONT, font_size=48,
                     color=SPUD_GOLD, weight=BOLD)
        punch.to_edge(DOWN, buff=0.8)
        self.play(Write(punch), run_time=1.0)

        self.wait(2.0)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
