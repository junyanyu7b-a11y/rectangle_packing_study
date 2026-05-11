import rectangle_packing_solver as rps

# 1.定义矩形布局问题
# 每个矩形都表示为 (宽度, 高度)
problem = rps.Problem(
    rectangles=[
        [4, 6],
        [4, 4],
        {"width": 2.1, "height": 3.2, "rotatable": False},
        {"width": 1, "height": 5, "rotatable": True},
    ]
)

print("problem:")
print(problem)


# 2.求解布局优化问题
solution = rps.Solver().solve(
    problem=problem,
    seed=2222,
    show_progress=True,
)

print("solution:")
print(solution)


# 3.生成布局图片
rps.Visualizer().visualize(
    solution=solution,
    path="test_seed=2222.png",
)

print("\n布局图片已保存为 test_seed=2222.png")
