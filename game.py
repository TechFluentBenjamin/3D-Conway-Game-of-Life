#Adjusted rules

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

STARVE_TIME = 5  # Seconds without adjacent herbivores before a carnivore starves

LABELS = {EMPTY: '', GRASS: 'G', HERBIVORE: 'H', CARNIVORE: 'C'}

# Colors: White (Empty), Light Green (Grass), Gold (Herbivore), Salmon Red (Carnivore)
CMAP = mcolors.ListedColormap(['white', '#a8e6cf', '#ffd3b6', '#ff8b94'])
NORM = mcolors.BoundaryNorm([0, 1, 2, 3, 4], CMAP.N)

class EcosystemSim:
    def __init__(self, size):
        self.size = size
        self.grid = np.zeros((size, size), dtype=int)
        self.carnivore_timers = {}

        # Setup Figure
        self.fig, self.ax = plt.subplots(figsize=(9, 9))
        self.img = self.ax.imshow(self.grid, cmap=CMAP, norm=NORM)
        self.ax.axis('off')

        # Initialize Text objects for the grid labels
        self.texts = [
            [
                self.ax.text(c, r, '', ha='center', va='center', fontweight='bold', color='black')
                for c in range(size)
            ]
            for r in range(size)
        ]

    def get_neighbors(self, r, c, include_diagonals=True):
        neighbors = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                if not include_diagonals and abs(dr) + abs(dc) != 1:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.size and 0 <= nc < self.size:
                    neighbors.append((nr, nc))
        return neighbors

    def update(self, frame):
        # Carnivores clear adjacent Herbivores or starve Must run first! ---
        current_carnivores = list(zip(*np.where(self.grid == CARNIVORE)))
        for pos in current_carnivores:
            r, c = pos
            neighbors = self.get_neighbors(r, c, include_diagonals=True)
            has_herbivore_nearby = any(self.grid[n] == HERBIVORE for n in neighbors)

            if has_herbivore_nearby:
                self.carnivore_timers[pos] = 0
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        if dr == 0 and dc == 0:
                            continue
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < self.size and 0 <= nc < self.size:
                            if self.grid[nr, nc] == HERBIVORE:
                                if abs(dr) + abs(dc) == 1:  # Edge-adjacent -> Empty
                                    self.grid[nr, nc] = EMPTY
                                else:  # Diagonally-adjacent -> Grass
                                    self.grid[nr, nc] = GRASS
            else:
                self.carnivore_timers[pos] = self.carnivore_timers.get(pos, 0) + 1
                if self.carnivore_timers[pos] >= STARVE_TIME:
                    self.grid[r, c] = EMPTY
                    self.carnivore_timers.pop(pos, None)

        # Snapshot existing grass and herbivores before new spawns this tick
        grass_coords = list(zip(*np.where(self.grid == GRASS)))
        existing_herbivores = list(zip(*np.where(self.grid == HERBIVORE)))

        #Rule 2: Grass spreads to an adjacent Empty square
        for r, c in grass_coords:
            empty_adj = [n for n in self.get_neighbors(r, c) if self.grid[n] == EMPTY]
            if empty_adj:
                nr, nc = random.choice(empty_adj)
                self.grid[nr, nc] = GRASS

        #Rule 3: 3x3 block of Grass -> Center becomes Herbivore
        h_centers = []
        for r in range(1, self.size - 1):
            for c in range(1, self.size - 1):
                if np.all(self.grid[r - 1 : r + 2, c - 1 : c + 2] == GRASS):
                    h_centers.append((r, c))

        for r, c in h_centers:
            if np.all(self.grid[r - 1 : r + 2, c - 1 : c + 2] == GRASS):
                self.grid[r, c] = HERBIVORE

        # Rule 2b: Grass survival (0-1 dies, 2-6 lives, 7-8 dies) 
        grid_snapshot = self.grid.copy()
        current_grass = list(zip(*np.where(grid_snapshot == GRASS)))
        for r, c in current_grass:
            neighbors = self.get_neighbors(r, c, include_diagonals=True)
            grass_neighbors = sum(1 for n in neighbors if grid_snapshot[n] == GRASS)

            if grass_neighbors < 2 or grass_neighbors > 6:
                self.grid[r, c] = EMPTY

        #Rule 3: 3x3 block of Grass -> Center becomes Herbivore
        h_centers = []
        for r in range(1, self.size - 1):
            for c in range(1, self.size - 1):
                if np.all(self.grid[r - 1 : r + 2, c - 1 : c + 2] == GRASS):
                    h_centers.append((r, c))

        for r, c in h_centers:
            if np.all(self.grid[r - 1 : r + 2, c - 1 : c + 2] == GRASS):
                self.grid[r, c] = HERBIVORE

        # Rule 4: Herbivore spawns another Herbivore in an edge-adjacent square 
        for r, c in existing_herbivores:
            valid_adj = [
                (nr, nc)
                for nr, nc in self.get_neighbors(r, c, include_diagonals=False)
                if self.grid[nr, nc] in (EMPTY, GRASS)
            ]
            if valid_adj:
                nr, nc = random.choice(valid_adj)
                self.grid[nr, nc] = HERBIVORE

        #Rule 5: 3x3 block of Herbivores/Carnivores -> Center becomes Carnivore
        c_centers = []
        for r in range(1, self.size - 1):
            for c in range(1, self.size - 1):
                block = self.grid[r - 1 : r + 2, c - 1 : c + 2]
                if np.all(np.isin(block, [HERBIVORE, CARNIVORE])) and np.any(block == HERBIVORE):
                    c_centers.append((r, c))
        for r, c in c_centers:
            block = self.grid[r - 1 : r + 2, c - 1 : c + 2]
            if np.all(np.isin(block, [HERBIVORE, CARNIVORE])) and np.any(block == HERBIVORE):
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        nr, nc = r + dr, c + dc
                        self.carnivore_timers.pop((nr, nc), None)

                        if dr == 0 and dc == 0:
                            self.grid[nr, nc] = CARNIVORE
                            self.carnivore_timers[(nr, nc)] = 0
                        elif abs(dr) + abs(dc) == 1:  # Edge-adjacent -> Empty
                            self.grid[nr, nc] = EMPTY
                        else:  # Diagonally-adjacent -> Grass
                            self.grid[nr, nc] = GRASS

# Rule 5b: Herbivore overcrowding (dies if > 6 Herbivore neighbors) ---
        grid_snapshot = self.grid.copy()
        current_herbivores = list(zip(*np.where(grid_snapshot == HERBIVORE)))
        for r, c in current_herbivores:
            neighbors = self.get_neighbors(r, c, include_diagonals=True)
            herbivore_neighbors = sum(1 for n in neighbors if grid_snapshot[n] == HERBIVORE)

            if herbivore_neighbors > 6:
                self.grid[r, c] = EMPTY

        #  Update Visuals 
        self.img.set_data(self.grid)
        for r in range(self.size):
            for c in range(self.size):
                self.texts[r][c].set_text(LABELS[self.grid[r, c]])

        self.ax.set_title(f'Ecosystem Simulation — Time: {frame + 1}s')
        return [self.img] + [txt for row in self.texts for txt in row]

    def run(self):
        # Rule 1: Initial 2x2 Grass cluster (each cell starts with 3 neighbors)
        start_r = random.randrange(self.size - 1)
        start_c = random.randrange(self.size - 1)
        self.grid[start_r : start_r + 2, start_c : start_c + 2] = GRASS

        self.anim = FuncAnimation(
            self.fig, self.update, interval=500, blit=False, cache_frame_data=False
        )
        plt.show()

if __name__ == '__main__':
    sim = EcosystemSim(20)
    sim.run()