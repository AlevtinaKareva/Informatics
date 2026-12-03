#массив
a = [1, 2, 3]
b = ['abs', 'd']
print(a + b)
if 1 in a:
    print(a + b)
#count, append, insert, extend, pop, index

#лист
class Box:
 def __init__ (self,cat = None):
 self.cat = cat
 self.nextcat = None
class LinkedList:
 def __init__(self):
 self.head = None
 def contains(self, cat):
 lastbox = self.head
 while (lastbox):
 if cat == lastbox.cat:
 return True
 else:
 lastbox = lastbox.nextcat
 return False
 def addToEnd(self, newcat):
 newbox = Box(newcat)
 if self.head is None:
 self.head = newbox
 return
 lastbox = self.head
 while (lastbox.nextcat):
 lastbox = lastbox.nextcat
 lastbox.nextcat = newbox
 def get(self, catIndex):
 lastbox = self.head
 boxIndex = 0
 while boxIndex <= catIndex:
 if boxIndex == catIndex:
 return lastbox.cat
 boxIndex = boxIndex + 1
 lastbox = lastbox.nextcat
 def removeBox(self,rmcat):
 headcat = self.head
 if headcat is not None:
 if headcat.cat==rmcat:
 self.head = headcat.nextcat
 headcat = None
 return
 while headcat is not None:
 if headcat.cat==rmcat:
 break
 lastcat = headcat
 headcat = headcat.nextcat
 if headcat == None:
 return
 lastcat.nextcat = headcat.nextcat
 headcat = None
 def LLprint(self):
 currentCat = self.head
 print("LINKED LIST")
 print("-----")
 i = 0
 while currentCat is not None:
 print (str(i) + ": " + str(currentCat.cat))
 i += 1
 currentCat = currentCat.nextcat
 print("-----")

#стек
class Stack:
def __init__(self):
    self.items = []
def push(self, item):
 """Добавление элемента на вершину стека"""
    self.items.append(item)
def pop(self):
 """Удаление и возврат верхнего элемента"""
    if not self.is_empty():
        return self.items.pop()
    raise IndexError("pop from empty stack")
def peek(self):
 """Просмотр верхнего элемента без удаления"""
    if not self.is_empty():
        return self.items[-1]
    raise IndexError("peek from empty stack")
def is_empty(self):
 """Проверка на пустоту"""
    return len(self.items) == 0
def size(self):
 """Размер стека"""
    return len(self.items)
def __str__(self):
    return f"Stack({self.items})"


#очередь
class Queue:
 def __init__(self):
 self.items = []
 def enqueue(self, item):
 """Добавление элемента в конец очереди"""
 self.items.append(item)
 def dequeue(self):
 """Удаление и возврат первого элемента"""
 if not self.is_empty():
 return self.items.pop(0)
 raise IndexError("dequeue from empty queue")
 def front(self):
 """Просмотр первого элемента без удаления"""
 if not self.is_empty():
 return self.items[0]
 raise IndexError("front from empty queue")
 def is_empty(self):
 """Проверка на пустоту"""
 return len(self.items) == 0
 def size(self):
 """Размер очереди"""
 return len(self.items)
 def __str__(self):
 return f"Queue({self.items})"