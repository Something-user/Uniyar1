import shutil
import os
from pathlib import Path

output = Path("output")
output.mkdir(exist_ok=True)

while True:
    types = input("Введите путь до нужного архива: \n")
    archive_path = Path(types.strip('"'))
    if archive_path.is_dir():
        continue

    try:
        shutil.unpack_archive(archive_path, "output")
        print(f"Архив успешно распакован")
        break
    except (shutil.ReadError, OSError):
        print("Ошибка: файл не является архивом или формат не поддерживается.")

sum_sizes = 0

for dirpath, dirnames, filenames in os.walk(output):
    for file in filenames:
        filepath = Path(dirpath) / file
        size_file = os.path.getsize(filepath)
        sum_sizes += size_file

shutil.rmtree(output)

sum_size_in_Kb = sum_sizes / 1024
print(f"Суммарный размер файлов: {sum_sizes} байт")
print(f"Суммарный размер файлов: {sum_size_in_Kb} Килобайт")
