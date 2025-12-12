class BBST:

  def __init__(self, key=None):
    self.root = Node(key)

  def insert(self, key):
    node = self.root
    prev = node

    while node is not None:
      prev = node

      if node.key > key:
        node = node.left_child
      elif node.key < key:
        node = node.right_child

    if prev.key > key:
      prev.left_child = Node(key, parent=prev)
    else:
      prev.right_child = Node(key, parent=prev)

    return prev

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

  def delete(self, key): # Удаление корня дописать
    node = self.find(key)

    if node == self.root:
      node = None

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

    elif node.left_child is not None and node.right_child is not None:

      moving_node = node.left_child

      while moving_node.right_child != None:
        moving_node = moving_node.right_child

      moving_node.parent.right_child = moving_node.left_child

      moving_node.parent = node.parent
      moving_node.left_child = node.left_child
      moving_node.right_child = node.right_child

      if node.parent.left_child == node:
        node.parent.left_child = moving_node
      if node.parent.right_child == node:
        node.parent.right_child = moving_node

      moving_node.left_child.parent = moving_node
      moving_node.right_child.parent = moving_node 

      return moving_node # Случай с корнем обработать!

  def max(self):
    node = self.root

    while node.right_child != None:
        node = node.right_child

    return node

  def min(self):
    node = self.root

    while node.left_child != None:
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
    queue = [self.root]
    i = 0

    while i < len(queue):

      if queue[i].left_child is not None:
        queue.append(queue[i].left_child)

      if queue[i].right_child is not None:
        queue.append(queue[i].right_child)

      i += 1

    for i in range(len(queue)-1, -1, -1):
      print(queue[i].key)

class AVL(BBST)
  def __small_left_turn(self, node): # Во всех поворотах обработку None допилить
    right_child_node = node.right_child

    if node.parent.left_child == node:
      node.parent.left_child = right_child_node
    if node.parent.right_child == node:
      node.parent.right_child = right_child_node

    node.right_child = right_child_node.left_child
    right_child_node.left_child = node

    node.right_child.parent = node
    right_child_node.left_child.parent = right_child_node

  def __small_right_turn(self, node): # Во всех поворотах обработку None допилить
    left_child_node = node.left_child

    if node.parent.left_child == node:
      node.parent.left_child = left_child_node
    if node.parent.right_child == node:
      node.parent.right_child = left_child_node

    node.left_child = left_child_node.right_child
    left_child_node.right_child = node

    node.left_child.parent = node
    left_child_node.right_child.parent = left_child_node

def __big_left_turn(self, node): # Во всех поворотах обработку None допилить
    self.__small_right_turn(node.right_child)
    self.__small_left_turn(node)

def __big_right_turn(node): # Во всех поворотах обработку None допилить
    self.__small_left_turn(node.left_child)
    self.__small_right_turn(node)

def __balancing_tree(self, node):

  # Начало левых вращений
  if node.balance == -2:

    # Какой-то комментарий
    if node.right_child.balance == -1:

      self.__small_left_turn(node)

      node.balance = 0
      node.right_child.balance = 0

    # Какой-то комментарий
    if node.right_child.balance == 0:

      self.__small_left_turn(node)

      node.balance = -1
      node.right_child.balance = 1

    # Какой-то комментарий
    if node.right_child.balance == 1 and node.right_child.left_child.balance == 1:

      self.__big_left_turn(node)

      node.balance = 0
      node.right_child.balance = -1
      node.right_child.left_child.balance = 0

    # Какой-то комментарий
    if node.right_child.balance == 1 and node.right_child.left_child.balance == -1:

      self.__big_left_turn(node)

      node.balance = 1
      node.right_child.balance = 0
      node.right_child.left_child.balance = 0

    # Какой-то комментарий
    if node.right_child.balance == 1 and node.right_child.left_child.balance == 0:

      self.__big_left_turn(node)

      node.balance = 0
      node.right_child.balance = 0
      node.right_child.left_child.balance = 0

  # Начало правых вращений
  if node.balance == 2:

    # Какой-то комментарий
    if node.left_child.balance == -1:

      self.__small_right_turn(node)

      node.balance = 0
      node.left_child.balance = 0

    # Какой-то комментарий
    if node.left_child.balance == 0:

      self.__small_right_turn(node)

      node.balance = -1
      node.left_child.balance = 1

    # Какой-то комментарий
    if node.left_child.balance == 1 and node.left_child.right_child.balance == 1:

      self.__big_right_turn(node)

      node.balance = 0
      node.left_child.balance = -1
      node.left_child.left_child.balance = 0

    # Какой-то комментарий
    if node.left_child.balance == 1 and node.left_child.right_child.balance == -1:

      self.__big_right_turn(node)

      node.balance = 1
      node.left_child.balance = 0
      node.left_child.left_child.balance = 0

    # Какой-то комментарий
    if node.left_child.balance == 1 and node.left_child.right_child.balance == 0:

      self.__big_right_turn(node)

      node.balance = 0
      node.left_child.balance = 0
      node.left_child.left_child.balance = 0


def insert(self, key):

  prev = super().insert(key)

  node = prev
  prev = None

  while node.parent is not None:

    if node.left_child == prev:
      node.balance += 1
    if node.right_child == prev:
      node.balance -= 1

    if abs(node.balance) == 2:
      self.__balancing_tree(node)

    prev = node
    node = node.parent


def delete(self, key):

  node = super().delete(key)
  prev = None

  while node.parent is not None:

    if node.left_child == prev:
      node.balance += 1
    if node.right_child == prev:
      node.balance -= 1

    if abs(node.balance) == 2:
      self.__balancing_tree(node)

    prev = node
    node = node.parent


class RBT(BBST, AVL):
  def insert(self, key):

    node = super().insert(key)

    if node == self.root:
      node.color = 'BLACK'
    else:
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
          if node.parent.left_child == node: # Допилить разные конфигурации
            if new_node == node.left_child:
              super().__small_left_turn(node)
            
            super().__small_right_turn(node.parent)
            node.color = 'BLACK'
            node.right_child.color = 'RED'
            node.right_child.right_child.color = 'BLACK'
          else:
            if new_node == node.right_child:
              super().__small_right_turn(node)
            
            super().__small_left_turn(node.parent)
            node.color = 'BLACK'
            node.left_child.color = 'RED'
            node.left_child.left_child.color = 'BLACK'

  def delete(self, key):

    node = super().find(key)

    if node == self.root:
      node = None

    if node.left_child is None and node.right_child is None:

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

    elif node.left_child is not None and node.right_child is not None:

      moving_node = node.left_child

      while moving_node.right_child != None:
        moving_node = moving_node.right_child

      moving_node.parent.right_child = moving_node.left_child

      moving_node.parent = node.parent
      moving_node.left_child = node.left_child
      moving_node.right_child = node.right_child

      if node.parent.left_child == node:
        node.parent.left_child = moving_node
      if node.parent.right_child == node:
        node.parent.right_child = moving_node

      moving_node.color = node.color

  def __get_brother(self, node):
    if node.parent.left_child == node:
      brother = node.parent.right_child
      is_left = False
    if node.parent.right_child == node:
      brother = node.parent.left_child
      is_left = True
    
    return [brother, is_left]

  def __balancing(self, node):
    while node.color == 'BLACK' and node != self.root:

      brother, is_left = __get_brother(node)

      if brother.color == 'RED' and is_left:
        super().__small_left_turn(brother)
      if brother.color == 'RED' and not is_left:
        super().__small_right_turn(brother)

      brother, is_left = __get_brother(node)
      
      if brother.left_child.color == 'BLACK' and brother.right_child.color == 'BLACK':
        if not is_left:
          brother.color = 'RED'
          node.parent = 'BLACK'
          node = node.parent
      
      brother, is_left = __get_brother(node)

      if not is_left:
        if brother.left_child.color == 'RED' and brother.right_child.color == 'BLACK':
          super().__small_right_turn(brother)
      else:
        if brother.left_child.color == 'BLACK' and brother.right_child.color == 'RED':
          super().__small_left_turn(brother)

      brother, is_left = __get_brother(node)

      if not is_left:
        if brother.left_child.color == 'BLACK' and brother.right_child.color == 'RED':
          brother.color = brother.parent.color
          brother.right_child = 'BLACK'
          brother.parent = 'BLACK'

          super().__small_left_turn(node.parent)
      else:
        if brother.left_child.color == 'RED' and brother.right_child.color == 'BLACK':
          brother.color = brother.parent.color
          brother.left_child = 'BLACK'
          brother.parent = 'BLACK'

          super().__small_right_turn(node.parent)
      
