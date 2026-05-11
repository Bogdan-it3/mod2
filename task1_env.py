import os

# Зчитуємо змінну середовища MY_SURNAME
surname = os.environ.get("MY_SURNAME")

if surname:
    print(f"\033[32mЗмінна MY_SURNAME знайдена:\033[0m \033[33m{surname}\033[0m")
else:
    print("\033[31mПомилка: змінна середовища MY_SURNAME відсутня!\033[0m")
