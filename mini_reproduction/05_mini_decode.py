#根据约束计算矩形坐标

rectangle = [
    {"id": 0, "width": 4, "height": 6},
    {"id": 1, "width": 4, "height": 4},
    {"id": 2, "width": 2.1, "height": 3.2},
    {"id": 3, "width": 5, "height": 1},
]

#水平约束左右
horizontal_edges = [(1, 0), 
                    (2, 0), 
                    (2, 3),
]

#垂直约束下上
vertical_edges = [(0, 3), 
                  (1, 2),
                  (1, 3),
]

# 初始化坐标
x = {}
y = {}

for i in rectangle:
    rect_id = i["id"]
    x[rect_id] = 0
    y[rect_id] = 0

print("Initial x:", x)
print("Initial y:", y)

def get_rectangle(rect_id):
    for r in rectangle:
        if r["id"] == rect_id:
            return r
    raise ValueError("rectangle_id not found")

#根据水平约束更新x坐标
for left, right in horizontal_edges:
    left_rect = get_rectangle(left)
    required_x = x[left] + left_rect["width"]

    if x[right] < required_x:
        x[right] = required_x

print("After horizontal constraints, x:", x)

#根据垂直约束更新y坐标
for below, above in vertical_edges:
    below_rect = get_rectangle(below)
    required_y = y[below] + below_rect["height"]

    if y[above] < required_y:
        y[above] = required_y

print("After vertical constraints, y:", y)

#输出最终坐标
positions = []

for r in rectangle:
    rect_id = r["id"]
    
    positions.append({
        "id": rect_id,
        "x": x[rect_id],
        "y": y[rect_id],
        "width": r["width"],
        "height": r["height"],
    })

print("positions")
for p in positions:
    print(p)

#计算bounding_box and area
max_x = 0
max_y = 0

for p in positions:
    right_edge = p["x"] + p["width"]
    top_edge = p["y"] + p["height"]

    if right_edge > max_x:
        max_x = right_edge

    if top_edge > max_y:
        max_y = top_edge

bounding_box = (max_x, max_y)
area = max_x * max_y

print("Bounding box:", bounding_box)
print("Area:", area)