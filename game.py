# First attempt. Buggy.
# meat eaters don't die, park becomes a static state.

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
        self.texts = [[self.ax.text(c, r, '', ha='center', va='center', 
                       fontweight='bold', color='black') 
                       for c in range(size)] for r in range(size)]

    def get_neighbors(self, r, c, include_diagonals=True):
        neighbors = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0: continue
                if not include_diagonals and abs(dr) + abs(dc) != 1: continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.size and 0 <= nc < self.size:
                    neighbors.append((nr, nc))
        return neighbors

    def update(self, frame):
    #Snapshot of herbivores 
        existing_herbivores = list(zip(*np.where(self.grid == HERBIVORE)))

#Grass spreading logic
        grass_coords = list(zip(*np.where(self.grid == GRASS)))
        for r, c in grass_coords:
            empty_adj = [n for n in self.get_neighbors(r, c) if self.grid[n] == EMPTY]
            if empty_adj:
                nr, nc = random.choice(empty_adj)
                self.grid[nr, nc] = GRASS

# 3 X 3 grass becomes H. in center
        h_centers = []
        for r in range(1, self.size - 1):
            for c in range(1, self.size - 1):
                if np.all(self.grid[r - 1 : r + 2, c - 1 : c + 2] == GRASS):
                    h_centers.append((r, c))

        for r, c in h_centers:
            if np.all(self.grid[r - 1 : r + 2, c - 1 : c + 2] == GRASS):
                self.grid[r, c] = HERBIVORE

#Rule 4: Herbivore spawns another Herbivore
        for r, c in existing_herbivores:
            valid_adj = [
                (nr, nc)
                for nr, nc in self.get_neighbors(r, c, include_diagonals=False)
                if self.grid[nr, nc] in (EMPTY, GRASS)
            ]
            if valid_adj:
                nr, nc = random.choice(valid_adj)
                self.grid[nr, nc] = HERBIVORE

# 3X3 Herb becomes a meat eater!
        c_centers = []
        for r in range(1, self.size - 1):
            for c in range(1, self.size - 1):
                if np.all(self.grid[r - 1 : r + 2, c - 1 : c + 2] == HERBIVORE):
                    c_centers.append((r, c))

        for r, c in c_centers:
            if np.all(self.grid[r - 1 : r + 2, c - 1 : c + 2] == HERBIVORE):
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        if dr == 0 and dc == 0:
                            self.grid[r, c] = CARNIVORE
                            self.carnivore_timers[(r, c)] = 0
                        elif abs(dr) + abs(dc) == 1:
                            self.grid[r + dr, c + dc] = EMPTY
                        else:
                            self.grid[r + dr, c + dc] = GRASS

# Carnivore starves 
        current_carnivores = list(zip(*np.where(self.grid == CARNIVORE)))
        for pos in current_carnivores:
            r, c = pos
            neighbors = self.get_neighbors(r, c, include_diagonals=True)
            has_herbivore_nearby = any(self.grid[n] == HERBIVORE for n in neighbors)

            if has_herbivore_nearby:
                self.carnivore_timers[pos] = 0
            else:
                self.carnivore_timers[pos] = self.carnivore_timers.get(pos, 0) + 1
                if self.carnivore_timers[pos] >= 10:
                    self.grid[r, c] = EMPTY
                    self.carnivore_timers.pop(pos, None)

# Visual logic
        self.img.set_data(self.grid)
        for r in range(self.size):
            for c in range(self.size):
                self.texts[r][c].set_text(LABELS[self.grid[r, c]])
        
        self.ax.set_title(f'Ecosystem Simulation — Time: {frame + 1}s')
        return [self.img] + [txt for row in self.texts for txt in row]

    def run(self):
        start_r, start_c = random.randrange(self.size), random.randrange(self.size)
        self.grid[start_r, start_c] = GRASS
        
        self.anim = FuncAnimation(self.fig, self.update, interval=1000, blit=False, cache_frame_data=False)
        plt.show()

def update(self, frame):
        # 1. Logic for Grass spreading (Rule 2)
        grass_coords = list(zip(*np.where(self.grid == GRASS)))
        for r, c in grass_coords:
            empty_adj = [n for n in self.get_neighbors(r, c) if self.grid[n] == EMPTY]
            if empty_adj:
                nr, nc = random.choice(empty_adj)
                self.grid[nr, nc] = GRASS

        # --- Rule 3: 3x3 block of Grass -> Center becomes Herbivore ---
        h_centers = []
        for r in range(1, self.size - 1):
            for c in range(1, self.size - 1):
                if np.all(self.grid[r - 1 : r + 2, c - 1 : c + 2] == GRASS):
                    h_centers.append((r, c))

        for r, c in h_centers:
            if np.all(self.grid[r - 1 : r + 2, c - 1 : c + 2] == GRASS):
                self.grid[r, c] = HERBIVORE

#Herbivore spawns another Herbivore logic
        existing_herbivores = list(zip(*np.where(self.grid == HERBIVORE))) # FIXED
        for r, c in existing_herbivores:
            valid_adj = [
                (nr, nc)
                for nr, nc in self.get_neighbors(r, c, include_diagonals=False)
                if self.grid[nr, nc] in (EMPTY, GRASS)
            ]
            if valid_adj:
                nr, nc = random.choice(valid_adj)
                self.grid[nr, nc] = HERBIVORE

#3x3 block of Herbivores become Carnivore
        c_centers = []
        for r in range(1, self.size - 1):
            for c in range(1, self.size - 1):
                if np.all(self.grid[r - 1 : r + 2, c - 1 : c + 2] == HERBIVORE):
                    c_centers.append((r, c))

        for r, c in c_centers:
            if np.all(self.grid[r - 1 : r + 2, c - 1 : c + 2] == HERBIVORE):
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        if dr == 0 and dc == 0:
                            self.grid[r, c] = CARNIVORE
                            self.carnivore_timers[(r, c)] = 0
                        elif abs(dr) + abs(dc) == 1:  # Edge-adjacent
                            self.grid[r + dr, c + dc] = EMPTY
                        else:  # Diagonally-adjacent
                            self.grid[r + dr, c + dc] = GRASS

#Carnivore starves 
        current_carnivores = list(zip(*np.where(self.grid == CARNIVORE)))
        for pos in current_carnivores:
            r, c = pos
            neighbors = self.get_neighbors(r, c, include_diagonals=True)
            has_herbivore_nearby = any(self.grid[n] == HERBIVORE for n in neighbors)

            if has_herbivore_nearby:
                self.carnivore_timers[pos] = 0
            else:
                self.carnivore_timers[pos] = self.carnivore_timers.get(pos, 0) + 1
                if self.carnivore_timers[pos] >= 10:
                    self.grid[r, c] = EMPTY
                    if pos in self.carnivore_timers: del self.carnivore_timers[pos]

# Visuals updated
        self.img.set_data(self.grid)
        for r in range(self.size):
            for c in range(self.size):
                self.texts[r][c].set_text(LABELS[self.grid[r, c]])
        
        self.ax.set_title(f'Ecosystem Simulation — Time: {frame + 1}s')
        return [self.img] + [txt for row in self.texts for txt in row]

if __name__ == '__main__':
    sim = EcosystemSim(20)
    sim.run()