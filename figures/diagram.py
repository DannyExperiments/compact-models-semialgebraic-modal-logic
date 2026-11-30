"""Three-dimensional coordinate schematic of the double's seam collar."""

title = "A two-sided collar at the seam"
subtitle = "Compact models for semialgebraic modal logic"
formula = "Radius r = R − t²"
notes = [
    "The teal traces represent different fiber points u.",
    "Each passes through both t < 0 and t > 0.",
    "",
    "The orange trace is the seam t = 0.",
    "Its radius is R for every point of the fiber.",
    "",
    "The collar chart keeps t as a separate coordinate.",
    "The two sides can therefore share the same radius",
    "without identifying their points.",
]
alt = "Parallel arcing traces represent distinct fiber coordinates. The seam joins their peaks, where t is zero."
lines = []
for fiber in (-0.85, -0.42, 0, 0.42, 0.85):
    points = [(i / 30 - 1, fiber, .8 - .85 * (i / 30 - 1)**2)
              for i in range(61)]
    lines.append(('curve', points))
for t in (-1, -.72, -.40, 0, .40, .72, 1):
    z = .8 - .85 * t**2
    lines.append(('grid', [(t, -.85, z), (t, .85, z)]))
lines.append(('tangent', [(0, -.85, .8), (0, .85, .8)]))
dots = [('focus', (0, 0, .8))]
labels = [('t < 0', (-1, -.85, -.05), -20, 10),
          ('t = 0', (0, 0, .8), -10, -26),
          ('t > 0', (1, .85, -.05), -3, 10)]
