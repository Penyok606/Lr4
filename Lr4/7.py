def longestValidParentheses(s: str) -> int:
    stack = [-1]  # початковий індекс для підрахунку довжини
    max_len = 0

    for i, ch in enumerate(s):
        if ch == '(':
            stack.append(i)
        else:
            stack.pop()  # знімаємо останню відкриту або базовий індекс
            if not stack:
                # якщо стек порожній — ставимо нову "базу"
                stack.append(i)
            else:
                # довжина поточного валідного підрядка
                max_len = max(max_len, i - stack[-1])
    return max_len
print(longestValidParentheses("(()"))      # 👉 2
print(longestValidParentheses(")()())"))   # 👉 4
print(longestValidParentheses(""))         # 👉 0
