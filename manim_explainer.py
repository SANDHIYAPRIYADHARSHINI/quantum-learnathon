from manim import *
import numpy as np

class PQCExplainer(Scene):
    def construct(self):
        title = Text("Beyond the Quantum Threat", font_size=38)
        subtitle = Text("Period finding vs. noisy lattices", font_size=24, color=BLUE_B)
        subtitle.next_to(title, DOWN)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # Scene 1: a^k mod N
        heading = Text("Shor's route: find the period", font_size=30).to_edge(UP)
        self.play(FadeIn(heading))
        N, a = 15, 2
        values = [pow(a, k, N) for k in range(16)]
        axes = Axes(x_range=[0, 15, 1], y_range=[0, 16, 4],
                    x_length=10, y_length=4,
                    axis_config={"include_numbers": True})
        dots = VGroup(*[
            Dot(axes.c2p(k, values[k]), color=YELLOW)
            for k in range(len(values))
        ])
        labels = Text("2ᵏ mod 15 repeats with period 4", font_size=24, color=YELLOW)
        labels.next_to(axes, DOWN)
        self.play(Create(axes), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.08))
        self.play(Write(labels))
        self.wait(2)
        self.play(FadeOut(axes), FadeOut(dots), FadeOut(labels), FadeOut(heading))

        # Scene 2: lattice points and shortest visible vector
        heading2 = Text("Lattice geometry", font_size=30).to_edge(UP)
        plane = NumberPlane(x_range=[-6, 6, 1], y_range=[-4, 4, 1],
                            background_line_style={"stroke_opacity": 0.35})
        b1 = np.array([2.0, 0.5, 0])
        b2 = np.array([0.5, 1.5, 0])
        points = VGroup()
        for i in range(-3, 4):
            for j in range(-3, 4):
                p = i*b1 + j*b2
                points.add(Dot(plane.c2p(p[0], p[1]), radius=0.045, color=BLUE_C))
        short = Line(plane.c2p(0,0), plane.c2p(0.5,1.5), color=YELLOW, stroke_width=6)
        note = Text("SVP: shortest non-zero lattice vector", font_size=22)
        note.to_edge(DOWN)
        self.play(FadeIn(heading2), Create(plane), LaggedStart(*[FadeIn(p) for p in points], lag_ratio=0.01))
        self.play(Create(short), FadeIn(note))
        self.wait(2)
        self.play(FadeOut(plane), FadeOut(points), FadeOut(short), FadeOut(note), FadeOut(heading2))

        # Scene 3: LWE equation and noise
        h = Text("Learning With Errors", font_size=32).to_edge(UP)
        eq = MathTex(r"b = A s + e \pmod q", font_size=54)
        clean = MathTex(r"b = A s \pmod q", color=GREEN_C, font_size=38)
        noisy = MathTex(r"b = A s + e \pmod q", color=YELLOW, font_size=38)
        clean.shift(UP*0.8)
        noisy.shift(DOWN*0.8)
        explanation = Text("Small errors hide the exact linear relation", font_size=23)
        explanation.to_edge(DOWN)
        self.play(FadeIn(h), Write(eq))
        self.wait(1)
        self.play(Transform(eq, clean))
        self.wait(1)
        self.play(Transform(eq, noisy), FadeIn(explanation))
        self.wait(3)
        self.play(FadeOut(h), FadeOut(eq), FadeOut(explanation))

        # Closing: accurate scope
        close = Text("ML-KEM (FIPS 203)", font_size=38, color=BLUE_B)
        sub = Text("A standardized lattice-based key encapsulation mechanism", font_size=22)
        sub.next_to(close, DOWN)
        caveat = Text("Illustrations explain intuition; they do not prove security.", font_size=20, color=GRAY_B)
        caveat.to_edge(DOWN)
        self.play(Write(close), FadeIn(sub), FadeIn(caveat))
        self.wait(4)
        self.play(FadeOut(close), FadeOut(sub), FadeOut(caveat))
