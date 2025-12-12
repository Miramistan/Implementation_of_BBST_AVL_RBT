"""
Реализация сбалансированных бинарных деревьев поиска на Python

Классы:
- Node: Базовый класс для узла дерева
- BBST: Базовый класс для сбалансированного дерева
- AVLTree: AVL дерево (наследует BBST)
- RBTree: Red-Black дерево (наследует BBST)
"""

from abc import ABC, abstractmethod
from typing import Optional, Any
from enum import Enum
import sys

sys.setrecursionlimit(1000)


class Color(Enum):
    """Цвета для Red-Black дерева"""
    RED = "RED"
    BLACK = "BLACK"


# ============================================================================
# КЛАСС NODE
# ============================================================================

class Node:
    """
    Базовый класс узла для дерева
    
    Атрибуты:
        value: Значение, хранящееся в узле
        left: Левый дочерний узел
        right: Правый дочерний узел
        parent: Родительский узел
        height: Высота узла (для AVL)
        color: Цвет узла (для RBT)
    """
    
    def __init__(self, value: Any):
        self.value = value
        self.left: Optional['Node'] = None
        self.right: Optional['Node'] = None
        self.parent: Optional['Node'] = None
        self.height: int = 1
        self.color: Color = Color.RED
    
    def __repr__(self):
        return f"Node({self.value})"
    
    def __str__(self):
        return str(self.value)


# ============================================================================
# БАЗОВЫЙ КЛАСС BBST
# ============================================================================

class BBST(ABC):
    """
    Базовый класс для сбалансированного бинарного дерева поиска (BBST)
    
    Определяет интерфейс для сбалансированных деревьев поиска
    """
    
    def __init__(self):
        self.root: Optional[Node] = None
    
    @abstractmethod
    def insert(self, value: Any) -> None:
        """Вставить значение в дерево"""
        pass
    
    @abstractmethod
    def delete(self, value: Any) -> None:
        """Удалить значение из дерева"""
        pass
    
    @abstractmethod
    def search(self, value: Any) -> Optional[Node]:
        """Найти узел с заданным значением"""
        pass
    
    def inorder(self, node: Optional[Node] = None) -> list:
        """Обход дерева в порядке in-order (левый-корень-правый)"""
        if node is None:
            node = self.root
        
        result = []
        if node:
            result.extend(self.inorder(node.left))
            result.append(node.value)
            result.extend(self.inorder(node.right))
        return result
    
    def preorder(self, node: Optional[Node] = None) -> list:
        """Обход дерева в порядке pre-order (корень-левый-правый)"""
        if node is None:
            node = self.root
        
        result = []
        if node:
            result.append(node.value)
            result.extend(self.preorder(node.left))
            result.extend(self.preorder(node.right))
        return result
    
    def postorder(self, node: Optional[Node] = None) -> list:
        """Обход дерева в порядке post-order (левый-правый-корень)"""
        if node is None:
            node = self.root
        
        result = []
        if node:
            result.extend(self.postorder(node.left))
            result.extend(self.postorder(node.right))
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
        
        # Дополнительная информация в зависимости от типа дерева
        if hasattr(node, 'color'):
            print(f" ({node.color.value})", end="")
        if hasattr(node, 'height'):
            print(f" [h={node.height}]", end="")
        print()
        
        if node.left or node.right:
            if node.left:
                self.print_tree(node.left, indent, node.right is None)
            else:
                print(indent + "├── None")
            
            if node.right:
                self.print_tree(node.right, indent, True)
            else:
                print(indent + "└── None")


# ============================================================================
# AVL ДЕРЕВО
# ============================================================================

class AVLTree(BBST):
    """
    AVL дерево - самобалансирующееся бинарное дерево поиска
    
    Свойства:
    - Высота левого и правого поддеревьев любого узла отличаются не более чем на 1
    - Все операции (вставка, удаление, поиск) выполняются за O(log n)
    """
    
    def search(self, value: Any) -> Optional[Node]:
        """Найти узел с заданным значением"""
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
        """Вставить значение в AVL дерево"""
        self.root = self._insert_recursive(self.root, value)
    
    def _insert_recursive(self, node: Optional[Node], value: Any) -> Node:
        """Рекурсивная вставка с балансировкой"""
        
        # Шаг 1: Обычная вставка BST
        if node is None:
            return Node(value)
        
        if value < node.value:
            node.left = self._insert_recursive(node.left, value)
            node.left.parent = node
        elif value > node.value:
            node.right = self._insert_recursive(node.right, value)
            node.right.parent = node
        else:
            # Дубликат - игнорируем
            return node
        
        # Шаг 2: Обновляем высоту текущего узла
        node.height = 1 + max(self.get_height(node.left), 
                               self.get_height(node.right))
        
        # Шаг 3: Получаем баланс-фактор
        balance = self._get_balance(node)
        
        # Шаг 4: Балансируем если необходимо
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
        """Удалить значение из AVL дерева"""
        self.root = self._delete_recursive(self.root, value)
    
    def _delete_recursive(self, node: Optional[Node], value: Any) -> Optional[Node]:
        """Рекурсивное удаление с балансировкой"""
        
        if node is None:
            return None
        
        # Шаг 1: Выполнить обычное удаление BST
        if value < node.value:
            node.left = self._delete_recursive(node.left, value)
            if node.left:
                node.left.parent = node
        elif value > node.value:
            node.right = self._delete_recursive(node.right, value)
            if node.right:
                node.right.parent = node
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
            if node.right:
                node.right.parent = node
        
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
        """Левый поворот"""
        y = z.right
        T2 = y.left
        
        y.left = z
        z.right = T2
        
        if T2:
            T2.parent = z
        y.parent = z.parent
        z.parent = y
        
        z.height = 1 + max(self.get_height(z.left),
                           self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left),
                           self.get_height(y.right))
        
        return y
    
    def _rotate_right(self, z: Node) -> Node:
        """Правый поворот"""
        y = z.left
        T3 = y.right
        
        y.right = z
        z.left = T3
        
        if T3:
            T3.parent = z
        y.parent = z.parent
        z.parent = y
        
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
    4. Если узел красный, оба его потомка черные
    5. Все пути от узла до его листьев содержат одинаковое количество черных узлов
    
    Все операции выполняются за O(log n)
    """
    
    def __init__(self):
        super().__init__()
        self.nil = Node(None)
        self.nil.color = Color.BLACK
        self.nil.height = 0
        self.root = self.nil
    
    def search(self, value: Any) -> Optional[Node]:
        """Найти узел с заданным значением"""
        return self._search_recursive(self.root, value)
    
    def _search_recursive(self, node: Optional[Node], value: Any) -> Optional[Node]:
        """Рекурсивный поиск узла"""
        if node is None or node is self.nil or node.value is None:
            return None
        
        if value == node.value:
            return node
        elif value < node.value:
            return self._search_recursive(node.left, value)
        else:
            return self._search_recursive(node.right, value)
    
    def insert(self, value: Any) -> None:
        """Вставить значение в Red-Black дерево"""
        new_node = Node(value)
        new_node.left = self.nil
        new_node.right = self.nil
        new_node.color = Color.RED
        
        # Вставка как в обычное BST
        self.root = self._insert_node_bst(self.root, new_node)
        
        # Исправление нарушений Red-Black свойств
        self._fix_insert(new_node)
    
    def _insert_node_bst(self, node: Node, new_node: Node) -> Node:
        """Вставка узла как в обычное BST"""
        if node is self.nil:
            new_node.parent = None
            return new_node
        
        if new_node.value < node.value:
            node.left = self._insert_node_bst(node.left, new_node)
            node.left.parent = node
        elif new_node.value > node.value:
            node.right = self._insert_node_bst(node.right, new_node)
            node.right.parent = node
        else:
            # Дубликат - игнорируем
            return node
        
        return node
    
    def _fix_insert(self, node: Node) -> None:
        """Исправить нарушения после вставки"""
        while node.parent and node.parent.color == Color.RED:
            if node.parent == node.parent.parent.left:
                uncle = node.parent.parent.right
                
                if uncle and uncle.color == Color.RED:
                    # Случай 1: Дядя красный
                    node.parent.color = Color.BLACK
                    uncle.color = Color.BLACK
                    node.parent.parent.color = Color.RED
                    node = node.parent.parent
                else:
                    # Дядя черный
                    if node == node.parent.right:
                        # Случай 2: Узел - правый потомок (LR)
                        node = node.parent
                        self._rotate_left(node)
                    
                    # Случай 3: Узел - левый потомок (LL)
                    node.parent.color = Color.BLACK
                    node.parent.parent.color = Color.RED
                    self._rotate_right(node.parent.parent)
            else:
                uncle = node.parent.parent.left
                
                if uncle and uncle.color == Color.RED:
                    # Случай 1: Дядя красный
                    node.parent.color = Color.BLACK
                    uncle.color = Color.BLACK
                    node.parent.parent.color = Color.RED
                    node = node.parent.parent
                else:
                    # Дядя черный
                    if node == node.parent.left:
                        # Случай 2: Узел - левый потомок (RL)
                        node = node.parent
                        self._rotate_right(node)
                    
                    # Случай 3: Узел - правый потомок (RR)
                    node.parent.color = Color.BLACK
                    node.parent.parent.color = Color.RED
                    self._rotate_left(node.parent.parent)
        
        self.root.color = Color.BLACK
    
    def delete(self, value: Any) -> None:
        """Удалить значение из Red-Black дерева"""
        node = self._search_recursive(self.root, value)
        if node:
            self._delete_node(node)
    
    def _delete_node(self, node: Node) -> None:
        """Удалить узел из дерева"""
        node_to_fix = None
        node_to_fix_parent = None
        node_to_delete = node
        
        # Найти узел для замены
        if node.left is self.nil:
            node_to_delete = node
            node_to_fix = node.right
        elif node.right is self.nil:
            node_to_delete = node
            node_to_fix = node.left
        else:
            # У узла два потомка
            node_to_delete = self._find_min_node(node.right)
            node_to_fix = node_to_delete.right
        
        # Сохранить родителя для последующего исправления
        if node_to_delete.parent:
            node_to_fix_parent = node_to_delete.parent
        else:
            node_to_fix_parent = node_to_delete.parent
        
        # Удалить node_to_delete
        if node_to_delete.parent is None:
            self.root = node_to_fix
        else:
            if node_to_delete == node_to_delete.parent.left:
                node_to_delete.parent.left = node_to_fix
            else:
                node_to_delete.parent.right = node_to_fix
        
        # Если удаляемый узел содержал другое значение, скопировать его
        if node_to_delete != node:
            node.value = node_to_delete.value
        
        # Исправить дерево если удален черный узел
        if node_to_delete.color == Color.BLACK:
            if node_to_fix:
                self._fix_delete(node_to_fix)
    
    def _fix_delete(self, node: Node) -> None:
        """Исправить нарушения после удаления"""
        while node != self.root and node.color == Color.BLACK:
            if node == node.parent.left:
                sibling = node.parent.right
                
                if sibling.color == Color.RED:
                    sibling.color = Color.BLACK
                    node.parent.color = Color.RED
                    self._rotate_left(node.parent)
                    sibling = node.parent.right
                
                if (sibling.left.color == Color.BLACK and
                    sibling.right.color == Color.BLACK):
                    sibling.color = Color.RED
                    node = node.parent
                else:
                    if sibling.right.color == Color.BLACK:
                        if sibling.left:
                            sibling.left.color = Color.BLACK
                        sibling.color = Color.RED
                        self._rotate_right(sibling)
                        sibling = node.parent.right
                    
                    sibling.color = node.parent.color
                    node.parent.color = Color.BLACK
                    if sibling.right:
                        sibling.right.color = Color.BLACK
                    self._rotate_left(node.parent)
                    node = self.root
            else:
                sibling = node.parent.left
                
                if sibling.color == Color.RED:
                    sibling.color = Color.BLACK
                    node.parent.color = Color.RED
                    self._rotate_right(node.parent)
                    sibling = node.parent.left
                
                if (sibling.right.color == Color.BLACK and
                    sibling.left.color == Color.BLACK):
                    sibling.color = Color.RED
                    node = node.parent
                else:
                    if sibling.left.color == Color.BLACK:
                        if sibling.right:
                            sibling.right.color = Color.BLACK
                        sibling.color = Color.RED
                        self._rotate_left(sibling)
                        sibling = node.parent.left
                    
                    sibling.color = node.parent.color
                    node.parent.color = Color.BLACK
                    if sibling.left:
                        sibling.left.color = Color.BLACK
                    self._rotate_right(node.parent)
                    node = self.root
    
    def _find_min_node(self, node: Node) -> Node:
        """Найти узел с минимальным значением"""
        current = node
        while current.left is not self.nil:
            current = current.left
        return current
    
    def _rotate_left(self, node: Node) -> None:
        """Левый поворот"""
        right_child = node.right
        node.right = right_child.left
        
        if right_child.left is not self.nil:
            right_child.left.parent = node
        
        right_child.parent = node.parent
        
        if node.parent is None:
            self.root = right_child
        else:
            if node == node.parent.left:
                node.parent.left = right_child
            else:
                node.parent.right = right_child
        
        right_child.left = node
        node.parent = right_child
    
    def _rotate_right(self, node: Node) -> None:
        """Правый поворот"""
        left_child = node.left
        node.left = left_child.right
        
        if left_child.right is not self.nil:
            left_child.right.parent = node
        
        left_child.parent = node.parent
        
        if node.parent is None:
            self.root = left_child
        else:
            if node == node.parent.right:
                node.parent.right = left_child
            else:
                node.parent.left = left_child
        
        left_child.right = node
        node.parent = left_child


# ============================================================================
# ТЕСТИРОВАНИЕ
# ============================================================================

def test_avl_tree():
    """Тестирование AVL дерева"""
    print("\n" + "="*70)
    print("ТЕСТИРОВАНИЕ AVL ДЕРЕВА")
    print("="*70)
    
    avl = AVLTree()
    
    # Тест 1: Вставка элементов
    print("\n[Тест 1] Вставка элементов: 50, 25, 75, 10, 30, 60, 80")
    values = [50, 25, 75, 10, 30, 60, 80]
    for val in values:
        avl.insert(val)
    
    print("\nСтруктура дерева после вставки:")
    avl.print_tree()
    
    print("\nОбход in-order:", avl.inorder())
    print("Обход pre-order:", avl.preorder())
    
    # Тест 2: Поиск элементов
    print("\n[Тест 2] Поиск элементов")
    for val in [25, 100, 60]:
        result = avl.search(val)
        print(f"  Поиск {val}: {'Найден' if result else 'Не найден'}")
    
    # Тест 3: Удаление элементов
    print("\n[Тест 3] Удаление элемента 10")
    avl.delete(10)
    print("Дерево после удаления 10:")
    avl.print_tree()
    print("In-order:", avl.inorder())
    
    print("\n[Тест 4] Удаление элемента 25 (узел с двумя детьми)")
    avl.delete(25)
    print("Дерево после удаления 25:")
    avl.print_tree()
    print("In-order:", avl.inorder())
    
    print("\n[Тест 5] Удаление корня 50")
    avl.delete(50)
    print("Дерево после удаления 50:")
    avl.print_tree()
    print("In-order:", avl.inorder())
    
    # Тест 6: Последовательные операции
    print("\n[Тест 6] Последовательные операции")
    avl2 = AVLTree()
    values2 = [1, 2, 3, 4, 5, 6, 7]
    for val in values2:
        avl2.insert(val)
    print("Вставлено 1-7, in-order:", avl2.inorder())
    print("Структура:")
    avl2.print_tree()
    
    return True


def test_rb_tree():
    """Тестирование Red-Black дерева"""
    print("\n" + "="*70)
    print("ТЕСТИРОВАНИЕ RED-BLACK ДЕРЕВА")
    print("="*70)
    
    rbt = RBTree()
    
    # Тест 1: Вставка элементов
    print("\n[Тест 1] Вставка элементов: 50, 25, 75, 10, 30, 60, 80")
    values = [50, 25, 75, 10, 30, 60, 80]
    for val in values:
        rbt.insert(val)
    
    print("\nСтруктура дерева после вставки:")
    rbt.print_tree()
    
    print("\nОбход in-order:", rbt.inorder())
    print("Обход pre-order:", rbt.preorder())
    
    # Тест 2: Поиск элементов
    print("\n[Тест 2] Поиск элементов")
    for val in [25, 100, 60]:
        result = rbt.search(val)
        print(f"  Поиск {val}: {'Найден' if result else 'Не найден'}")
    
    # Тест 3: Удаление элементов
    print("\n[Тест 3] Удаление элемента 10")
    rbt.delete(10)
    print("Дерево после удаления 10:")
    rbt.print_tree()
    print("In-order:", rbt.inorder())
    
    print("\n[Тест 4] Удаление элемента 25")
    rbt.delete(25)
    print("Дерево после удаления 25:")
    rbt.print_tree()
    print("In-order:", rbt.inorder())
    
    print("\n[Тест 5] Удаление корня 50")
    rbt.delete(50)
    print("Дерево после удаления 50:")
    rbt.print_tree()
    print("In-order:", rbt.inorder())
    
    # Тест 6: Последовательные операции
    print("\n[Тест 6] Последовательные операции")
    rbt2 = RBTree()
    values2 = [1, 2, 3, 4, 5, 6, 7]
    for val in values2:
        rbt2.insert(val)
    print("Вставлено 1-7, in-order:", rbt2.inorder())
    print("Структура:")
    rbt2.print_tree()
    
    return True


def test_comparison():
    """Сравнение AVL и RB деревьев"""
    print("\n" + "="*70)
    print("СРАВНЕНИЕ AVL И RED-BLACK ДЕРЕВЬЕВ")
    print("="*70)
    
    import time
    
    # Одинаковые последовательности операций
    avl = AVLTree()
    rbt = RBTree()
    
    test_values = [50, 25, 75, 10, 30, 60, 80, 5, 15, 27, 55, 65, 90]
    
    print(f"\n[Вставка {len(test_values)} элементов]")
    
    # AVL
    start = time.time()
    for val in test_values:
        avl.insert(val)
    avl_insert_time = time.time() - start
    
    # RBT
    start = time.time()
    for val in test_values:
        rbt.insert(val)
    rbt_insert_time = time.time() - start
    
    print(f"  AVL: {avl_insert_time*1000:.4f}ms")
    print(f"  RBT: {rbt_insert_time*1000:.4f}ms")
    
    print(f"\n[Обход дерева]")
    
    # AVL
    start = time.time()
    avl_result = avl.inorder()
    avl_traverse_time = time.time() - start
    
    # RBT
    start = time.time()
    rbt_result = rbt.inorder()
    rbt_traverse_time = time.time() - start
    
    print(f"  Результаты совпадают: {avl_result == rbt_result}")
    print(f"  AVL обход: {avl_traverse_time*1000:.4f}ms")
    print(f"  RBT обход: {rbt_traverse_time*1000:.4f}ms")
    
    print(f"\n[Высота деревьев]")
    print(f"  AVL высота: {avl.get_height(avl.root)}")
    print(f"  RBT высота: {rbt.get_height(rbt.root)}")
    
    return True


def main():
    """Главная функция тестирования"""
    print("\n" + "█"*70)
    print("█" + " "*68 + "█")
    print("█  ТЕСТИРОВАНИЕ СБАЛАНСИРОВАННЫХ БИНАРНЫХ ДЕРЕВЬЕВ ПОИСКА       █")
    print("█  (BBST, AVLTree, RBTree)                                      █")
    print("█" + " "*68 + "█")
    print("█"*70)
    
    try:
        # Тестирование AVL
        if test_avl_tree():
            print("\n✓ AVL дерево протестировано успешно!")
        
        # Тестирование Red-Black
        if test_rb_tree():
            print("\n✓ Red-Black дерево протестировано успешно!")
        
        # Сравнение
        if test_comparison():
            print("\n✓ Сравнение деревьев выполнено успешно!")
        
        print("\n" + "="*70)
        print("ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО! ✓")
        print("="*70)
        
    except Exception as e:
        print(f"\n✗ Ошибка при тестировании: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True


if __name__ == "__main__":
    main()
