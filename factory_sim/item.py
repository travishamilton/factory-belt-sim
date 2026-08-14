from typing import List

class Item:
    """Represents an item occupying M contiguous dots on a belt."""
    def __init__(self, item_id: int, length: int):
        self.item_id = item_id
        self.length = length
        self.slot_indices: List[int] = []

    @property
    def head_idx(self) -> int:
        return self.slot_indices[-1] if self.slot_indices else -1

    @property
    def tail_idx(self) -> int:
        return self.slot_indices[0] if self.slot_indices else -1