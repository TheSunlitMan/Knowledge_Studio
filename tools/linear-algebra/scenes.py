"""Original Manim Community scenes for the foundations course."""

from manim import (
    BLUE_B, DR, GOLD_B, GREEN_B, UP, WHITE, Arrow, Create, Dot, FadeIn, FadeOut,
    Line, NumberPlane, Scene, Text, Transform, VGroup, Write, config,
)

config.background_color = "#10131a"


class FoundationScene(Scene):
    def heading(self, text):
        self.play(FadeIn(Text(text, color=WHITE, font_size=40).to_edge(UP)))

    def sequence(self, lines):
        previous = None
        for line in lines:
            current = Text(line, color=GREEN_B, font_size=34)
            animations = [Write(current)]
            if previous is not None:
                animations.insert(0, FadeOut(previous))
            self.play(*animations)
            self.wait(1)
            previous = current

    def plane(self):
        grid = NumberPlane(
            x_range=[-6, 6, 1], y_range=[-3, 3, 1], x_length=12, y_length=6,
            background_line_style={"stroke_opacity": 0.22},
        ).shift([0, -0.5, 0])
        self.add(grid)
        return grid

    @staticmethod
    def arrow(grid, x, y, color, start=(0, 0)):
        return Arrow(grid.c2p(*start), grid.c2p(x, y), buff=0, color=color)


class ModularInverse(FoundationScene):
    def construct(self):
        self.heading("Обратный элемент по модулю 5")
        self.sequence(["2 · 1 ≡ 2", "2 · 2 ≡ 4", "2 · 3 ≡ 1", "2⁻¹ = 3 в поле остатков по модулю 5"])


class FieldDimension(FoundationScene):
    def construct(self):
        self.heading("Размерность зависит от поля")
        self.sequence(["z = 3 + 2i", "Над ℝ: (3, 2) в базисе (1, i)", "Над ℂ: одна координата 3 + 2i в базисе (1)"])


class PolynomialVectors(FoundationScene):
    def construct(self):
        self.heading("Многочлен как вектор")
        self.sequence(["p(t) = 1 + 4t", "q(t) = 2 − t", "(1, 4) + (2, −1) = (3, 3)", "p(t) + q(t) = 3 + 3t"])


class AffineLine(FoundationScene):
    def construct(self):
        self.heading("Проходит ли прямая через ноль?")
        grid = self.plane()
        line = Line(grid.c2p(-2, -2), grid.c2p(2, 2), color=BLUE_B)
        self.play(FadeIn(Dot(grid.c2p(0, 0), color=GOLD_B)), Create(line))
        self.wait(1)
        self.play(line.animate.shift([0, 1, 0]))
        self.wait(1)


class VectorSum(FoundationScene):
    def construct(self):
        self.heading("Линейная комбинация")
        grid = self.plane()
        self.play(Create(self.arrow(grid, 2, 1, GREEN_B)))
        self.play(Create(self.arrow(grid, 4, 0, GOLD_B, start=(2, 1))))
        self.play(Create(self.arrow(grid, 4, 0, BLUE_B)))
        self.wait(1)


class SpanDimension(FoundationScene):
    def construct(self):
        self.heading("От прямой к плоскости")
        grid = self.plane()
        first = self.arrow(grid, 2, 0, GREEN_B)
        second = self.arrow(grid, -1, 0, GOLD_B)
        self.play(Create(first), Create(second))
        self.play(Transform(second, self.arrow(grid, 0, 1, GOLD_B)))
        dots = VGroup(*(Dot(grid.c2p(2 * a, b), radius=0.04, color=BLUE_B)
                        for a in range(-2, 3) for b in range(-2, 3)))
        self.play(FadeIn(dots))
        self.wait(1)


class BasisCoordinates(FoundationScene):
    def construct(self):
        self.heading("Один вектор, два столбца координат")
        grid = self.plane()
        self.play(Create(self.arrow(grid, 3, 2, BLUE_B)))
        primary = self.arrow(grid, 1, 0, GREEN_B)
        secondary = self.arrow(grid, 0, 1, GOLD_B)
        self.play(Create(primary), Create(secondary))
        coords = Text("(3, 2)", font_size=34).to_corner(DR)
        self.play(FadeIn(coords))
        self.play(Transform(primary, self.arrow(grid, 1, 1, GREEN_B)),
                  Transform(coords, Text("(3, −1)", font_size=34).to_corner(DR)))
        self.wait(1)


class Projection(FoundationScene):
    def construct(self):
        self.heading("Проекция · ядро и образ")
        grid = self.plane()
        points = [(x, y) for x in range(-4, 5) for y in range(-2, 3)]
        dots = VGroup(*(Dot(grid.c2p(x, y), color=BLUE_B, radius=0.05) for x, y in points))
        kernel = Line(grid.c2p(0, -2), grid.c2p(0, 2), color=GOLD_B)
        image = Line(grid.c2p(-4, 0), grid.c2p(4, 0), color=GREEN_B)
        self.play(FadeIn(dots), Create(kernel))
        self.play(*(dot.animate.move_to(grid.c2p(x, 0)) for dot, (x, _) in zip(dots, points)))
        self.play(Create(image))
        self.wait(1)
