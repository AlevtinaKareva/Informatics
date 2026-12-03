'''a = [[i for i in range(5)]for j in range(5)]
print(a)
'''
'''x = 5
y =5.0
print(f'x = {x*5}, y = {y}')'''

'''for i in range(0,5):
    print(i)
a = [3,4,5,7,8]
for obj in a:
    print(obj)
for i in range(0, 5, 2):
    print(i)'''
'''x = 0
while x < 5:
    print(x)
    x += 1
s = input()
ln = len(s)
mirror = True
pali = True
#['A', 'H', 'I', 'M', 'O', 'T', 'U', 'V', 'W', 'X', 'Y', '1', '8'] в себя
#['E', 'J', 'S', 'Z'], [3, L, 2, 5] в другие
for i in range(ln//2): #слева от середины
    if s[i] != s[-i-1]:
        pali = False #флаг
    if s[i] in ['A', 'H', 'I', 'M', 'O', 'T', 'U', 'V', 'W', 'X', 'Y', '1', '8']:
        if s[i] != s[-i-1]:
            mirror = False
    elif s[i] in ['E', 'J', 'S', 'Z']:
        if s[i] == 'E' and s[-i-1] != '3':
            mirror = False
        elif s[i] == 'J' and s[-i-1] != 'L':
            mirror = False
        elif s[i] == 'S' and s[-i-1] != '2':
            mirror = False
        elif s[i] == 'Z' and s[-i-1] != '5':
            mirror = False
    else:
        mirror = False
if ln%2 != 0:
    if s[ln//2] not in ['A', 'H', 'I', 'M', 'O', 'T', 'U', 'V', 'W', 'X', 'Y', '1', '8']: #в середине не зеркальный
        mirror = False
print(mirror, pali)

from func import *
x = func.area(a=3,b=4,c=5)'''
import numpy as np
import matplotlib.pyplot as plt
