from datetime import datetime, date

day, month = map(int, input("Введіть дату народження (день і місяць, через пробіл): ").split())
current_year = date.today().year
filename = "birthday_days.txt"

with open(filename, "w", encoding="utf-8") as file:
    file.write(f"Date: {day:02d}.{month:02d}\n\n")
    for year in range(current_year, current_year + 20):
        try:
            birthday = date(year, month, day)
            weekday = birthday.strftime("%A")
            file.write(f"{birthday.strftime('%d.%m.%Y')} — {weekday}\n")
        except ValueError:
            file.write(f"{day:02d}.{month:02d}.{year} — Invalid date\n")

print(f"Готово! Результат записано у файл: {filename}")
