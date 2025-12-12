"""
Примеры использования сбалансированных бинарных деревьев поиска
balanced_trees_examples.py

Демонстрирует использование AVLTree и RBTree
"""

from balanced_trees import AVLTree, RBTree
from random import randint


def example_avl_basic():
    """Пример 1: Базовое использование AVL дерева"""
    print("\n" + "="*60)
    print("ПРИМЕР 1: Базовое использование AVL дерева")
    print("="*60)
    
    avl = AVLTree()
    
    # Вставка элементов
    values = [randint(-100_000, 100_000) for i in range(100000)]  #[50, 25, 75, 10, 30, 60, 80]
    print(f"\nВставляем элементы: {values}")
    
    for val in values:
        avl.insert(val)
    
    # Обход дерева
    result = avl.breadth_traversal()
    print(f"Обход in-order: {result}")
    print(f"Высота дерева: {avl.get_height(avl.root)}")
    
    # Печать структуры
    print("\nСтруктура дерева:")
    #avl.print_tree()


def example_avl_search():
    """Пример 2: Поиск элементов в AVL дереве"""
    print("\n" + "="*60)
    print("ПРИМЕР 2: Поиск в AVL дереве")
    print("="*60)
    
    avl = AVLTree()
    values = [50, 25, 75, 10, 30, 60, 80]
    
    for val in values:
        avl.insert(val)
    
    # Поиск существующих элементов
    print("\nПоиск существующих элементов:")
    for val in [25, 60, 10]:
        node = avl.search(val)
        print(f"  Поиск {val}: {'✓ Найден' if node else '✗ Не найден'}")
    
    # Поиск несуществующих элементов
    print("\nПоиск несуществующих элементов:")
    for val in [100, 5, 99]:
        node = avl.search(val)
        print(f"  Поиск {val}: {'✓ Найден' if node else '✗ Не найден'}")


def example_avl_delete():
    """Пример 3: Удаление элементов из AVL дерева"""
    print("\n" + "="*60)
    print("ПРИМЕР 3: Удаление из AVL дерева")
    print("="*60)
    
    avl = AVLTree()
    values = [50, 25, 75, 10, 30, 60, 80]
    
    for val in values:
        avl.insert(val)
    
    print(f"\nИсходное дерево: {avl.breadth_traversal()}")
    print(f"Высота: {avl.get_height(avl.root)}")
    
    # Удаление листового узла
    print(f"\n1. Удаляем листовой узел 10")
    avl.delete(10)
    print(f"   Результат: {avl.breadth_traversal()}")
    
    # Удаление узла с одним потомком
    print(f"\n2. Удаляем узел с одним потомком 30")
    avl.delete(30)
    print(f"   Результат: {avl.breadth_traversal()}")
    
    # Удаление узла с двумя потомками
    print(f"\n3. Удаляем узел с двумя потомками 25")
    avl.delete(25)
    print(f"   Результат: {avl.breadth_traversal()}")
    
    # Удаление корня
    print(f"\n4. Удаляем корень 50")
    avl.delete(50)
    print(f"   Результат: {avl.breadth_traversal()}")
    print(f"   Высота: {avl.get_height(avl.root)}")


def example_avl_rotations():
    """Пример 4: Демонстрация ротаций в AVL дереве"""
    print("\n" + "="*60)
    print("ПРИМЕР 4: Ротации в AVL дереве")
    print("="*60)
    
    avl = AVLTree()
    
    # Последовательная вставка 1-7 вызывает ротации
    print("\nПоследовательная вставка элементов 1, 2, 3, 4, 5, 6, 7:")
    print("(это вызывает несколько ротаций для балансировки)")
    
    for i in range(1, 8):
        avl.insert(i)
    
    print(f"\nРезультат: {avl.breadth_traversal()}")
    print(f"Высота дерева: {avl.get_height(avl.root)}")
    print("(без ротаций высота была бы 7, с ротациями ~2-3)")
    
    print("\nСтруктура сбалансированного дерева:")
    avl.print_tree()


def example_rbt_basic():
    """Пример 5: Базовое использование Red-Black дерева"""
    print("\n" + "="*60)
    print("ПРИМЕР 5: Базовое использование Red-Black дерева")
    print("="*60)
    
    rbt = RBTree()
    
    values = [50, 25, 75, 10, 30, 60, 80]
    print(f"\nВставляем элементы: {values}")
    
    for val in values:
        rbt.insert(val)
    
    result = rbt.breadth_traversal()
    print(f"Обход in-order: {result}")
    print(f"Высота дерева: {rbt.get_height(rbt.root)}")
    
    print("\nСтруктура Red-Black дерева:")
    rbt.print_tree(rbt.root)


def example_rbt_coloring():
    """Пример 6: Переколорирование в Red-Black дереве"""
    print("\n" + "="*60)
    print("ПРИМЕР 6: Переколорирование в Red-Black дереве")
    print("="*60)
    
    rbt = RBTree()
    
    print("\nПоследовательная вставка элементов:")
    values = [1, 2, 3, 4, 5, 6, 7]
    
    for val in values:
        rbt.insert(val)
        print(f"  Вставлен {val}")
    
    print(f"\nРезультат: {rbt.breadth_traversal()}")
    print(f"Высота: {rbt.get_height(rbt.root)}")
    
    print("\nЦвета узлов показаны в скобках (BLACK/RED):")
    rbt.print_tree(rbt.root)


def example_comparison():
    """Пример 7: Сравнение AVL и Red-Black деревьев"""
    print("\n" + "="*60)
    print("ПРИМЕР 7: Сравнение AVL и Red-Black деревьев")
    print("="*60)
    
    # Одинаковые значения
    values = [7, 3, 18, 10, 22, 8, 11, 26, 2, 6, 13]
    
    avl = AVLTree()
    rbt = RBTree()
    
    print(f"\nВставляем одинаковые элементы: {values}")
    
    for val in values:
        avl.insert(val)
        rbt.insert(val)
    
    avl_result = avl.breadth_traversal()
    rbt_result = rbt.breadth_traversal()
    
    print(f"\nAVL in-order:  {avl_result}")
    print(f"RBT in-order:  {rbt_result}")
    print(f"Результаты совпадают: {avl_result == rbt_result}")
    
    print(f"\nВысота AVL: {avl.get_height(avl.root)}")
    print(f"Высота RBT: {rbt.get_height(rbt.root)}")
    print("(RBT обычно имеет большую высоту, но ищет быстрее)")


def example_performance_characteristics():
    """Пример 8: Характеристики производительности"""
    print("\n" + "="*60)
    print("ПРИМЕР 8: Характеристики производительности")
    print("="*60)
    
    print("\nАВЛ ДЕРЕВО:")
    print("  - Высота: O(log n)")
    print("  - Поиск: O(log n)")
    print("  - Вставка: O(log n) с 1-2 ротациями")
    print("  - Удаление: O(log n) с 1-3 ротациями")
    print("  - Применение: Часто читаемые, редко обновляемые данные")
    print("  - Примеры: БД индексы, файловые системы")
    
    print("\nRED-BLACK ДЕРЕВО:")
    print("  - Высота: O(2*log n)")
    print("  - Поиск: O(log n)")
    print("  - Вставка: O(log n) с переколорированием")
    print("  - Удаление: O(log n) с переколорированием")
    print("  - Применение: Часто обновляемые данные")
    print("  - Примеры: std::map в C++, Java TreeMap")


def example_practical_usage():
    """Пример 9: Практическое использование - отсортированный список"""
    print("\n" + "="*60)
    print("ПРИМЕР 9: Практическое использование - система рейтинга")
    print("="*60)
    
    avl = AVLTree()
    
    print("\nДобавляем игроков с рейтингом:")
    players = [
        ("Alice", 1200),
        ("Bob", 1400),
        ("Charlie", 1100),
        ("David", 1350),
        ("Eve", 1050)
    ]
    
    for name, rating in players:
        avl.insert(rating)
        print(f"  {name}: {rating}")
    
    ratings = avl.breadth_traversal()
    print(f"\nОтсортированные рейтинги: {ratings}")
    
    print("\nПроверяем наличие рейтинга:")
    search_rating = 1200
    if avl.search(search_rating):
        print(f"  Рейтинг {search_rating} есть в системе")
    else:
        print(f"  Рейтинг {search_rating} отсутствует")


def example_duplicate_handling():
    """Пример 10: Обработка дубликатов"""
    print("\n" + "="*60)
    print("ПРИМЕР 10: Обработка дубликатов")
    print("="*60)
    
    avl = AVLTree()
    
    values = [50, 25, 75, 25, 50, 75, 100]
    print(f"\nПопытка вставить: {values}")
    print("(включены дубликаты: 25, 50, 75)")
    
    for val in values:
        avl.insert(val)
    
    result = avl.breadth_traversal()
    print(f"\nРезультат (дубликаты игнорированы): {result}")
    print(f"Количество уникальных элементов: {len(result)}")


# ============================================================================
# ГЛАВНАЯ ФУНКЦИЯ
# ============================================================================

def main():
    """Запускает все примеры"""
    
    print("\n" + "█"*60)
    print("█" + " "*58 + "█")
    print("█  ПРИМЕРЫ ИСПОЛЬЗОВАНИЯ СБАЛАНСИРОВАННЫХ ДЕРЕВЬЕВ".center(59) + "█")
    print("█" + " "*58 + "█")
    print("█"*60)
    
    try:
        # Примеры AVL
        example_avl_basic()
        #example_avl_search()
        #example_avl_delete()
        #example_avl_rotations()
        
        # Примеры RBT
        #example_rbt_basic()
        #example_rbt_coloring()
        
        # Сравнение
        #example_comparison()
        
        # Информация
       # example_performance_characteristics()
        
        # Практические примеры
        #example_practical_usage()
       # example_duplicate_handling()
        
        print("\n" + "█"*60)
        print("█" + "✓ ВСЕ ПРИМЕРЫ ВЫПОЛНЕНЫ УСПЕШНО ✓".center(59) + "█")
        print("█"*60)
        
    except Exception as e:
        print(f"\n✗ Ошибка: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
