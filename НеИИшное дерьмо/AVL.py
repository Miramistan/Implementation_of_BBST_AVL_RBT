from BBST import BBST
import queue

class AVL(BBST):
    def __small_left_turn(self, node):  # Во всех поворотах обработку None допилить
        right_child_node = node.right_child

        if node.parent is not None:
            if node.parent.left_child == node:
                node.parent.left_child = right_child_node
            elif node.parent.right_child == node:
                node.parent.right_child = right_child_node

        node.right_child = right_child_node.left_child
        right_child_node.left_child = node

        if node.right_child is not None:
            node.right_child.parent = node
        if right_child_node.left_child is not None:
            right_child_node.left_child.parent = right_child_node

        return right_child_node

    def __small_right_turn(self, node):  # Во всех поворотах обработку None допилить
        left_child_node = node.left_child

        if node.parent is not None:
            if node.parent.left_child == node:
                node.parent.left_child = left_child_node
            elif node.parent.right_child == node:
                node.parent.right_child = left_child_node

        node.left_child = left_child_node.right_child
        left_child_node.right_child = node

        if node.left_child is not None:
            node.left_child.parent = node
        if left_child_node.right_child is not None:
            left_child_node.right_child.parent = left_child_node

        return left_child_node

    def __big_left_turn(self, node):  # Во всех поворотах обработку None допилить
        self.__small_right_turn(node.right_child)
        self.__small_left_turn(node)

        return node.parent

    def __big_right_turn(self, node):  # Во всех поворотах обработку None допилить
        self.__small_left_turn(node.left_child)
        self.__small_right_turn(node)

        return node.parent

    def __balancing_tree(self, node):
        return_node = None

        # Начало левых вращений
        if node.balance == -2:

            # Какой-то комментарий
            if node.right_child.balance == -1:
                return_node = self.__small_left_turn(node)

                node.balance = 0
                node.right_child.balance = 0

            # Какой-то комментарий
            elif node.right_child.balance == 0:
                return_node = self.__small_left_turn(node)

                node.balance = -1
                node.right_child.balance = 1

            # Какой-то комментарий
            elif node.right_child.balance == 1 and node.right_child.left_child.balance == 1:
                return_node = self.__big_left_turn(node)

                node.balance = 0
                node.right_child.balance = -1
                node.right_child.left_child.balance = 0

            # Какой-то комментарий
            elif node.right_child.balance == 1 and node.right_child.left_child.balance == -1:
                return_node = self.__big_left_turn(node)

                node.balance = 1
                node.right_child.balance = 0
                node.right_child.left_child.balance = 0

            # Какой-то комментарий
            elif node.right_child.balance == 1 and node.right_child.left_child.balance == 0:
                return_node = self.__big_left_turn(node)

                node.balance = 0
                node.right_child.balance = 0
                node.right_child.left_child.balance = 0

        # Начало правых вращений
        elif node.balance == 2:

            # Какой-то комментарий
            if node.left_child.balance == -1:
                return_node = self.__small_right_turn(node)

                node.balance = 0
                node.left_child.balance = 0

            # Какой-то комментарий
            elif node.left_child.balance == 0:
                return_node = self.__small_right_turn(node)

                node.balance = -1
                if node.left_child is not None:
                    node.left_child.balance = 1

            # Какой-то комментарий
            elif node.left_child.balance == 1 and node.left_child.right_child.balance == 1:
                return_node = self.__big_right_turn(node)

                node.balance = 0
                node.left_child.balance = -1
                node.left_child.right_child.balance = 0

            # Какой-то комментарий
            elif node.left_child.balance == 1 and node.left_child.right_child.balance == -1:
                return_node = self.__big_right_turn(node)

                node.balance = 1
                node.left_child.balance = 0
                node.left_child.right_child.balance = 0

            # Какой-то комментарий
            elif node.left_child.balance == 1 and node.left_child.right_child.balance == 0:
                return_node = self.__big_right_turn(node)

                node.balance = 0
                node.left_child.balance = 0
                node.left_child.right_child.balance = 0

        return return_node

    def insert(self, key):

        prev = super().insert(key)

        node = prev
        prev = None

        while node is not None:

            node.balance += 1

            print("Балансировка:")
            print(node.key, node.balance)
            if abs(node.balance) == 2:
                self.__balancing_tree(node)

                if node.balance == 0:
                    break

            prev = node
            node = node.parent

    def delete(self, key):

        node = super().delete(key)
        prev = None

        while node is not None:

            if node.left_child == prev:
                node.balance -= 1
            if node.right_child == prev:
                node.balance += 1

            if abs(node.balance) == 2:
                self.__balancing_tree(node)

            prev = node
            node = node.parent

    def breadth_traversal(self):
        queue_nodes = queue.Queue()
        queue_nodes.put(self.root)

        while not queue_nodes.empty():

            node = queue_nodes.get()

            if node is None:
                continue

            queue_nodes.put(node.left_child)
            queue_nodes.put(node.right_child)

            print(node.key, node.balance)