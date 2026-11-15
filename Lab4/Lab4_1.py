counter = 0
cods = dict()
keys = cods.keys()



with open("access.log", "r") as file:
    for string in file.readlines():
        list_log = string.split()

        if list_log[-2] in keys:
            cods[list_log[-2]].add(int(list_log[-1]))
        else:
            cods[list_log[-2]] = cods.get(list_log[-2], {int(list_log[-1])})

        print(string[:-1])
        print(list_log)
        if int(list_log[-2]) > 400:
            counter += 1
        print(list_log[3][1:])
        print()


for cod in keys:
    print(f"Средний размер для {cod}: {sum(cods[cod]) / len(cods[cod]):.2f}")
print(counter)
