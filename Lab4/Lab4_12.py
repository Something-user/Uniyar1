import re
from pathlib import Path

# Паттерн для нахождения кодов состояния и размеры ответов
pattern_code_status = re.compile(r'(\d{3})\s+(\d+)$')
pattern_datetime = re.compile(r'\d{2}/[A-Za-z]{3}/\d{4}:\d{2}:\d{2}:\d{2}')
pattern = re.compile(r'[45]{1}\d{2}')  # Паттерн для нахождения кодов ошибки


def division_string(data):
    result = list()

    for string in data:
        status_size = re.search(pattern_code_status, string)
        status = status_size.group(1)
        size = int(status_size.group(2))

        date = re.search(pattern_datetime, string)

        result.append([date.group(0), status, size])

    return result


def mean_size(data):
    sizes = dict()
    result = dict()
    for datetime, status, size in data:
        if status in sizes:
            sizes[status].add(size)
        else:
            sizes[status] = sizes.get(status, {size, })

    for datetime, status, size in data:
        result[status] = sum(sizes[status]) / len(sizes[status])
    return result


def count_errors(data):
    result = dict()
    for datetime, status, size in data:
        if re.fullmatch(pattern, status):
            result[status] = result.get(status, 0) + 1
    return result


def logs_in_time_range(data, string_on_file, min_date, max_date):
    result = list()
    for i in range(len(data)):
        datetime, status, size = data[i]
        if min_date <= datetime <= max_date:
            result.append(string_on_file[i])
    return result


while True:
    types = input("Введите путь до нужно файла: \n")
    file_path = Path(types.strip('"'))
    if file_path.is_dir():
        continue

    try:
        with open(file_path, "r", encoding="UTF-8") as file:
            strings_on_file = file.readlines()
            break
    except OSError:
        print("Проверьте введённный путь!!!\nПроверьте, что путь включает в себя файл")


datas = division_string(strings_on_file)
means_sizes = mean_size(datas)
counter_of_errors = count_errors(datas)


print("Введите дату и время в формате: "
      "день/месяц(сокращённый до первых 3-х букв)/ГГГГ:ЧЧ:ММ:СС")
min_date_in_range = input("Введите нижнюю границу даты и времени: ")
max_date_in_range = input("Введите верхнюю границу даты и времени: ")
min_date, max_date = min(min_date_in_range, max_date_in_range), max(
    min_date_in_range, max_date_in_range)

logs_in_range = logs_in_time_range(datas, strings_on_file, min_date, max_date)

with open("output.txt", "w", encoding="UTF-8") as out:
    out.write("Средний размер для каждого значения\n")
    for mean in means_sizes:
        out.write(f"{mean}: {means_sizes[mean]}\n")

    out.write('Количество ошибок\n')
    for counts in counter_of_errors:
        out.write(f"{counts}: {counter_of_errors[counts]}\n")

    out.write(f"Статистика в диапазоне от {min_date} до {max_date}\n")
    for log in logs_in_range:
        out.write(log)
