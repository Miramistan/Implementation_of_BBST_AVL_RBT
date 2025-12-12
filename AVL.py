from typing import Optional, Any

from BBST import BBST
from Node import Node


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
