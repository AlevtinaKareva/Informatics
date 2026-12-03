class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

    def __repr__(self):
        return f"Node({self.key})"


class SplayTree:
    def __init__(self):
        self.root = None

    def _rotate_right(self, x):
        y = x.left
        x.left = y.right
        y.right = x
        return y

    def _rotate_left(self, x):
        y = x.right
        x.right = y.left
        y.left = x
        return y

    def _splay(self, x):
        """Перемещает узел x в корень дерева с помощью операций вращения."""
        while x != self.root:
            y = self.root

            if x == y.left:
                if y == self.root.left:
                    self._rotate_right(self.root)
                    return self.root
                else:
                    self._rotate_left(y)
                    self._rotate_right(self.root)
            else:
                if x == y.left:
                    self._rotate_left(y)
                    self._rotate_right(self.root)
                    return self.root
                else:
                    self._rotate_right(self.root)
                    self._rotate_left(self.root)
                    return self.root

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return

        self.splay(key)

        if self.root.key == key:
            return  # Ключ уже есть в дереве

        new_node = Node(key)
        if key < self.root.key:
            new_node.left = self.root.left
            new_node.right = self.root
            self.root.left = None
        else:
            new_node.right = self.root.right
            new_node.left = self.root
            self.root.right = None
        self.root = new_node

    def remove(self, key):
        self.splay(key)
        if self.root.key != key:
            raise ValueError("Key not found in tree")

        if self.root.left is None:
            self.root = self.root.right
        else:
            x = self.root.right
            self.root = self.root.left
            self.splay(key)  # После удаления корня снова делаем splay
            self.root.right = x

    def find_min(self):
        if self.root is None:
            return None
        self.splay(self.root.key)
        return self.root

    def find_max(self):
        if self.root is None:
            return None
        self.splay(self.root.key)
        return self.root

    def __repr__(self):
        return f"SplayTree({self.root})"
