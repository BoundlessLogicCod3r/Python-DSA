class Node:
  def __init__(self, value, next_node=None, prev_node=None):
    self.value = value
    self.next_node = next_node
    self.prev_node = prev_node
    
  def set_next_node(self, next_node):
    self.next_node = next_node
    
  def get_next_node(self):
    return self.next_node

  def set_prev_node(self, prev_node):
    self.prev_node = prev_node
    
  def get_prev_node(self):
    return self.prev_node
  
  def get_value(self):
    return self.value


class DoublyLinkedList:
  def __init__(self):
    self.head_node = None
    self.tail_node = None
  
  def add_to_head(self, new_value):
    new_head = Node(new_value)
    current_head = self.head_node

    if current_head != None:
      current_head.set_prev_node(new_head)
      new_head.set_next_node(current_head)

    self.head_node = new_head

    if self.tail_node == None:
      self.tail_node = new_head

  def add_to_tail(self, new_value):
    new_tail = Node(new_value)
    current_tail = self.tail_node

    if current_tail != None:
      current_tail.set_next_node(new_tail)
      new_tail.set_prev_node(current_tail)

    self.tail_node = new_tail

    if self.head_node == None:
      self.head_node = new_tail

  def remove_head(self):
    removed_head = self.head_node

    if removed_head == None:
      return None

    self.head_node = removed_head.get_next_node()

    if self.head_node != None:
      self.head_node.set_prev_node(None)

    if removed_head == self.tail_node:
      self.remove_tail()

    return removed_head.get_value()

  def remove_tail(self):
    removed_tail = self.tail_node

    if removed_tail == None:
      return None

    self.tail_node = removed_tail.get_prev_node()

    if self.tail_node != None:
      self.tail_node.set_next_node(None)

    if removed_tail == self.head_node:
      self.remove_head()

    return removed_tail.get_value()

  def remove_by_value(self, value_to_remove):
    node_to_remove = None
    current_node = self.head_node

    while current_node != None:
      if current_node.get_value() == value_to_remove:
        node_to_remove = current_node
        break

      current_node = current_node.get_next_node()

    if node_to_remove == None:
      return None

    if node_to_remove == self.head_node:
      self.remove_head()
    elif node_to_remove == self.tail_node:
      self.remove_tail()
    else:
      next_node = node_to_remove.get_next_node()
      prev_node = node_to_remove.get_prev_node()
      next_node.set_prev_node(prev_node)
      prev_node.set_next_node(next_node)

    return node_to_remove

  def swap_nodes(self, val1, val2):
    node1_to_swap = None
    node2_to_swap = None
    current_node = self.head_node

    while current_node:
      if current_node.get_value() == val1:
        node1_to_swap = current_node
  
      elif current_node.get_value() == val2:
        node2_to_swap = current_node
      
      current_node = current_node.get_next_node()

    if node1_to_swap is None and node2_to_swap is None:
      return None
    prev1 = node1_to_swap.get_prev_node()
    next1 = node1_to_swap.get_next_node()
    prev2 = node2_to_swap.get_prev_node()
    next2 = node2_to_swap.get_next_node()

    if next1 is node2_to_swap:
        # Adjacent: node1 immediately before node2
        prev1.set_next_node(node2_to_swap)
        node2_to_swap.set_prev_node(prev1)
        node2_to_swap.set_next_node(node1_to_swap)
        node1_to_swap.set_prev_node(node2_to_swap)
        node1_to_swap.set_next_node(next2)
        next2.set_prev_node(node1_to_swap)
    elif next2 is node1_to_swap:
        # Adjacent: node2 immediately before node1
        prev2.set_next_node(node1_to_swap)
        node1_to_swap.set_prev_node(prev2)
        node1_to_swap.set_next_node(node2_to_swap)
        node2_to_swap.set_prev_node(node1_to_swap)
        node2_to_swap.set_next_node(next1)
        next1.set_prev_node(node2_to_swap)
    else:
        # Non-adjacent: general case
        # Fix the neighbors
        prev1.set_next_node(node2_to_swap)
        next1.set_prev_node(node2_to_swap)
        prev2.set_next_node(node1_to_swap)
        next2.set_prev_node(node1_to_swap)

        # Fix the swapped nodes themselves
        node1_to_swap.set_prev_node(prev2)
        node1_to_swap.set_next_node(next2)
        node2_to_swap.set_prev_node(prev1)
        node2_to_swap.set_next_node(next1) 


  def stringify_list(self):
    string_list = ""
    current_node = self.head_node
    while current_node:
      if current_node.get_value() != None:
        string_list += str(current_node.get_value()) + "\n"
      current_node = current_node.get_next_node()
    return string_list

# Create your subway line here:
subway = DoublyLinkedList()

subway.add_to_head("Times Square")
subway.add_to_head("Grand Central")
subway.add_to_head("Central Park")
subway.add_to_tail("Penn Station")
subway.add_to_tail("Wall Street")
subway.add_to_tail("Brooklyn Bridge")

print (subway.stringify_list())

subway.swap_nodes("Times Square", "Penn Station")

# print(subway.stringify_list())

# subway.remove_head()
# subway.remove_tail()

# print(subway.stringify_list())

# subway.remove_by_value("Times Square")

print (subway.stringify_list())
