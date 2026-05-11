import rectangle_packing_solver as rps

# 1.定义矩形布局问题
# 每个矩形都表示为 (宽度, 高度)
problem = rps.Problem(
    rectangles=[
        [4, 6],
        [4, 4],
        [5, 5],
        {"width": 2.1, "height": 3.2, "rotatable": False},
        {"width": 1, "height": 5, "rotatable": True},
    ]
)

print("problem:")
print(problem)


# 2.求解布局优化问题
solution = rps.Solver().solve(
    problem=problem,
    seed=1111,
    show_progress=True,
)

print("solution:")
print(solution)


# 3.生成布局图片
rps.Visualizer().visualize(
    solution=solution,
    path="加新矩形.png",
)

print("\n布局图片已保存为 加新矩形.png")
