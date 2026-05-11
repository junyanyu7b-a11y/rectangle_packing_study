import random

#4个矩形
n = 4

#初始 Sequence_pair
gp = [2, 3, 1, 0] #G+
gn = [1, 2, 0, 3] #G-

#0不旋转，1旋转
rotations = [0, 0, 0, 1]

#state = G+ + G- + rotations
state = gp + gn + rotations

print("Initial gp:", gp)
print("Initial gn:", gn)
print("Initial rotations:", rotations)
print("Initial state:", state)

def retrieve_pairs(n, state):
    gp = state[0:n]
    gn = state[n:2*n]
    rotations = state[2*n:3*n]
    return gp, gn, rotations

retrieve_gp, retrieve_gn, retrieve_rotations = retrieve_pairs(n, state)
print("Retrieved gp:", retrieve_gp)
print("Retrieved gn:", retrieve_gn)
print("Retrieved rotations:", retrieve_rotations)


# mini move: swap two elements in G+ or G-
new_state = state[:]

# randomly choose to swap in G+ or G-
offset = random.choice([0, 1]) * n

#randomly choose two positions
i, j = random.sample(range(n), 2)

# swap two elements
new_state[offset + i], new_state[offset + j] = new_state[offset + j], new_state[offset + i]

new_gp, new_gn, new_rotations = retrieve_pairs(n, new_state)

print("Move offset:", offset)
print("Swapped positions:", i, j)
print("New state:", new_state)
print("New gp:", new_gp)
print("New gn:", new_gn)
print("New rotations:", new_rotations)


#toy energy: a simple score for understanding

def toy_energy(state):
    score = 0

    for index, value in enumerate(state):
        score += value * (index + 1) 

    return score

old_energy = toy_energy(state)
new_energy = toy_energy(new_state)

print("Old energy:", old_energy)
print("New energy:", new_energy)

if new_energy < old_energy:
    print("New state is better.")

else:
    print("New state is not better.")