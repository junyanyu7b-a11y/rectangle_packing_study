# Rectangle Packing Study

## Overview

This repository is a learning project on **2D rectangle packing** and **layout optimization**.

The project has two parts:

1. **Experiments using the original library**  
   I used the Python library `rectangle-packing-solver` to run small layout optimization experiments.

2. **Mini reproduction by my own code**  
   I also implemented simplified versions of the main ideas, including `Problem`, `Solution`, `Floorplan`, `SequencePair`, and a basic decoding process.

The purpose of this project is not to build a complete optimizer from scratch, but to understand how a 2D rectangle packing solver works internally.

---

## Keywords

- Rectangle Packing
- Layout Optimization
- Floorplanning
- Sequence-pair
- Simulated Annealing
- Python
- Mini Reproduction

---

## Project Structure

```text
layout_packing_study
├── examples
│   ├── experiment_rotation_allowed.py
│   ├── experiment_rotation_not_allowed.py
│   ├── experiment_seed_3333.py
│   └── mini_example_by_my_code.py
├── images
│   ├── layout_rotation_allowed.png
│   ├── layout_rotation_not_allowed.png
│   ├── layout_seed_3333.png
│   └── mini_decode_by_my_code.png
├── mini_reproduction
│   ├── 01_mini_problem.py
│   ├── 02_mini_solution.py
│   ├── 03_mini_floorplan.py
│   ├── 04_mini_sequence_pair.py
│   ├── 05_mini_decode.py
│   └── 06_mini_solver_demo.py
└── README.md
```

---

## Environment

The experiments were implemented in Python.

Required packages:

```bash
pip install rectangle-packing-solver matplotlib
```

The original library is used in the `examples` folder, while the `mini_reproduction` folder contains simplified code written by myself.

---

## Experiments Using the Original Library

The following experiments use the original `rectangle-packing-solver` library.

### Experiment 1: Rotation Allowed

Script:

```text
examples/experiment_rotation_allowed.py
```

In this experiment, the fourth rectangle is allowed to rotate.

```python
{"width": 1, "height": 5, "rotatable": True}
```

Result:

```text
Bounding box: (8, 7.2)
Area: 57.6
```

![Rotation allowed](images/layout_rotation_allowed.png)

---

### Experiment 2: Rotation Not Allowed

Script:

```text
examples/experiment_rotation_not_allowed.py
```

In this experiment, the fourth rectangle is not allowed to rotate.

```python
{"width": 1, "height": 5, "rotatable": False}
```

Result:

```text
Bounding box: (4, 15)
Area: 60
```

![Rotation not allowed](images/layout_rotation_not_allowed.png)

### Observation

Compared with the rotation-allowed case, the layout becomes taller and the total area increases from `57.6` to `60`.

This shows that allowing rotation can improve the compactness of the layout.

---

### Experiment 3: Different Random Seed

Script:

```text
examples/experiment_seed_3333.py
```

In this experiment, the fourth rectangle is allowed to rotate, but the random seed is changed.

```python
seed = 3333
```

Result:

```text
Bounding box: (8, 7.2)
Area: 57.6
```

![Seed 3333](images/layout_seed_3333.png)

### Observation

Changing the random seed can lead to a different `SequencePair` and a different layout.

However, in this small example, the final area is still `57.6`.

This shows that Simulated Annealing is a stochastic search method.

---

## Mini Example by My Own Code

Script:

```text
examples/mini_example_by_my_code.py
```

This script does **not** call `rectangle-packing-solver`.

Instead, it uses my own simplified logic:

1. Define rectangles
2. Define horizontal constraints
3. Define vertical constraints
4. Calculate `x` coordinates
5. Calculate `y` coordinates
6. Generate `positions`
7. Calculate `bounding_box`
8. Calculate `area`
9. Visualize the result with `matplotlib`

Result:

```text
Bounding box: (8, 7.2)
Area: 57.6
```

![Mini decode by my own code](images/mini_decode_by_my_code.png)

This mini example shows that I understood the basic decoding logic from constraints to coordinates.

---

## Mini Reproduction

The `mini_reproduction` folder contains simplified implementations of the main components.

These files are not full replacements for the original library.  
They are small learning scripts created to understand the internal logic step by step.

---

### 01_mini_problem.py

This file reproduces the basic role of `Problem`.

It converts input rectangles into a unified internal format.

For example:

```python
[4, 6]
```

is converted into:

```python
{"id": 0, "width": 4, "height": 6, "rotatable": False}
```

It also supports:

```python
[1, 5, True]
```

and:

```python
{"width": 3, "height": 3, "rotatable": False}
```

---

### 02_mini_solution.py

This file reproduces the role of `Solution`.

It stores the final result as:

```text
sequence_pair + floorplan
```

This helped me understand that `Solution` is mainly a result container.

---

### 03_mini_floorplan.py

This file reproduces the role of `Floorplan`.

It stores:

- `positions`
- `bounding_box`
- `area`

For example:

```python
bounding_box = (8, 7.2)
area = 8 * 7.2
```

Result:

```text
Area: 57.6
```

---

### 04_mini_sequence_pair.py

This file reproduces the basic idea of `SequencePair`.

Example:

```python
pair = ([2, 3, 1, 0], [1, 2, 0, 3])
```

The program calculates the position of each rectangle in the two sequences.

Example output:

```text
{'id': 0, 'a': 3, 'b': 2}
{'id': 1, 'a': 2, 'b': 0}
{'id': 2, 'a': 0, 'b': 1}
{'id': 3, 'a': 1, 'b': 3}
```

Then it determines relative relations such as:

```text
1 is to the left of 0
2 is above 1
3 is above 0
```

It also converts these relations into horizontal and vertical constraints.

Example:

```text
Horizontal edges:
[(1, 0), (2, 0), (2, 3)]

Vertical edges:
[(0, 3), (1, 2), (1, 3)]
```

---

### 05_mini_decode.py

This file reproduces a simplified decoding process.

Using horizontal and vertical constraints, it calculates:

- `x` coordinates
- `y` coordinates
- `positions`
- `bounding_box`
- `area`

Example result:

```text
Positions:
{'id': 0, 'x': 4, 'y': 0, 'width': 4, 'height': 6}
{'id': 1, 'x': 0, 'y': 0, 'width': 4, 'height': 4}
{'id': 2, 'x': 0, 'y': 4, 'width': 2.1, 'height': 3.2}
{'id': 3, 'x': 2.1, 'y': 6, 'width': 5, 'height': 1}

Bounding box: (8, 7.2)
Area: 57.6
```

---

### 06_mini_solver_demo.py

This file reproduces the basic idea of `Solver`.

It shows that a candidate layout can be represented as:

```text
state = G+ + G- + rotations
```

For example:

```text
G+ = [2, 3, 1, 0]
G- = [1, 2, 0, 3]
rotations = [0, 0, 0, 1]
state = [2, 3, 1, 0, 1, 2, 0, 3, 0, 0, 0, 1]
```

The script demonstrates:

- how to retrieve `G+`, `G-`, and `rotations` from `state`
- how a simple `move()` changes the state by swapping two elements
- how an `energy()` function can be used to compare old and new states

This helped me understand the role of `solver.py` and the basic idea of Simulated Annealing.

## Main Learning Flow

The learning process can be summarized as:

```text
Input rectangles
↓
Problem
↓
SequencePair
↓
Relative relations
↓
Horizontal / vertical constraints
↓
Decode coordinates
↓
Floorplan
↓
Solution
↓
Visualization
```

---

## What I Learned

Through this project, I learned that:

1. A 2D rectangle packing problem can be represented by rectangular modules and their dimensions.
2. Sequence-pair can represent relative positions between rectangles.
3. Relative relations can be converted into horizontal and vertical constraints.
4. Coordinates can be calculated from these constraints.
5. Rotation constraints can affect the compactness of the final layout.
6. Simulated Annealing can search for better layouts by changing the Sequence-pair.
7. Different random seeds may lead to different layouts or different Sequence-pairs.

---

## Notes

This project is a learning-oriented reproduction and experiment.

The original optimization algorithm is provided by `rectangle-packing-solver`.  
My own contribution in this repository is:

- Running controlled experiments
- Comparing rotation and random seed effects
- Reproducing simplified internal components
- Writing a standalone mini decoding example

---

## Future Work

Possible future extensions include:

- Reading the original Sequence-pair paper in more detail
- Understanding the full `solver.py` implementation
- Comparing multiple random seeds statistically
- Adding more rectangles and larger benchmark cases
- Extending the idea to warehouse layout optimization
- Considering aisle width, waiting space, and shared space as decision variables