from typing import Optional, Any

from BBST import BBST
from Node import Node, Color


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

        return self.get_height(node)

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

