from collections import deque
from copy import deepcopy
class Queue:
    def __init__(self,pairs: list|dict = None):
        if pairs is None:
            self.pairs = []
        else:
            self.pairs = deque(pairs)

    def add(self,item):
        res = deepcopy(self.pairs)
        for i in self.pairs:
            if i[0] == item[0]:
                res.remove(i)
        self.pairs = res
        self.pairs.append(item)

    def pop(self):
        if len(self.pairs)==0:
            raise KeyError("Очередь пуста")
        return self.pairs.popleft()


    def __len__(self):
        return len(list(self.pairs))

    def __repr__(self):
        self.pairs = list(self.pairs)
        return f'Queue({str(self.pairs)})'

# INPUT DATA:

# TEST_1:
queue = Queue()

queue.add(('one', 1))
queue.add(('two', 2))
print(queue)

# TEST_2:
queue = Queue([('one', 1)])

queue.add(('two', 2))
print(queue.pop())
print(queue.pop())
print(queue)

# TEST_3:
queue = Queue({'one': 1, 'two': 2})

print(len(queue))
queue.add(('three', 1))
print(len(queue))

# TEST_4:
queue = Queue()

queue.add(('one', 1))
queue.add(('two', 2))
print(queue)
queue.add(('one', 10))
print(queue)
