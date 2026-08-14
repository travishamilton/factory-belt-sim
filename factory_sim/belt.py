from typing import List, Tuple, Optional
from .item import Item

class Belt:
    """
    Represents a 1D conveyor belt traversing a 2D path.
    """
    def __init__(self, belt_id: int, path: List[Tuple[int, int]], speed: int):
        self.belt_id = belt_id
        self.path = path
        self.length = len(path)
        self.speed = speed
        
        self.slots: List[Optional[Item]] = [None] * self.length
        self.items: List[Item] = []

    def can_spawn(self, item_length: int) -> bool:
        if self.length < item_length:
            return False
        return all(self.slots[i] is None for i in range(item_length))

    def spawn_item(self, item: Item) -> bool:
        if not self.can_spawn(item.length):
            return False
        
        item.slot_indices = list(range(item.length))
        for idx in item.slot_indices:
            self.slots[idx] = item
        self.items.append(item)
        return True

    def sub_step(self):
        sorted_items = sorted(self.items, key=lambda it: it.head_idx, reverse=True)
        items_to_remove = []

        for item in sorted_items:
            target_idx = item.head_idx + 1

            if target_idx < self.length:
                if self.slots[target_idx] is None:
                    tail_idx = item.slot_indices.pop(0)
                    self.slots[tail_idx] = None
                    
                    item.slot_indices.append(target_idx)
                    self.slots[target_idx] = item
            else:
                tail_idx = item.slot_indices.pop(0)
                self.slots[tail_idx] = None
                
                if len(item.slot_indices) == 0:
                    items_to_remove.append(item)

        for it in items_to_remove:
            self.items.remove(it)

    def step(self):
        for _ in range(self.speed):
            self.sub_step()