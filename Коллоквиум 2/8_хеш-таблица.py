class Node:
    """Узел связного списка для цепочки"""
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

class HashTable:
    """Хеш-таблица с отдельной цепочкой для разрешения коллизий"""
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.size = 0
        # Массив «корзин», каждая ячейка — узел связанного списка
        self.table = [None] * self.capacity

    def _hash(self, key):
        """Хеш-функция: возвращает индекс"""
        return hash(key) % self.capacity

    def insert(self, key, value):
        """Вставляет пару ключ-значение"""
        index = self._hash(key)
        node = self.table[index]

        # Если ключ уже есть, обновляем значение
        while node:
            if node.key == key:
                node.value = value
                return
            node = node.next

        # Иначе добавляем новый узел в начало списка
        new_node = Node(key, value)
        new_node.next = self.table[index]
        self.table[index] = new_node
        self.size += 1

    def get(self, key):
        """Возвращает значение по ключу"""
        index = self._hash(key)
        node = self.table[index]

        while node:
            if node.key == key:
                return node.value
            node = node.next
        raise KeyError(f"Ключ '{key}' не найден")

    def delete(self, key):
        """Удаляет пару ключ-значение"""
        index = self._hash(key)
        node = self.table[index]

        prev = None
        while node:
            if node.key == key:
                if prev:
                    prev.next = node.next
                else:
                    self.table[index] = node.next
                self.size -= 1
                return
            prev = node
            node = node.next
        raise KeyError(f"Ключ '{key}' не найден")

    def __len__(self):
        return self.size

    def __repr__(self):
        items =
        for i in range(self.capacity):
            node = self.table[i]
            chain =
            while node:
                chain.append(f"{node.key}: {node.value}")
                node = node.next
            items.append(" -> ".join(chain))
        return "{[" + ", ".join(items) + "]}"

# Пример использования
ht = HashTable(5)
ht.insert("apple", 100)
ht.insert("banana", 200)
ht.insert("grape", 300)

print(ht.get("banana"))  # 200
ht.delete("apple")
print(ht.get("apple"))  # KeyError
