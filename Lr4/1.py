def isValid(s: str) -> bool:
    stack = []  # Стек для відкритих дужок
    pairs = {')': '(', ']': '[', '}': '{'}  # Відповідності закриваючих дужок
    
    for ch in s:
        if ch in '([{':  # Якщо це відкрита дужка — кладемо в стек
            stack.append(ch)
        else:
            # Якщо стек порожній або не збігається пара — рядок невалідний
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()  # Знімаємо пару зі стека
    
    # Якщо після проходження рядка стек порожній — усі дужки збалансовані
    return not stack


# Приклади перевірки
print(isValid("()"))       # True
print(isValid("()[]{}"))   # True
print(isValid("(]"))       # False
print(isValid("([)]"))     # False
print(isValid("{[]}"))     # True