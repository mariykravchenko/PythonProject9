import datetime
import random

def greet_user(name):
    print(f"Привіт, {name}! Радий тебе бачити 😊")

def answer_request(request):
    if request.lower() == "час":
        now = datetime.datetime.now()
        return f"Зараз {now.strftime('%H:%M:%S')}."
    elif request.lower() == "дата":
        today = datetime.date.today()
        return f"Сьогодні {today.strftime('%d.%m.%Y')}."
    elif request.lower() == "жарт":
        jokes = [
            "Python настільки дружній, що навіть змії ним користуються.",
            "Чому програмісти люблять темну тему? Бо світло приваблює баги!",
            "Код без помилок — це як єдиноріг. Всі чули, але ніхто не бачив."
        ]
        return random.choice(jokes)
    else:
        return "Вибач, я ще не знаю відповіді на цей запит."

def print_tree():
    tree = {
        "Dir_1": {
            "file_1": None,
            "Dir_2": {
                "file_2": None,
                "file_3": None
            },
            "Dir_3": {
                "file_4": None
            }
        }
    }

    def show(node, indent=0):
        for key, value in node.items():
            print("    " * indent + key + (":" if isinstance(value, dict) else ""))
            if isinstance(value, dict):
                show(value, indent + 1)

    print("\nСтруктура файлів:")
    show(tree)

user_name = input("Введи своє ім'я: ")
greet_user(user_name)

print("Можеш задати запит: 'час', 'дата', 'жарт', 'дерево'")
for i in range(10):
    req = input("Твій запит: ")
    if req.lower() == "дерево":
        print_tree()
    else:
        print(answer_request(req))