#experimenting with chart

import matplotlib.pyplot as plt
import numpy as np

def generate_grid_plot(size):
    grid = np.zeros((size, size))
    
    # Set up the figure
    fig, ax = plt.subplots(figsize=(9, 9))
    
    ax.imshow(grid, cmap='gray_r')

    ax.axis('off')

    for i in range(size + 1):
        ax.axhline(i - 0.5, color='black', linewidth=0.5)
        ax.axvline(i - 0.5, color='black', linewidth=0.5)
    
    plt.show()

if __name__ == "__main__":
    generate_grid_plot(20)
