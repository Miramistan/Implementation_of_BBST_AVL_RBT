from typing import Optional, Any
from queue import Queue

from Node import Node, Color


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
