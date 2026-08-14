import numpy as np
from typing import List, Tuple, Optional, Dict
from .belt import Belt
from .item import Item

class FactorySimulation:
    """Manages the 2D grid, belts, item generation, and global stepping."""
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.belts: List[Belt] = []
        self.next_item_id = 1

    def add_belt(self, path: List[Tuple[int, int]], speed: int) -> Belt:
        belt_id = len(self.belts) + 1
        belt = Belt(belt_id, path, speed)
        self.belts.append(belt)
        return belt

    def step(self, spawn_rules: Optional[Dict[Belt, int]] = None):
        if spawn_rules:
            for belt, item_len in spawn_rules.items():
                if belt.can_spawn(item_len):
                    item = Item(self.next_item_id, item_len)
                    self.next_item_id += 1
                    belt.spawn_item(item)

        for belt in self.belts:
            belt.step()

    def get_grid_state(self) -> np.ndarray:
        grid = np.zeros((self.height, self.width), dtype=int)
        
        for belt in self.belts:
            for (x, y) in belt.path:
                grid[y, x] = 1

        for belt in self.belts:
            for item in belt.items:
                color_val = 2 + (item.item_id % 8)
                for slot_idx in item.slot_indices:
                    x, y = belt.path[slot_idx]
                    grid[y, x] = color_val

        return grid