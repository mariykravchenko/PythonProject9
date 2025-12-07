import os

filename = input("Введіть назву файлу: ")

if os.path.exists(filename):
    print("Файл знайдено. Дані будуть дописані.")
else:
    print("Файл не знайдено. Він буде створений.")

print("Вводьте текст. Для завершення напишіть: exit")

with open(filename, "a", encoding="utf-8") as file:
    while True:
        text = input()
        if text.lower() == "exit":
            print("Дані збережено. Роботу завершено.")
            break
        file.write(text + "\n")