from pathlib import Path
import rectangle_packing_solver as rps

# Experiment 3: Different random seed
# 第四个矩形允许旋转，但使用 seed=3333

rectangles = [
    {"width": 4, "height": 6, "rotatable": False},
    {"width": 4, "height": 4, "rotatable": False},
    {"width": 2.1, "height": 3.2, "rotatable": False},
    {"width": 1, "height": 5, "rotatable": True},
]

problem = rps.Problem(rectangles)

print("problem:")
print(problem)

solution = rps.Solver().solve(
    problem=problem,
    seed=3333,
    show_progress=True,
)

print("solution:")
print(solution)

output_path = Path(__file__).resolve().parent.parent / "images" / "layout_seed_3333.png"

rps.Visualizer().visualize(
    solution=solution,
    path=str(output_path),
)

print(f"\nImage saved to: {output_path}")