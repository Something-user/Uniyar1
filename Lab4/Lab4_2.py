import shutil
import os
from pathlib import Path


archive_path = 'my_project.zip'

try:
    shutil.unpack_archive(archive_path)
    print(f"Архив успешно распакован")
except shutil.ReadError:
    print("Ошибка: файл не является архивом или формат не поддерживается.")

sum_sizes = 0

for dirpath, dirnames, filenames in os.walk('my_project'):
    for file in filenames:
        filepath = Path(dirpath) / file
        size_file = os.path.getsize(filepath)
        sum_sizes += size_file

sum_size_in_Kb = sum_sizes/1024
print(f"Суммарный размер файлов: {sum_sizes} байт")
print(f"Суммарный размер файлов: {sum_size_in_Kb} Килобайт")