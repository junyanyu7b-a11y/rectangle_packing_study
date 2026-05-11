class MySolution:
    def __init__(self, sequence_pair, floorplan):
        self.sequence_pair = sequence_pair
        self.floorplan = floorplan

    def __repr__(self):
        return "MySolution({'sequence_pair': " + str(self.sequence_pair) + ", 'floorplan': " + str(self.floorplan) + "})"

#测试代码
sequence_pair = ([2, 3, 1, 0], [1, 2, 0, 3])

floorplan = {
    "positions": [
        {"id": 0, "x": 4, "y": 0, "width": 4, "height": 6},
        {"id": 1, "x": 0, "y": 0, "width": 4, "height": 4},  
    ],
    "bounding_box": (8, 7.2),
    "area": 57.6,
}

solution = MySolution(sequence_pair, floorplan)
print(solution)