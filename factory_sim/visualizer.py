import numpy as np
import matplotlib.pyplot as plt
from matplotlib import colors
import matplotlib.animation as animation

def animate_simulation(frames: list, width: int, height: int, item_length: int, interval: int = 200):
    fig, ax = plt.subplots(figsize=(10, 6))
    
    cmap = colors.ListedColormap([
        '#1e1e1e', '#4a4a5a', '#e74c3c', '#3498db', 
        '#2ecc71', '#f39c12', '#9b59b6', '#1abc9c', '#e67e22', '#e84393'
    ])
    norm = colors.BoundaryNorm(boundaries=list(range(11)), ncolors=10)

    im = ax.imshow(frames[0], cmap=cmap, norm=norm, origin='upper')
    
    ax.set_xticks(np.arange(-0.5, width, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, height, 1), minor=True)
    ax.grid(which='minor', color='#2b2b2b', linestyle='-', linewidth=1)
    ax.tick_params(which='both', size=0, labelsize=8)
    ax.set_title(f"Factory Belt Sim (Item Length M={item_length})", fontsize=12, pad=10)

    def update(frame_idx):
        im.set_array(frames[frame_idx])
        ax.set_xlabel(f"Step: {frame_idx + 1}/{len(frames)}", fontsize=10)
        return [im]

    anim = animation.FuncAnimation(fig, update, frames=len(frames), interval=interval, blit=True)
    plt.show()
    return anim