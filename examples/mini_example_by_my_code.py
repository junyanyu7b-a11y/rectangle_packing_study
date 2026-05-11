from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# Mini example by my own code

rectangles = [
    {"id": 0, "width": 4, "height": 6},
    {"id": 1, "width": 4, "height": 4},
    {"id": 2, "width": 2.1, "height": 3.2},
    {"id": 3, "width": 5, "height": 1},
]

# 水平约束：左 -> 右
horizontal_edges = [
    (1, 0),
    (2, 0),
    (2, 3),
]

# 垂直约束：下 -> 上
vertical_edges = [
    (0, 3),
    (1, 2),
    (1, 3),
]


def get_rectangle(rect_id):
    for r in rectangles:
        if r["id"] == rect_id:
            return r
    raise ValueError("rectangle id not found")


# 初始化坐标
x = {}
y = {}

for r in rectangles:
    rect_id = r["id"]
    x[rect_id] = 0
    y[rect_id] = 0


# 根据水平约束计算 x 坐标
for left, right in horizontal_edges:
    left_rect = get_rectangle(left)
    required_x = x[left] + left_rect["width"]

    if x[right] < required_x:
        x[right] = required_x


# 根据垂直约束计算 y 坐标
for below, above in vertical_edges:
    below_rect = get_rectangle(below)
    required_y = y[below] + below_rect["height"]

    if y[above] < required_y:
        y[above] = required_y


# 生成 positions
positions = []

for r in rectangles:
    rect_id = r["id"]
    positions.append(
        {
            "id": rect_id,
            "x": x[rect_id],
            "y": y[rect_id],
            "width": r["width"],
            "height": r["height"],
        }
    )


# 计算 bounding box 和 area
max_x = 0
max_y = 0

for p in positions:
    right_edge = p["x"] + p["width"]
    top_edge = p["y"] + p["height"]

    if max_x < right_edge:
        max_x = right_edge

    if max_y < top_edge:
        max_y = top_edge

bounding_box = (max_x, max_y)
area = max_x * max_y


print("Positions:")
for p in positions:
    print(p)

print("Bounding box:", bounding_box)
print("Area:", area)


# 画图
fig, ax = plt.subplots()

for p in positions:
    rect = Rectangle(
        (p["x"], p["y"]),
        p["width"],
        p["height"],
        edgecolor="black",
        facecolor="none",
    )
    ax.add_patch(rect)

    ax.text(
        p["x"] + p["width"] / 2,
        p["y"] + p["height"] / 2,
        str(p["id"]),
        ha="center",
        va="center",
        fontsize=14,
    )

ax.set_xlim(0, max_x)
ax.set_ylim(0, max_y)
ax.set_aspect("equal")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_title("Mini Decode by My Own Code")

output_path = Path(__file__).resolve().parent.parent / "images" / "mini_decode_by_my_code.png"
plt.savefig(output_path, dpi=150, bbox_inches="tight")

print(f"Image saved to: {output_path}")