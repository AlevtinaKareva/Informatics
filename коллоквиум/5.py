class Box:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def addToEnd(self, data):
        new_box = Box(data)
        if not self.head:  # Если список пуст
            self.head = new_box
            return

        # Идем до конца (пока есть next)
        current = self.head
        while current.next:
            current = current.next
        current.next = new_box

    def contains(self, data):
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False

    def get(self, index):
        current, i = self.head, 0
        while current and i < index:
            current = current.next
            i += 1
        return current.data if current else None

    def removeBox(self, data):
        # Если удаляем голову
        if self.head and self.head.data == data:
            self.head = self.head.next
            return True

        # Ищем элемент в середине/конце
        current = self.head
        while current and current.next:
            if current.next.data == data:
                current.next = current.next.next  # Перепрыгиваем через узел
                return True
            current = current.next
        return False

    def print_list(self):
        current = self.head
        while current:
            print(f"{current.data} -> ", end="")
            current = current.next
        print("None")

