from typing import Any
from enum import Enum

class Color(Enum):
    RED = "RED"
    BLACK = "BLACK"

class Node:

    def __init__(self, key: Any):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None
        self.height = 1
        self.color = Color.RED

    def __repr__(self):
        return f"Node({self.key})"

    def __str__(self):
        return str(self.key)
