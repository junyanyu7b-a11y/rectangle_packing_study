class MyProblem:
    def __init__(self, rectangles):
        self.rectangles = []
        self.n = 0

        if not isinstance(rectangles, list):
            raise TypeError("rectangles must be a list.")
        
        for r in rectangles:
            if isinstance(r, (list, tuple)):
                new_rectangle = {
                    "id": self.n,
                    "width": r[0],
                    "height": r[1],
                    "rotatable": r[2] if len(r) >= 3 else False,
                }
            
            elif isinstance(r, dict):
                new_rectangle = {
                    "id": self.n,
                    "width": r["width"],
                    "height": r["height"],
                    "rotatable": r["rotatable"] if "rotatable" in r else False,
                }
            
            else:
                raise TypeError("A rectangle must be a list, tuple, or a dict.")

            self.rectangles.append(new_rectangle)
            self.n += 1


    def __repr__(self):
        return "MyProblem({'n': " + str(self.n) + ", 'rectangles': " + str(self.rectangles) + "})"

#测试代码
rectangles = [
    [4, 6], 
    [4, 4],
    [1, 5, True],
    {"width": 3, "height": 3, "rotatable": False},
    (2, 2, True)
]

problem = MyProblem(rectangles)
print(problem)