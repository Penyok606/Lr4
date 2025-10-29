def evalRPN(tokens):
    stack = []

    for token in tokens:
        if token in ['+', '-', '*', '/']:
            b = stack.pop()  # другий операнд
            a = stack.pop()  # перший операнд

            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                # Ділення з усіканням до нуля (як у задачі)
                stack.append(int(a / b))
        else:
            stack.append(int(token))

    return stack[0]
print(evalRPN(["2","1","+","3","*"]))  
# ((2 + 1) * 3) = 9

print(evalRPN(["4","13","5","/","+"]))  
# (4 + (13 / 5)) = 6

print(evalRPN(["10","6","9","3","+","-11","*","/","*","17","+","5","+"]))  
# = 22
