class Node:

  def __init__(self, key, right_child=None, left_child=None, parent=None, balance=0, color='RED'):
    self.key = key
    self.right_child = right_child
    self.left_child = left_child
    self.parent = parent
    self.balance = balance
    self.color = color