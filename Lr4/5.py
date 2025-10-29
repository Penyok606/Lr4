def decodeString(s: str) -> str:
    stack = []
    current_num = 0
    current_str = ""

    for ch in s:
        if ch.isdigit():
            # якщо цифра, формуємо повне число (наприклад, 10, 25 тощо)
            current_num = current_num * 10 + int(ch)
        elif ch == '[':
            # зберігаємо поточний стан і очищаємо для нової секції
            stack.append((current_str, current_num))
            current_str = ""
            current_num = 0
        elif ch == ']':
            # закінчуємо блок: дістаємо зі стека і формуємо повторення
            prev_str, num = stack.pop()
            current_str = prev_str + current_str * num
        else:
            # звичайна літера
            current_str += ch

    return current_str
print(decodeString("3[a]2[bc]"))      # 👉 "aaabcbc"
print(decodeString("3[a2[c]]"))       # 👉 "accaccacc"
print(decodeString("2[abc]3[cd]ef"))  # 👉 "abcabccdcdcdef"
