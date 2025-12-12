from typing import Optional, Any
from enum import Enum
from queue import Queue

from main import get_height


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


class BBST:
    
    def __init__(self):
        self.root = None

    def insert(self, key: Any) -> None:
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node: Optional[Node], key: Any) -> Node:
        if node is None:
            return Node(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        else:
            return node

        node.height = 1 + max(self.get_height(node.left),
                               self.get_height(node.right))

        return node

    def delete(self, key: Any) -> None:
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node: Optional[Node], key: Any) -> Optional[Node]:

        if node is None:
            return None

        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            if node.left is None and node.right is None:
                return None

            if node.left is None:
                return node.right
            if node.right is None:
                return node.left


            min_larger_node = self._find_min(node.right)
            node.key = min_larger_node.key
            node.right = self._delete_recursive(node.right, min_larger_node.key)

        if node is None:
            return None

        node.height = 1 + max(self.get_height(node.left),
                              self.get_height(node.right))

        return node

    def search(self, key: Any) -> Optional[Node]:
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node: Optional[Node], key: Any) -> Optional[Node]:
        if node is None:
            return None

        if key == node.key:
            return node
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def _find_min(self, node: Node) -> Node:
        current = node
        while current.left:
            current = current.left
        return current

    def max(self):
        node = self.root

        while node.right is not None:
            node = node.right

        return node

    def min(self):
        node = self.root

        while node.left is not None:
            node = node.left

        return node

    def breadth_traversal(self):
        queue_nodes = Queue()
        queue_nodes.put(self.root)
        result = []

        while not queue_nodes.empty():

            node = queue_nodes.get()

            if node is None:
                continue

            queue_nodes.put(node.left)
            queue_nodes.put(node.right)

            if node.key is not None:
                result.append(node.key)

        return result

    def depth_traversal(self):
        queue_nodes = [self.root]
        result = []
        i = 0

        while i < len(queue_nodes):

            if queue_nodes[i].left is not None:
                queue_nodes.append(queue_nodes[i].left)

            if queue_nodes[i].right is not None:
                queue_nodes.append(queue_nodes[i].right)

            i += 1

        for i in range(len(queue_nodes)):
            if queue_nodes[i].key is not None:
                result.append(queue_nodes[i].key)

        return result

    def straight_traversal(self, node):

        result = []

        if node is None:
            return []
        else:
            lefts = self.straight_traversal(node.left)
            rights = self.straight_traversal(node.right)

        if node.key is not None:
            result.append(node.key)
        result.extend(lefts)
        result.extend(rights)

        return result

    def centre_traversal(self, node):

        result = []

        if node is None:
            return []
        else:
            lefts = self.centre_traversal(node.left)
            rights = self.centre_traversal(node.right)

        result.extend(lefts)
        if node.key is not None:
            result.append(node.key)
        result.extend(rights)

        return result

    def reversed_traversal(self, node):

        result = []

        if node is None:
            return []
        else:
            lefts = self.reversed_traversal(node.left)
            rights = self.reversed_traversal(node.right)

        result.extend(lefts)
        result.extend(rights)
        if node.key is not None:
            result.append(node.key)

        return result

    def get_height(self, node: Optional[Node]) -> int:
        if node is None:
            return 0
        return node.height

    def print_tree(self, node: Optional[Node] = None, indent: str = "", is_last: bool = True) -> None:
        """Красиво вывести структуру дерева"""
        if node is None:
            node = self.root

        if node is None:
            print("Дерево пусто")
            return

        print(indent, end="")
        if is_last:
            print("└── ", end="")
            indent += "    "
        else:
            print("├── ", end="")
            indent += "│   "

        print(f"{node.key}", end="")

        if hasattr(node, 'color') and node.color:
            try:
                color_str = node.color.value if isinstance(node.color, Color) else str(node.color)
                print(f" ({color_str})", end="")
            except:
                pass
        if hasattr(node, 'height'):
            print(f" [h={node.height}]", end="")
        print()

        if node.left or node.right:
            if node.left:
                self.print_tree(node.left, indent, node.right is None)

            if node.right:
                self.print_tree(node.right, indent, True)

class AVLTree(BBST):

    def search(self, key: Any) -> Optional[Node]:
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node: Optional[Node], key: Any) -> Optional[Node]:
        if node is None:
            return None

        if key == node.key:
            return node
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def insert(self, key: Any) -> None:
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node: Optional[Node], key: Any) -> Node:

        if node is None:
            return Node(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        else:
            return node

        node.height = 1 + max(self.get_height(node.left),
                               self.get_height(node.right))

        balance = self._get_balance(node)

        # Left Left Case
        if balance > 1 and key < node.left.key:
            return self._rotate_right(node)

        # Right Right Case
        if balance < -1 and key > node.right.key:
            return self._rotate_left(node)

        # Left Right Case
        if balance > 1 and key > node.left.key:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        # Right Left Case
        if balance < -1 and key < node.right.key:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def delete(self, key: Any) -> None:
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node: Optional[Node], key: Any) -> Optional[Node]:

        if node is None:
            return None

        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            if node.left is None and node.right is None:
                return None

            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            min_larger_node = self._find_min(node.right)
            node.key = min_larger_node.key
            node.right = self._delete_recursive(node.right, min_larger_node.key)

        if node is None:
            return None

        node.height = 1 + max(self.get_height(node.left),
                               self.get_height(node.right))

        balance = self._get_balance(node)

        # Left Left Case
        if balance > 1 and self._get_balance(node.left) >= 0:
            return self._rotate_right(node)

        # Left Right Case
        if balance > 1 and self._get_balance(node.left) < 0:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        # Right Right Case
        if balance < -1 and self._get_balance(node.right) <= 0:
            return self._rotate_left(node)

        # Right Left Case
        if balance < -1 and self._get_balance(node.right) > 0:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def _find_min(self, node: Node) -> Node:
        current = node
        while current.left:
            current = current.left
        return current

    def _get_balance(self, node: Optional[Node]) -> int:
        if node is None:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def _rotate_left(self, node: Node) -> Node:
        upper_node = node.right
        lower_node = upper_node.left

        upper_node.left = node
        node.right = lower_node

        node.height = 1 + max(self.get_height(node.left),
                              self.get_height(node.right))
        upper_node.height = 1 + max(self.get_height(upper_node.left),
                                    self.get_height(upper_node.right))

        return upper_node

    def _rotate_right(self, node: Node) -> Node:
        upper_node = node.left
        lower_node = upper_node.right

        upper_node.right = node
        node.left = lower_node

        node.height = 1 + max(self.get_height(node.left),
                              self.get_height(node.right))
        upper_node.height = 1 + max(self.get_height(upper_node.left),
                                    self.get_height(upper_node.right))

        return upper_node

class RBTree(BBST):

    def __init__(self):
        super().__init__()
        self.NIL = Node(None)
        self.NIL.color = Color.BLACK
        self.root = self.NIL

    def search(self, key: Any) -> Optional[Node]:
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node: Optional[Node], key: Any) -> Optional[Node]:
        if node is None or node is self.NIL or node.key is None:
            return None

        if key == node.key:
            return node
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def get_height(self, node: Optional[Node]) -> int:
        if node is None or node is self.NIL:
            return 0
        return node.height

    def _update_height(self, node: Node):

        while node is not None and node is not self.NIL:
            node.height = 1 + max(self.get_height(node.left),
                                  self.get_height(node.right))
            node = node.parent

        return get_height(node)

    def insert(self, key: Any) -> None:
        new_node = Node(key)
        new_node.left = self.NIL
        new_node.right = self.NIL
        new_node.color = Color.RED

        if self.root is self.NIL:
            self.root = new_node
            new_node.color = Color.BLACK
            return

        parent = None
        current = self.root

        while current is not self.NIL:
            parent = current
            if new_node.key < current.key:
                current = current.left
            elif new_node.key > current.key:
                current = current.right
            else:
                return

        new_node.parent = parent
        if new_node.key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node

        self._fix_insert(new_node)

        self._update_height(new_node)

    def _fix_insert(self, node: Node) -> None:
        while node.parent and node.parent.color == Color.RED:
            if node.parent == node.parent.parent.left:
                uncle = node.parent.parent.right

                if uncle and uncle is not self.NIL and uncle.color == Color.RED:
                    # Случай 1: Дядя красный
                    node.parent.color = Color.BLACK
                    uncle.color = Color.BLACK
                    node.parent.parent.color = Color.RED
                    node = node.parent.parent
                else:
                    # Случай 2-3: Дядя черный
                    if node is node.parent.right:
                        node = node.parent
                        self._rotate_left(node)

                    node.parent.color = Color.BLACK
                    if node.parent.parent:
                        node.parent.parent.color = Color.RED
                        self._rotate_right(node.parent.parent)

            # Зеркальные случаи
            else:
                uncle = node.parent.parent.left

                if uncle and uncle is not self.NIL and uncle.color == Color.RED:
                    node.parent.color = Color.BLACK
                    uncle.color = Color.BLACK
                    node.parent.parent.color = Color.RED
                    node = node.parent.parent
                else:
                    if node is node.parent.left:
                        node = node.parent
                        self._rotate_right(node)

                    node.parent.color = Color.BLACK
                    if node.parent.parent:
                        node.parent.parent.color = Color.RED
                        self._rotate_left(node.parent.parent)

        self.root.color = Color.BLACK

    def delete(self, key: Any) -> None:
        node = self._search_recursive(self.root, key)
        if node and node is not self.NIL:
            self._delete_node(node)
    
    def _delete_node(self, node: Node) -> None:
        if node.left is self.NIL:
            self._transplant(node, node.right)
        elif node.right is self.NIL:
            self._transplant(node, node.left)
        else:
            successor = self._find_min_node(node.right)
            if successor.parent is node:
                self._transplant(node, successor)
                successor.left = node.left
                successor.left.parent = successor
            else:
                self._transplant(successor, successor.right)
                successor.right = node.right
                successor.right.parent = successor
                self._transplant(node, successor)
                successor.left = node.left
                successor.left.parent = successor
    
    def _transplant(self, u: Node, v: Node) -> None:
        if u.parent is None:
            self.root = v
        elif u is u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        
        if v is not self.NIL:
            v.parent = u.parent
    
    def _find_min_node(self, node: Node) -> Node:
        while node.left is not self.NIL:
            node = node.left
        return node
    
    def _rotate_left(self, node: Node) -> None:
        right_child = node.right
        node.right = right_child.left
        
        if right_child.left is not self.NIL:
            right_child.left.parent = node
        
        right_child.parent = node.parent
        
        if node.parent is None:
            self.root = right_child
        elif node is node.parent.left:
            node.parent.left = right_child
        else:
            node.parent.right = right_child
        
        right_child.left = node
        node.parent = right_child

        node.height = 1 + max(self.get_height(node.left),
                              self.get_height(node.right))
        right_child.height = 1 + max(self.get_height(right_child.left),
                                     self.get_height(right_child.right))

        self._update_height(right_child.parent)
    
    def _rotate_right(self, node: Node) -> None:
        left_child = node.left
        node.left = left_child.right
        
        if left_child.right is not self.NIL:
            left_child.right.parent = node
        
        left_child.parent = node.parent
        
        if node.parent is None:
            self.root = left_child
        elif node is node.parent.right:
            node.parent.right = left_child
        else:
            node.parent.left = left_child
        
        left_child.right = node
        node.parent = left_child

        node.height = 1 + max(self.get_height(node.left),
                              self.get_height(node.right))
        left_child.height = 1 + max(self.get_height(left_child.left),
                                    self.get_height(left_child.right))

        self._update_height(left_child.parent)
