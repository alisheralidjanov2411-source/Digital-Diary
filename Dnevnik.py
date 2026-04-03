from datetime import datetime

print("---Мой личный дневник---")
entry = input("Как прошел твой день?")
current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("diary.txt", "a", encoding="utf-8") as file:
    file.write(f"[{current_time}] {entry}\n")

print("Запись добавлена в дневник!")