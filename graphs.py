from BBST import BBST
from AVL import AVLTree
from RBT import RBTree
from random import randint
import matplotlib.pyplot as plt
import sys
from math import log2

sys.setrecursionlimit(100_000)

def random_values_correlation(tree_class):

    tree_sample = tree_class()
    quantity_data = []
    height_data = []
    numbers = []

    for quantity in range(10_001):

        random_number = randint(-100_000_000, 100_000_000)
        if random_number in numbers:
            random_number = randint(-100_000_000, 100_000_000)
        else:
            numbers.append(random_number)
            tree_sample.insert(random_number)

        if quantity > 1_000:
            quantity_data.append(quantity)
            height_data.append(tree_sample.get_height(tree_sample.root))

    return quantity_data, height_data

def linear_values_correlation(tree_class):

    tree_sample = tree_class()
    quantity_data = []
    height_data = []

    for quantity in range(10_001):

        number = quantity
        tree_sample.insert(number)

        if quantity > 1_000:
            quantity_data.append(quantity)
            height_data.append(tree_sample.get_height(tree_sample.root))

    return quantity_data, height_data

def avl_max_func(x: int):
    return 1.44 * log2(x)

def rbt_max_func(x: int):
    return 2 * log2(x + 1)

def avl_rbt_min_func(x: int):
    return log2(x + 1)

avl_max = [avl_max_func(x) for x in range(1_000, 10_000)]
rbt_max = [rbt_max_func(x) for x in range(1_000, 10_000)]
avl_rbt_min = [avl_rbt_min_func(x) for x in range(1_000, 10_000)]

quantity_bst, height_bst = random_values_correlation(BBST)
quantity_avl, height_avl = random_values_correlation(AVLTree)
quantity_rbt, height_rbt = random_values_correlation(RBTree)

plt.plot(quantity_bst, height_bst, 'b', label='bst')
plt.plot(quantity_avl, height_avl, 'r', label='avl')
plt.plot(quantity_avl, avl_max, 'r--', label='avl_max')
plt.plot(quantity_rbt, height_rbt, 'y', label='rbt')
plt.plot(quantity_rbt, rbt_max, 'y--', label='rbt_max')
plt.plot(quantity_rbt, avl_rbt_min, 'g--', label='avl_rbt_min')
plt.legend()
plt.show()

quantity_avl, height_avl = linear_values_correlation(AVLTree)
quantity_rbt, height_rbt = linear_values_correlation(RBTree)

plt.plot(quantity_avl, height_avl, 'r', label='avl')
plt.plot(quantity_avl, avl_max, 'r--', label='avl_max')
plt.plot(quantity_rbt, height_rbt, 'y', label='rbt')
plt.plot(quantity_rbt, rbt_max, 'y--', label='rbt_max')
plt.plot(quantity_rbt, avl_rbt_min, 'g--', label='avl_rbt_min')
plt.legend()
plt.show()

