class QueueWithStacks:
  def __init__(self):
    self.in_stack = []
    self.out_stack = []

  def enqueue(self, item):
    """Добавляет элемент в очередь. Сложность O(1)."""
    self.in_stack.append(item)

  def _transfer_if_needed(self):
    """
    Вспомогательный метод. Если out_stack пуст,
    перекладывает элементы из in_stack.
    """
    if not self.out_stack:
      while self.in_stack:
        self.out_stack.append(self.in_stack.pop())

  def dequeue(self):
    """Извлекает элемент из очереди. Амортизированная сложность O(1)."""
    if self.is_empty():
      return "Error: Queue is empty"
    self._transfer_if_needed()
    return self.out_stack.pop()

  def peek(self):
    """Смотрит на первый элемент. Амортизированная сложность O(1)."""
    if self.is_empty():
      return "Error: Queue is empty"
    self._transfer_if_needed()
    return self.out_stack[-1]

  def is_empty(self):
    return not self.in_stack and not self.out_stack

# Демонстрация работы
q = QueueWithStacks()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)

print(q.dequeue()) # -> 1. out_stack был пуст, элементы [1, 2, 3] переложились
print(q.peek())    # -> 2. out_stack не пуст, просто смотрим на вершину
print(q.dequeue()) # -> 2. out_stack не пуст, извлекаем