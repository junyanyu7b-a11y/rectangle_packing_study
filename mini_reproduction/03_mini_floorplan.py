class MyFloorplan:
    def __init__(self, positions, bounding_box):
        self.positions = positions
        self.bounding_box = bounding_box
        self.area = bounding_box[0] * bounding_box[1]
    
    def __repr__(self):
        return "MyFloorplan({'positions': " + str(self.positions) + ", 'bounding_box': " + str(self.bounding_box) + ", 'area': " + str(self.area) + "})"
    
#测试代码
positions = [
    {"id": 0, "x": 4, "y": 0, "width": 4, "height": 6},
    {"id": 1, "x": 0, "y": 0, "width": 4, "height": 4},  
]
bounding_box = (8, 7.2)  # width, height

floorplan = MyFloorplan(positions, bounding_box)
print(floorplan)
