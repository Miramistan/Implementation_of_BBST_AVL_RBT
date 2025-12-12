from BBST import BBST


class RBT(BBST):
    def __small_left_turn(self, node):  # Во всех поворотах обработку None допилить
        right_child_node = node.right_child

        if node.parent.left_child == node:
            node.parent.left_child = right_child_node
        if node.parent.right_child == node:
            node.parent.right_child = right_child_node

        node.right_child = right_child_node.left_child
        right_child_node.left_child = node

        node.right_child.parent = node
        right_child_node.left_child.parent = right_child_node

    def __small_right_turn(self, node):  # Во всех поворотах обработку None допилить
        left_child_node = node.left_child

        if node.parent.left_child == node:
            node.parent.left_child = left_child_node
        if node.parent.right_child == node:
            node.parent.right_child = left_child_node

        node.left_child = left_child_node.right_child
        left_child_node.right_child = node

        node.left_child.parent = node
        left_child_node.right_child.parent = left_child_node

    def insert(self, key):

        node = super().insert(key)

        if node == self.root:
            node.color = 'BLACK'
        else:
            node = node.parent

            if node.color == 'RED':

                if node.left_child.color == 'RED':
                    new_node = node.left_child
                elif node.right_child.color == 'RED':
                    new_node = node.right_child
                else:
                    print("Well, hell...")
                    return "New node find error"

                # Дядя - красный
                if node.parent.left_child.color == 'RED' and node.parent.right_child.color == 'RED':
                    node.parent.left_child.color = 'BLACK'
                    node.parent.right_child.color = 'BLACK'
                    node.parent.color = 'RED'

                # Дядя - чёрный
                else:
                    if node.parent.left_child == node:  # Допилить разные конфигурации
                        if new_node == node.left_child:
                            self.__small_left_turn(node)

                        self.__small_right_turn(node.parent)
                        node.color = 'BLACK'
                        node.right_child.color = 'RED'
                        node.right_child.right_child.color = 'BLACK'
                    else:
                        if new_node == node.right_child:
                            self.__small_right_turn(node)

                        self.__small_left_turn(node.parent)
                        node.color = 'BLACK'
                        node.left_child.color = 'RED'
                        node.left_child.left_child.color = 'BLACK'


    def delete(self, key):
        node = super().find(key)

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

            moving_node.left_child.parent = moving_node
            moving_node.right_child.parent = moving_node

            moving_node.color = node.color

            self.root = moving_node

            return moving_node  # Случай с корнем обработать!

        elif node.left_child is None and node.right_child is None:

            if node.parent.left_child == node:
                node.parent.left_child = None
            if node.parent.right_child == node:
                node.parent.right_child = None

        elif node.left_child is not None and node.right_child is None:

            if node.parent.left_child == node:
                node.parent.left_child = node.left_child
            if node.parent.right_child == node:
                node.parent.right_child = node.left_child

            node.left_child.color = node.color

        elif node.left_child is None and node.right_child is not None:

            if node.parent.left_child == node:
                node.parent.left_child = node.right_child
            if node.parent.right_child == node:
                node.parent.right_child = node.right_child

            node.right_child.color = node.color


    def __get_brother(self, node):
        brother = None
        is_left = None

        if node.parent.left_child == node:
            brother = node.parent.right_child
            is_left = False
        if node.parent.right_child == node:
            brother = node.parent.left_child
            is_left = True

        return brother, is_left


    def __balancing(self, node):
        while node.color == 'BLACK' and node != self.root:

            brother, is_left = self.__get_brother(node)

            if brother.color == 'RED' and is_left:
                self.__small_left_turn(brother)
            if brother.color == 'RED' and not is_left:
                self.__small_right_turn(brother)

            brother, is_left = self.__get_brother(node)

            if brother.left_child.color == 'BLACK' and brother.right_child.color == 'BLACK':
                if not is_left:
                    brother.color = 'RED'
                    node.parent.color = 'BLACK'
                    node = node.parent

            brother, is_left = self.__get_brother(node)

            if not is_left:
                if brother.left_child.color == 'RED' and brother.right_child.color == 'BLACK':
                    self.__small_right_turn(brother)
            else:
                if brother.left_child.color == 'BLACK' and brother.right_child.color == 'RED':
                    self.__small_left_turn(brother)

            brother, is_left = self.__get_brother(node)

            if not is_left:
                if brother.left_child.color == 'BLACK' and brother.right_child.color == 'RED':
                    brother.color = brother.parent.color
                    brother.right_child.color = 'BLACK'
                    brother.parent.color = 'BLACK'

                    self.__small_left_turn(node.parent)
            else:
                if brother.left_child.color == 'RED' and brother.right_child.color == 'BLACK':
                    brother.color = brother.parent.color
                    brother.left_child.color = 'BLACK'
                    brother.parent.color = 'BLACK'

                    self.__small_right_turn(node.parent)
