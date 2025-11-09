from manim import *

class PolarFunctionScene(Scene):
    def construct(self):
        # Title with typewriter animation
        title = Text("Polar Function: r = sin(2θ)").scale(0.7)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)

        # Circle radii and max radius
        radii = [0.5, 1, 1.5, 2]
        biggest_radius = max(radii)
        extension = 0.5
        radial_length = biggest_radius + extension

        # Draw circles
        circles = VGroup()
        for r in radii:
            c = Circle(radius=r, stroke_color=BLUE, stroke_width=1)
            c.move_to(ORIGIN)
            circles.add(c)

        # Draw radials (12 lines)
        radials = VGroup()
        for angle in np.linspace(0, TAU, 12, endpoint=False):
            line = Line(LEFT * radial_length, RIGHT * radial_length, stroke_color=GRAY, stroke_width=1)
            line.rotate(angle)
            radials.add(line)

        # Labels for main axes at 0, π/2, π, 3π/2
        labels = VGroup()

        # Use LaTeX strings for pi — no Unicode
        axis_angles_labels = [
            (0, "0"),
            (PI/2, "\\pi/2"),
            (PI, "\\pi"),
            (3*PI/2, "3\\pi/2")
        ]

        for angle, label_str in axis_angles_labels:
            x = (radial_length + 0.2) * np.cos(angle)
            y = (radial_length + 0.2) * np.sin(angle)
            label = MathTex(label_str).scale(0.7)
            label.move_to(np.array([x, y, 0]))
            labels.add(label)

        # Play the circle, radial, and labels animations
        self.play(Create(circles), Create(radials), Write(labels))
        self.wait(1)

        # Polar graph: r = sin(2θ)
        graph = ParametricFunction(
            lambda t: np.array([
                np.sin(2 * t) * np.cos(t),
                np.sin(2 * t) * np.sin(t),
                0
            ]),
            t_range=[0, TAU],
            color=YELLOW,
            stroke_width=3
        )

        self.play(Create(graph), run_time=3)
        self.wait(2)
