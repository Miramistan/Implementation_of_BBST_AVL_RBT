from Node import Node
import queue


class BBST:

    def __init__(self, key=None):
        self.root = Node(key)

    def insert(self, key):
        node = self.root
        prev = node

        if node is not None and node.key is None:
            node.key = key
            return node

        while node is not None:
            prev = node

            if node.key > key:
                node = node.left_child
            elif node.key < key:
                node = node.right_child

        if prev.key > key:
            prev.left_child = Node(key, parent=prev)
            return prev.left_child
        else:
            prev.right_child = Node(key, parent=prev)
            return prev.right_child

    def find(self, key):
        node = self.root

        while node is not None:
            if node.key > key:
                node = node.left_child
            elif node.key < key:
                node = node.right_child
            elif node.key == key:
                return node
        return None

    def delete(self, key):  # Удаление корня дописать
        node = self.find(key)


        if node.left_child is not None and node.right_child is not None:

            moving_node = node.left_child

            while moving_node.right_child is not None:
                moving_node = moving_node.right_child

            moving_node.parent.right_child = moving_node.left_child

            moving_node.parent = node.parent
            moving_node.left_child = node.left_child
            moving_node.right_child = node.right_child

            if node.parent is not None:
                if node.parent.left_child == node:
                    node.parent.left_child = moving_node
                if node.parent.right_child == node:
                    node.parent.right_child = moving_node

            if moving_node.left_child is not None:
                moving_node.left_child.parent = moving_node
            if moving_node.right_child is not None:
                moving_node.right_child.parent = moving_node

            self.root = moving_node

            return moving_node  # Случай с корнем обработать!

        elif node.left_child is None and node.right_child is None:

            if node.parent.left_child == node:
                node.parent.left_child = None
            elif node.parent.right_child == node:
                node.parent.right_child = None

            return node.parent

        elif node.left_child is not None and node.right_child is None:

            if node.parent.left_child == node:
                node.parent.left_child = node.left_child
            elif node.parent.right_child == node:
                node.parent.right_child = node.left_child

            return node.parent

        elif node.left_child is None and node.right_child is not None:

            if node.parent.left_child == node:
                node.parent.left_child = node.right_child
            elif node.parent.right_child == node:
                node.parent.right_child = node.right_child

            return node.parent

        return None

    def max(self):
        node = self.root

        while node.right_child is not None:
            node = node.right_child

        return node

    def min(self):
        node = self.root

        while node.left_child is not None:
            node = node.left_child

        return node

    def breadth_traversal(self):
        queue_nodes = queue.Queue()
        queue_nodes.put(self.root)

        while not queue_nodes.empty():

            node = queue_nodes.get()

            if node is None:
                continue

            queue_nodes.put(node.left_child)
            queue_nodes.put(node.right_child)

            print(node.key)

    def depth_traversal(self):
        queue_nodes = [self.root]
        i = 0

        while i < len(queue_nodes):

            if queue_nodes[i].left_child is not None:
                queue_nodes.append(queue_nodes[i].left_child)

            if queue_nodes[i].right_child is not None:
                queue_nodes.append(queue_nodes[i].right_child)

            i += 1

        for i in range(len(queue_nodes) - 1, -1, -1):
            print(queue_nodes[i].key)
