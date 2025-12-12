"""
Реализация сбалансированных бинарных деревьев поиска на Python

Классы:
- Node: Базовый класс для узла дерева
- BBST: Базовый класс для сбалансированного дерева
- AVLTree: AVL дерево (наследует BBST)
- RBTree: Red-Black дерево (наследует BBST)

Автор: Python 3.x
"""

from typing import Optional, Any
from enum import Enum
from queue import Queue

from main import get_height


class Color(Enum):
    RED = "RED"
    BLACK = "BLACK"


# ============================================================================
# КЛАСС NODE
# ============================================================================

class Node:
    
    def __init__(self, value: Any):
        self.value = value
        self.left = None
        self.right = None
        self.parent = None
        self.height = 1
        self.color = Color.RED
    
    def __repr__(self):
        return f"Node({self.value})"
    
    def __str__(self):
        return str(self.value)


# ============================================================================
# БАЗОВЫЙ КЛАСС BBST
# ============================================================================

class BBST:
    
    def __init__(self):
        self.root = None

    def insert(self, value: Any) -> None:
        self.root = self._insert_recursive(self.root, value)

    def _insert_recursive(self, node: Optional[Node], value: Any) -> Node:
        if node is None:
            return Node(value)

        if value < node.value:
            node.left = self._insert_recursive(node.left, value)
        elif value > node.value:
            node.right = self._insert_recursive(node.right, value)
        else:
            return node

        node.height = 1 + max(self.get_height(node.left),
                               self.get_height(node.right))

        return node

    def delete(self, value: Any) -> None:
        self.root = self._delete_recursive(self.root, value)

    def _delete_recursive(self, node: Optional[Node], value: Any) -> Optional[Node]:

        if node is None:
            return None

        if value < node.value:
            node.left = self._delete_recursive(node.left, value)
        elif value > node.value:
            node.right = self._delete_recursive(node.right, value)
        else:
            if node.left is None and node.right is None:
                return None

            if node.left is None:
                return node.right
            if node.right is None:
                return node.left


            min_larger_node = self._find_min(node.right)
            node.value = min_larger_node.value
            node.right = self._delete_recursive(node.right, min_larger_node.value)

        if node is None:
            return None

        # Шаг 2: Обновляем высоту текущего узла
        node.height = 1 + max(self.get_height(node.left),
                              self.get_height(node.right))

        return node

    def search(self, value: Any) -> Optional[Node]:
        return self._search_recursive(self.root, value)

    def _search_recursive(self, node: Optional[Node], value: Any) -> Optional[Node]:
        if node is None:
            return None

        if value == node.value:
            return node
        elif value < node.value:
            return self._search_recursive(node.left, value)
        else:
            return self._search_recursive(node.right, value)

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

            if node.value is not None:
                result.append(node.value)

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
            if queue_nodes[i].value is not None:
                result.append(queue_nodes[i].value)

        return result

    def straight_traversal(self, node):

        result = []

        if node is None:
            return []
        else:
            lefts = self.straight_traversal(node.left)
            rights = self.straight_traversal(node.right)

        if node.value is not None:
            result.append(node.value)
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
        if node.value is not None:
            result.append(node.value)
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
        if node.value is not None:
            result.append(node.value)

        return result

    def get_height(self, node: Optional[Node]) -> int:
        """Получить высоту узла"""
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

        print(f"{node.value}", end="")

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


# ============================================================================
# AVL ДЕРЕВО
# ============================================================================

class AVLTree(BBST):
    """
    AVL дерево - самобалансирующееся бинарное дерево поиска

    Свойства:
    - Высота левого и правого поддеревьев любого узла отличаются не более чем на 1
    - Все операции (вставка, удаление, поиск) выполняются за O(log n)
    - Гарантирует высоту O(log n) для n узлов

    Примеры:
        tree = AVLTree()
        for val in [50, 25, 75, 10, 30]:
            tree.insert(val)

        print(tree.inorder())  # [10, 25, 30, 50, 75]
        tree.delete(25)
    """

    def search(self, value: Any) -> Optional[Node]:
        """Найти узел с заданным значением за O(log n)"""
        return self._search_recursive(self.root, value)

    def _search_recursive(self, node: Optional[Node], value: Any) -> Optional[Node]:
        """Рекурсивный поиск узла"""
        if node is None:
            return None

        if value == node.value:
            return node
        elif value < node.value:
            return self._search_recursive(node.left, value)
        else:
            return self._search_recursive(node.right, value)

    def insert(self, value: Any) -> None:
        """Вставить значение в AVL дерево за O(log n)"""
        self.root = self._insert_recursive(self.root, value)

    def _insert_recursive(self, node: Optional[Node], value: Any) -> Node:
        """Рекурсивная вставка с балансировкой"""

        # Шаг 1: Обычная вставка BST
        if node is None:
            return Node(value)

        if value < node.value:
            node.left = self._insert_recursive(node.left, value)
        elif value > node.value:
            node.right = self._insert_recursive(node.right, value)
        else:
            # Дубликат - игнорируем
            return node

        # Шаг 2: Обновляем высоту текущего узла
        node.height = 1 + max(self.get_height(node.left),
                               self.get_height(node.right))

        # Шаг 3: Получаем баланс-фактор
        balance = self._get_balance(node)

        # Шаг 4: Балансируем если необходимо (4 случая)

        # Left Left Case
        if balance > 1 and value < node.left.value:
            return self._rotate_right(node)

        # Right Right Case
        if balance < -1 and value > node.right.value:
            return self._rotate_left(node)

        # Left Right Case
        if balance > 1 and value > node.left.value:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        # Right Left Case
        if balance < -1 and value < node.right.value:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def delete(self, value: Any) -> None:
        """Удалить значение из AVL дерева за O(log n)"""
        self.root = self._delete_recursive(self.root, value)

    def _delete_recursive(self, node: Optional[Node], value: Any) -> Optional[Node]:
        """Рекурсивное удаление с балансировкой"""

        if node is None:
            return None

        # Шаг 1: Выполнить обычное удаление BST
        if value < node.value:
            node.left = self._delete_recursive(node.left, value)
        elif value > node.value:
            node.right = self._delete_recursive(node.right, value)
        else:
            # Узел найден
            # Случай 1: Узел без детей
            if node.left is None and node.right is None:
                return None

            # Случай 2: Узел с одним ребенком
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            # Случай 3: Узел с двумя детьми
            # Найти минимальный узел в правом поддереве
            min_larger_node = self._find_min(node.right)
            node.value = min_larger_node.value
            node.right = self._delete_recursive(node.right, min_larger_node.value)

        if node is None:
            return None

        # Шаг 2: Обновляем высоту текущего узла
        node.height = 1 + max(self.get_height(node.left),
                               self.get_height(node.right))

        # Шаг 3: Получаем баланс-фактор
        balance = self._get_balance(node)

        # Шаг 4: Балансируем если необходимо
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
        """Найти узел с минимальным значением"""
        current = node
        while current.left:
            current = current.left
        return current

    def _get_balance(self, node: Optional[Node]) -> int:
        """Получить баланс-фактор узла"""
        if node is None:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def _rotate_left(self, z: Node) -> Node:
        """Левый поворот: z.right становится новым корнем"""
        y = z.right
        T2 = y.left

        # Выполняем поворот
        y.left = z
        z.right = T2

        # Обновляем высоты
        z.height = 1 + max(self.get_height(z.left),
                           self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left),
                           self.get_height(y.right))

        return y

    def _rotate_right(self, z: Node) -> Node:
        """Правый поворот: z.left становится новым корнем"""
        y = z.left
        T3 = y.right

        # Выполняем поворот
        y.right = z
        z.left = T3

        # Обновляем высоты
        z.height = 1 + max(self.get_height(z.left),
                           self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left),
                           self.get_height(y.right))

        return y


# ============================================================================
# RED-BLACK ДЕРЕВО
# ============================================================================

class RBTree(BBST):
    """
    Red-Black дерево - самобалансирующееся бинарное дерево поиска

    Свойства:
    1. Каждый узел окрашен либо в красный, либо в черный цвет
    2. Корень всегда черный
    3. Все листья (NIL) черные
    4. Если узел красный, оба его потомка черные (нет двух красных подряд)
    5. Все пути от узла до его листьев содержат одинаковое число черных узлов

    Все операции выполняются за O(log n)
    Менее строгая балансировка чем AVL, но лучше для вставки/удаления

    Примеры:
        tree = RBTree()
        for val in [50, 25, 75, 10, 30]:
            tree.insert(val)

        print(tree.inorder())  # [10, 25, 30, 50, 75]
    """

    def __init__(self):
        super().__init__()
        self.NIL = Node(None)
        self.NIL.color = Color.BLACK
        self.root = self.NIL

    def search(self, value: Any) -> Optional[Node]:
        """Найти узел с заданным значением"""
        return self._search_recursive(self.root, value)

    def _search_recursive(self, node: Optional[Node], value: Any) -> Optional[Node]:
        """Рекурсивный поиск узла"""
        if node is None or node is self.NIL or node.value is None:
            return None

        if value == node.value:
            return node
        elif value < node.value:
            return self._search_recursive(node.left, value)
        else:
            return self._search_recursive(node.right, value)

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

    def insert(self, value: Any) -> None:
        """Вставить значение в Red-Black дерево"""
        new_node = Node(value)
        new_node.left = self.NIL
        new_node.right = self.NIL
        new_node.color = Color.RED

        if self.root is self.NIL:
            self.root = new_node
            new_node.color = Color.BLACK
            return

        # Обычная вставка BST
        parent = None
        current = self.root

        while current is not self.NIL:
            parent = current
            if new_node.value < current.value:
                current = current.left
            elif new_node.value > current.value:
                current = current.right
            else:
                return  # Дубликат

        new_node.parent = parent
        if new_node.value < parent.value:
            parent.left = new_node
        else:
            parent.right = new_node

        # Исправить нарушения
        self._fix_insert(new_node)

        self._update_height(new_node)

    def _fix_insert(self, node: Node) -> None:
        """Исправить цвета и структуру после вставки"""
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

    def delete(self, value: Any) -> None:
        """Удалить значение из Red-Black дерева"""
        node = self._search_recursive(self.root, value)
        if node and node is not self.NIL:
            self._delete_node(node)
    
    def _delete_node(self, node: Node) -> None:
        """Удалить узел из дерева"""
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
        """Заменить поддерево u на поддерево v"""
        if u.parent is None:
            self.root = v
        elif u is u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        
        if v is not self.NIL:
            v.parent = u.parent
    
    def _find_min_node(self, node: Node) -> Node:
        """Найти узел с минимальным значением"""
        while node.left is not self.NIL:
            node = node.left
        return node
    
    def _rotate_left(self, node: Node) -> None:
        """Левый поворот"""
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
        """Правый поворот"""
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
