from pathlib import Path
import rectangle_packing_solver as rps

# 4个矩形
rectangles = [
    {"width": 4, "height": 6, "rotatable": False},
    {"width": 4, "height": 4, "rotatable": False},
    {"width": 2.1, "height": 3.2, "rotatable": False},
    {"width": 1, "height": 5, "rotatable": False},   # 这里不允许旋转
]

# 建立问题
problem = rps.Problem(rectangles)

print("problem:")
print(problem)

# 求解
solution = rps.Solver().solve(
    problem=problem,
    seed=2222,
    show_progress=True,
)

print("solution:")
print(solution)

# 输出图片到 images 文件夹
output_path = Path(__file__).resolve().parent.parent / "images" / "layout_rotation_not_allowed.png"

rps.Visualizer().visualize(
    solution=solution,
    path=str(output_path),
)

print(f"\nImage saved to: {output_path}")