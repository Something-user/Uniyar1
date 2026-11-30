import shutil
import os
from pathlib import Path



while True:
    input_path = input("Введите путь до нужного архива: \n")
    archive_path = Path(input_path.strip('"'))
    output_path = archive_path.parent / "output"

    try:
        shutil.unpack_archive(archive_path, "output")
        print(f"Архив успешно распакован")
        break
    except (shutil.ReadError, OSError):
        print("Ошибка: файл не является архивом или формат не поддерживается.")

sum_sizes = 0

for dirpath, dirnames, filenames in os.walk(output_path):
    for file in filenames:
        filepath = Path(dirpath) / file
        size_file = os.path.getsize(filepath)
        sum_sizes += size_file

shutil.rmtree(output_path)

sum_size_in_Kb = sum_sizes / 1024
print(f"Суммарный размер файлов: {sum_sizes} байт")
print(f"Суммарный размер файлов: {sum_size_in_Kb} Килобайт")
