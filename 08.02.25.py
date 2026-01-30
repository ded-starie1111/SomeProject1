# import
import math
print(math.tau)

# from ... import ...
from math import tau
print(tau)

# import ... as ...
import math as matematika
print(matematika.tau)
'''
import time
sec = 1
while True:
    print(sec)
    time.sleep(1)
    sec += 1
'''
g = []
import random

for i in range(random.randint(2,10)):

    p = random.random()
    g.append(p)
print(p)
print(g)


'''
1. Написать функцию, которая будет высчитывать вероятность попадания стрелой в мишень.
Если стрелок стреляет с дистанции 80 фт, то сложность попадания не меняется
Вероятность попадания увеличивается на 10, если цель приближается на 10 фт, т.е:
80 фт - 0%
70 фт - +10%
60 фт - +20%
...
Стоит учитывать следующие нюансы:
- Стрелок не может попасть в мишень, если она стоит на расстоянии менее 10 футов.
2. (Под пиво или сок) Посмотреть видео на ютубе про случайность и псевдослучайность
3. Про модуль random почитать\посмотреть его особенности

'''
