from BBST import BBST
from AVL import AVLTree
from RBT import RBTree
from random import randint

def traversals_test(tree_class, numbers, name="дерева"):

    tree = tree_class()

    for some in numbers:
        tree.insert(some)

    print(f"Обход в ширину {name}:")
    print(tree.breadth_traversal())
    print(f"Обход в глубину {name}:")
    print(tree.depth_traversal())
    print(f"Прямой обход {name}:")
    print(tree.straight_traversal(tree.root))
    print(f"Центрированный обход {name}:")
    print(tree.centre_traversal(tree.root))
    print(f"Обратный обход {name}:")
    print(tree.reversed_traversal(tree.root))
    print(f"Полный обзор {name}:")
    print(tree.print_tree(tree.root))
    print()


random_numbers = [randint(-100, 100) for x in range(10)]

traversals_test(BBST, random_numbers, "BBST")
traversals_test(AVLTree, random_numbers, "AVL")
traversals_test(RBTree, random_numbers, "RBT")
