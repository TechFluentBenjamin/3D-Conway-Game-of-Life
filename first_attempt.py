#working to get my first zero-player game started.

import random
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np

# Cell state constants
EMPTY = 0
GRASS = 1
HERBIVORE = 2
CARNIVORE = 3

LABELS = {EMPTY: '', GRASS: 'G', HERBIVORE: 'H', CARNIVORE: 'C'}

# Colors: White (Empty), Light Green (Grass), Gold (Herbivore), Salmon Red (Carnivore)
CMAP = mcolors.ListedColormap(['white', '#a8e6cf', '#ffd3b6', '#ff8b94'])
NORM = mcolors.BoundaryNorm([0, 1, 2, 3, 4], CMAP.N)


def get_neighbors(r, c, size, include_diagonals=True):
  #Function for neighbor coordinates 
    neighbors = []
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            if not include_diagonals and abs(dr) + abs(dc) != 1:
                continue
            nr, nc = r + dr, c + dc
            if 0 <= nr < size and 0 <= nc < size:
                neighbors.append((nr, nc))
    return neighbors


def generate_grid_plot(size):
    grid = np.zeros((size, size), dtype=int)
    # Tracks how many seconds a Carnivore has gone without seeing a Herbivore
    carnivore_timers = {}

    # Rule 1: A grass square ("G") appears at a random place
    start_r, start_c = random.randrange(size), random.randrange(size)
    grid[start_r, start_c] = GRASS

    # Set up the figure
    fig, ax = plt.subplots(figsize=(9, 9))
    img = ax.imshow(grid, cmap=CMAP, norm=NORM)
    ax.axis('off')

    # Draw grid lines
    for i in range(size + 1):
        ax.axhline(i - 0.5, color='black', linewidth=0.5)
        ax.axvline(i - 0.5, color='black', linewidth=0.5)

    #cell object. What they look like
    texts = [
        [
            ax.text(
                c,
                r,
                LABELS[grid[r, c]],
                ha='center',
                va='center',
                fontsize=10,
                fontweight='bold',
                color='black',
            )
            for c in range(size)
        ]
        for r in range(size)
    ]



if __name__ == '__main__':
    generate_grid_plot(20)