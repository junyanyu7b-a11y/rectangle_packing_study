class MySequencePair:
    def __init__(self, pair):
        if not isinstance(pair, tuple):
            raise TypeError("pair must be a tuple")
        
        if len(pair) != 2:
            raise ValueError("pair must have contain two lists")
        

        self.pair = pair
        self.gp = pair[0]
        self.gn = pair[1]

        if len(self.gp) != len(self.gn):
            raise ValueError("the two lists in pair must have the same length")
        
        self.n = len(self.gp)
        self.coordinates = self.pair_to_coordinates()

    def pair_to_coordinates(self):
        coordinates = []
        for i in range(self.n):
            index_p = self.gp.index(i)
            index_n = self.gn.index(i)

            coordinates.append({
                "id": i,
                "a": index_p,
                "b": index_n
            })
        return coordinates
    
    def get_coordinates(self, rectangle_id):
        for c in self.coordinates:
            if c["id"] == rectangle_id:
                return c
            
        raise ValueError("rectangle_id not found")
    
    def relation(self, i, j):
        ci = self.get_coordinates(i)
        cj = self.get_coordinates(j)

        if ci["a"] < cj["a"] and ci["b"] < cj["b"]:
            return str(i) + " is to the left of " + str(j)
        
        elif ci["a"] > cj["a"] and ci["b"] > cj["b"]:
            return str(i) + " is to the right of " + str(j)
        
        elif ci["a"] < cj["a"] and ci["b"] > cj["b"]:
            return str(i) + " is above " + str(j)
        
        elif ci["a"] > cj["a"] and ci["b"] < cj["b"]:
            return str(i) + " is below " + str(j)
        
    def all_relations(self):
        relations = []
        
        for i in range(self.n):
            for j in range(i + 1, self.n):
                relations.append(self.relation(i, j))
        return relations
    
    def constraint_edges(self):
        horizontal_edges = []
        vertical_edges = []

        for i in range(self.n):
            for j in range(i + 1, self.n):
                ci = self.get_coordinates(i)
                cj = self.get_coordinates(j)

                if ci["a"] < cj["a"] and ci["b"] < cj["b"]:
                    horizontal_edges.append((i, j))
                    #i is to the left of j

                elif ci["a"] > cj["a"] and ci["b"] > cj["b"]:
                    horizontal_edges.append((j, i))
                    #j is to the left of i  

                elif ci["a"] < cj["a"] and ci["b"] > cj["b"]:
                    vertical_edges.append((j, i))
                    #j is below i

                elif ci["a"] > cj["a"] and ci["b"] < cj["b"]:
                    vertical_edges.append((i, j))
                    #i is below j
        
        return horizontal_edges, vertical_edges


    def __repr__(self):
        return "MySequencePair({'pair': " + str(self.pair) + ", 'coordinates': " + str(self.coordinates) + "})"


#测试代码
pair = ([2, 3, 1, 0], [1, 2, 0, 3])

sp = MySequencePair(pair)
print(sp)

print(sp.relation(1, 0))
print(sp.relation(2, 1))
print(sp.relation(3, 0))

print("All relations:")
for r in sp.all_relations():
    print(r)

horizontal_edges, vertical_edges = sp.constraint_edges()
print("Horizontal edges:")
print(horizontal_edges)

print("Vertical edges:")
print(vertical_edges)