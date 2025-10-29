class MyQueue:
    def __init__(self):
        self.stack_in = []   # стек для вставки
        self.stack_out = []  # стек для видалення

    def push(self, x: int) -> None:
        # додаємо в кінець черги (верх stack_in)
        self.stack_in.append(x)

    def pop(self) -> int:
        # якщо stack_out порожній — переміщуємо все зі stack_in
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        return self.stack_out.pop()  # знімаємо верхній елемент (початок черги)

    def peek(self) -> int:
        # забезпечуємо, щоб stack_out містив актуальні дані
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        return self.stack_out[-1]  # дивимось верхній елемент (початок черги)

    def empty(self) -> bool:
        # черга порожня, якщо обидва стеки порожні
        return not self.stack_in and not self.stack_out
myQueue = MyQueue()
myQueue.push(1)   # queue: [1]
myQueue.push(2)   # queue: [1, 2]
print(myQueue.peek())  # 👉 1
print(myQueue.pop())   # 👉 1
print(myQueue.empty()) # 👉 False
