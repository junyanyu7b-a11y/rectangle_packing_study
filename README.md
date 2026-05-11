# Rectangle Packing Study

## Overview

This is a learning project on 2D rectangle packing and layout optimization.

The project is based on the Python library `rectangle-packing-solver`, which solves a 2D rectangle packing problem using Sequence-pair representation and Simulated Annealing.

Through this project, I studied how rectangular modules can be represented, optimized, decoded into positions, and visualized as a floorplan.

## Keywords

- Rectangle Packing
- Layout Optimization
- Sequence-pair
- Simulated Annealing
- Floorplanning
- Python

## Project Structure

```text
layout_packing_study
├── examples
│   ├── experiment_rotation_allowed.py
│   ├── experiment_rotation_not_allowed.py
│   └── experiment_seed_3333.py
├── images
│   ├── layout_rotation_allowed.png
│   ├── layout_rotation_not_allowed.png
│   └── layout_seed_3333.png
├── mini_reproduction
│   ├── 01_mini_problem.py
│   ├── 02_mini_solution.py
│   ├── 03_mini_floorplan.py
│   ├── 04_mini_sequence_pair.py
│   └── 05_mini_decode.py
└── README.md
```

## Experiments

### 1. Rotation Allowed

In this experiment, the fourth rectangle is allowed to rotate.

```python
{"width": 1, "height": 5, "rotatable": True}
```

Result:

- Bounding box: `(8, 7.2)`
- Area: `57.6`

![Rotation allowed](images/layout_rotation_allowed.png)

### 2. Rotation Not Allowed

In this experiment, the fourth rectangle is not allowed to rotate.

```python
{"width": 1, "height": 5, "rotatable": False}
```

Result:

- Bounding box: `(4, 15)`
- Area: `60`

![Rotation not allowed](images/layout_rotation_not_allowed.png)

This comparison shows that allowing rotation can improve the compactness of the layout.

### 3. Different Random Seed

In this experiment, the fourth rectangle is allowed to rotate, but the random seed is changed to `3333`.

```python
seed = 3333
```

Result:

- The layout can change when the random seed changes.
- The Sequence-pair can also change.
- In this experiment, the final area is still `57.6`.

![Seed 3333](images/layout_seed_3333.png)

This shows that Simulated Annealing is a stochastic search method. Different random seeds may lead to different layouts or different Sequence-pairs.

## Mini Reproduction

In addition to using the original library, I created simplified Python scripts to reproduce the main ideas of the implementation.

### 01_mini_problem.py

This file reproduces the role of `Problem`.

It converts input rectangles into a unified internal format.

For example:

```python
[4, 6]
```

is converted into:

```python
{"id": 0, "width": 4, "height": 6, "rotatable": False}
```

### 02_mini_solution.py

This file reproduces the role of `Solution`.

It stores the final result as:

```text
sequence_pair + floorplan
```

### 03_mini_floorplan.py

This file reproduces the role of `Floorplan`.

It stores:

- positions
- bounding box
- area

### 04_mini_sequence_pair.py

This file reproduces the basic idea of Sequence-pair.

For example:

```python
pair = ([2, 3, 1, 0], [1, 2, 0, 3])
```

The program calculates the position of each rectangle in the two sequences and determines relative relations such as:

```text
1 is to the left of 0
2 is above 1
3 is above 0
```

It also converts these relations into horizontal and vertical constraints.

### 05_mini_decode.py

This file reproduces a simplified decoding process.

The program uses horizontal and vertical constraints to calculate:

- x coordinates
- y coordinates
- positions
- bounding box
- area

The final result is:

```text
Bounding box: (8, 7.2)
Area: 57.6
```

## What I Learned

Through this project, I learned that:

1. Sequence-pair can represent relative positions between rectangles.
2. Relative relations can be converted into horizontal and vertical constraints.
3. Rectangle coordinates can be calculated from these constraints.
4. Simulated Annealing can search for better layouts by changing the Sequence-pair.
5. Rotation constraints and random seeds can affect the final layout.

## Future Work

Possible future extensions include:

- Reading the original Sequence-pair paper in more detail.
- Understanding the full `solver.py` implementation.
- Comparing multiple random seeds statistically.
- Extending the model to warehouse layout optimization.
- Considering aisle width, waiting space, and shared space as decision variables.