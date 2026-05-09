with open("uzbek.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

prefixes = ("A", "B", "C", "D", "a)", "b)", "s)", "d)")

# Обрабатываем строки
new_lines = []

for line in lines:
    stripped = line.lstrip()

    for prefix in prefixes:
        if stripped.startswith(prefix):
            stripped = stripped[len(prefix):].lstrip()
            break

    new_lines.append(stripped)

# Перезаписываем файл
with open("text.txt", "w", encoding="utf-8") as file:
    file.writelines(new_lines)

print("Готово")