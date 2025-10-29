class MinStack:
    def __init__(self):
        self.stack = []      # основний стек
        self.min_stack = []  # стек для мінімумів

    def push(self, val: int) -> None:
        self.stack.append(val)
        # якщо стек мінімумів порожній або val <= поточний мінімум
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
        else:
            # повторюємо останній мінімум, щоб зберігати O(1)
            self.min_stack.append(self.min_stack[-1])

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
    
minStack = MinStack()
minStack.push(-2)
minStack.push(0)
minStack.push(-3)
print(minStack.getMin())  # 👉 -3
minStack.pop()
print(minStack.top())     # 👉 0
print(minStack.getMin())  # 👉 -2
