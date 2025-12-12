import sys

sys.path.insert(0, '.')

try:
    from Node import Node
    from BBST import BBST
    from AVL import AVL
    from RBT import RBT
except ImportError as e:
    print(f"Импорт ошибок: {e}")
    print("Убедитесь, что файлы Node.py, BBST.py, AVL.py, RBT.py доступны")
    sys.exit(1)


def test_bst_basic(tree_class):
    """Базовые тесты BST операций"""
    tree = tree_class()
    keys = [10, 20, 5, 15, 25, 30]

    # Вставка
    for key in keys:
        tree.insert(key)

    # Поиск
    for key in keys:
        assert tree.find(key) is not None, f"{tree_class.__name__}: Не найден {key}"

    # BST свойство
    assert tree.min().key == 5
    assert tree.max().key == 30

    # Удаление
    if type(tree_class) == type(AVL):
        print("Проверка!")
        tree.breadth_traversal()
    tree.delete(10)
    assert tree.find(10) is None
    assert tree.min().key == 5
    assert tree.max().key == 30
    print(f"✓ {tree_class.__name__}: BST базовые операции")


def test_avl_balance():
    """Тест балансировки AVL"""
    avl = AVL()

    # Случай LL
    seq = [30, 20, 10]
    for k in seq: avl.insert(k)
    print("Проверка!")
    avl.breadth_traversal()
    assert abs_height_diff(avl.root) <= 1, "AVL: Нарушена балансировка LL"

    # Случай RR
    avl = AVL()
    seq = [10, 20, 30]
    for k in seq: avl.insert(k)
    assert abs_height_diff(avl.root) <= 1, "AVL: Нарушена балансировка RR"

    # Случай LR
    avl = AVL()
    seq = [30, 10, 20]
    for k in seq: avl.insert(k)
    assert abs_height_diff(avl.root) <= 1, "AVL: Нарушена балансировка LR"

    # Случай RL
    avl = AVL()
    seq = [10, 30, 20]
    for k in seq: avl.insert(k)
    assert abs_height_diff(avl.root) <= 1, "AVL: Нарушена балансировка RL"

    print("✓ AVL: Балансировка работает")


def test_rbt_properties(root):
    """Проверка свойств красно-черного дерева"""
    if not root: return True

    # 1. Нет двух подряд красных узлов
    def no_red_red(node):
        if not node: return True
        if node.color == 'RED':
            return (not node.left_child or node.left_child.color != 'RED') and \
                (not node.right_child or node.right_child.color != 'RED')
        return no_red_red(node.left_child) and no_red_red(node.right_child)

    # 2. Черная высота одинакова
    def black_height(node):
        if not node: return 0
        return black_height(node.left_child) if node.color == 'RED' else 1 + black_height(node.left_child)

    bh_left = black_height(root.left_child)
    bh_right = black_height(root.right_child)
    assert bh_left == bh_right, f"RBT: Черные высоты различаются {bh_left} != {bh_right}"

    assert no_red_red(root), "RBT: Два красных узла подряд"
    return True


def abs_height_diff(node):
    """Абсолютная разность высот поддеревьев"""
    if not node: return 0
    hl = get_height(node.left_child)
    hr = get_height(node.right_child)
    return abs(hl - hr)


def get_height(node):
    """Высота поддерева"""
    if not node: return 0
    return 1 + max(get_height(node.left_child), get_height(node.right_child))


def test_stress(n=1000):
    """Стресс-тест на 1000 операций"""
    import random
    keys = list(range(n))
    random.shuffle(keys)

    # AVL тест
    avl = AVL()
    for key in keys[:n // 2]: avl.insert(key)
    h_avl = get_height(avl.root)
    assert h_avl <= 1.44 * 32, f"AVL: Высота {h_avl} > ожидаемой"

    # RBT тест
    rbt = RBT()
    for key in keys[n // 2:]: rbt.insert(key)
    assert test_rbt_properties(rbt.root), "RBT: Нарушены свойства"

    print(f"✓ Стресс-тест: AVL h={h_avl}, RBT OK")


def run_all_tests():
    """Запуск всех тестов"""
    print("🧪 Тестирование AVL и RBT деревьев")

    # Базовые BST тесты
    test_bst_basic(BBST)
    test_bst_basic(AVL)
    test_bst_basic(RBT)

    # Специфичные тесты
    test_avl_balance()

    avl = AVL()
    for i in range(100, 0, -1): avl.insert(i)
    assert abs_height_diff(avl.root) <= 1, "AVL: Дегенерация"

    rbt = RBT()
    for i in range(100): rbt.insert(i)
    assert test_rbt_properties(rbt.root), "RBT: Свойства нарушены"

    # Стресс-тест
    test_stress()

    print("🎉 Все тесты пройдены!")
    print("\n📊 Статус:")
    print("- Если есть ошибки импорта → синтаксис в файлах")
    print("- Если AVL balance → проблемы поворотов")
    print("- Если RBT properties → ошибки цветов/балансировки")


if __name__ == "__main__":
    run_all_tests()
