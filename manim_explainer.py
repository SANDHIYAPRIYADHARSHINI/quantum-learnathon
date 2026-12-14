"""Animated inserts for the recording plan, using the same examples as the app."""

import numpy as np
from manim import (
    BLUE_B, ORANGE, TEAL_B, UP, Axes, Create, Dot, FadeIn, FadeOut,
    LaggedStart, Line, Scene, Text, Transform, VGroup, Write,
)

from pqc_lab import candidate_scores, conditioned_qft, lattice_points, lwe_samples, modular_powers


class PQCExplainer(Scene):
    def construct(self):
        title = Text("Beyond the Quantum Threat", font_size=44)
        self.play(Write(title))
        self.wait(2)
        self.play(FadeOut(title))
        self.show_period()
        self.show_lattice()
        self.show_noise()
        closing = Text("ML-KEM  /  NIST FIPS 203", font_size=42, color=TEAL_B)
        self.play(Write(closing))
        self.wait(3)

    def show_period(self):
        title = Text("Before the inverse QFT", font_size=36).to_edge(UP)
        values = modular_powers(15, 2, 5)
        before, after = conditioned_qft(values, 1)
        axes = Axes(x_range=[0, 32, 8], y_range=[0, 0.30, 0.10], x_length=10, y_length=4)
        self.play(Write(title), Create(axes))
        bars = VGroup(*[
            Line(axes.c2p(index, 0), axes.c2p(index, value), color=BLUE_B, stroke_width=6)
            for index, value in enumerate(before) if value > 1e-9
        ])
        self.play(LaggedStart(*(Create(bar) for bar in bars), lag_ratio=0.1))
        self.wait(2)
        peaks = VGroup(*[
            Line(axes.c2p(index, 0), axes.c2p(index, value), color=ORANGE, stroke_width=8)
            for index, value in enumerate(after) if value > 1e-9
        ])
        after_title = Text("After the inverse QFT", font_size=36).to_edge(UP)
        self.play(Transform(title, after_title), FadeOut(bars), FadeIn(peaks))
        caption = Text("y = 8 of 32 gives 1/4; order 4 gives factors 3 and 5.", font_size=24)
        caption.next_to(axes, -UP)
        self.play(FadeIn(caption))
        self.wait(4)
        self.play(FadeOut(VGroup(title, axes, peaks, caption)))

    def show_lattice(self):
        title = Text("Nearly parallel basis vectors", font_size=36).to_edge(UP)
        basis, _, points, shortest = lattice_points("Nearly parallel", 2, 2)
        axes = Axes(x_range=[-18, 18, 6], y_range=[-9, 9, 3], x_length=10.8, y_length=5.4)
        dots = VGroup(*(Dot(axes.c2p(*point), radius=0.055, color=BLUE_B) for point in points))
        basis_lines = VGroup(*(
            Line(axes.c2p(0, 0), axes.c2p(*point), stroke_width=5, color=TEAL_B)
            for point in basis
        ))
        short_lines = VGroup(*(
            Line(axes.c2p(0, 0), axes.c2p(*point), stroke_width=7, color=ORANGE)
            for point in shortest
        ))
        caption = Text("The short difference has length 1.", font_size=25).next_to(axes, -UP)
        self.play(Write(title), Create(axes), FadeIn(dots))
        self.play(Create(basis_lines))
        self.play(Create(short_lines), FadeIn(caption))
        self.wait(4)
        self.play(FadeOut(VGroup(title, axes, dots, basis_lines, short_lines, caption)))

    def show_noise(self):
        title = Text("Learning With Errors", font_size=36).to_edge(UP)
        equation = Text("Public b = A · secret + error  (mod q)", font_size=36)
        labels = []
        for noise in (0, 2):
            matrix, _, _, _, observed = lwe_samples(4, 17, 23, noise)
            scores = candidate_scores(matrix, observed, 17)
            exact = np.count_nonzero(scores == 0)
            label = Text(f"Error scale {noise}: {exact} exact fits", font_size=28, color=ORANGE)
            labels.append(label.next_to(equation, -UP, buff=0.65))
        self.play(Write(title), Write(equation), FadeIn(labels[0]))
        self.wait(2)
        self.play(Transform(labels[0], labels[1]))
        self.wait(4)
        self.play(FadeOut(VGroup(title, equation, labels[0])))
