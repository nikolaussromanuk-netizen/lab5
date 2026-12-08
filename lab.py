import re
import csv


def task1():
    print("--------- 1 Задание -----------\n")
    with open("task1-en.txt", 'r') as f:
        text = f.read()

    ans1 = re.findall(r'\b\w*e\b', text)
    ans2 = re.findall(r'\([0-9]+\)', text)
    print(len(ans1))
    #print(ans1)
    print(ans2)
    print()


def task2():
    print("--------- 2 Задание -----------\n")
    with open("task2.html", 'r') as f:
        text = f.read()
    a = re.findall(r'[1-9][0-9]*px', text)
    b = re.findall(r'[1-9][0-9]*x[1-9][0-9]*', text)
    print(a,b)
    print()


def task3():
    print("--------- 3 Задание -----------\n")
    with open('task3.txt', 'r') as f:
        text = f.read()

    sites = re.findall(r'https?://\S+', text)
    emails = re.findall(r'\w+@\w+.\S+', text)
    dates = re.findall(r'[0-9]+-[0-9]+-[0-9]+', text)
    names = re.findall(r'[A-Z][a-z]+', text)
    ids = re.findall(r' [1-9][0-9]* ', text)

    n = len(ids)

    with open('task3.csv', 'a', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['ID', 'Фамилия', 'Электронная почта', 'Дата регистрации', 'Сайт'])
        for i in range(n):
            w.writerow([*ids[i].split(), names[i], emails[i], dates[i], sites[i]])
    print('Решение добавлено в файлы')


def task4():
    print("--------- 4 Задание -----------\n")
    with open('task_add.txt', 'r') as f:
        text = f.read()

    dates1 = re.findall(
        r'(?<![a-zA-Z0-9])\d{2}[./-]\d{2}[./-]\d{4}(?![a-zA-Z0-9])',
        text
    )
    dates2 = re.findall(
        r'(?<![a-zA-Z0-9])\d{4}[./-]\d{2}[./-]\d{2}(?![a-zA-Z0-9])',
        text
    )
    dates = dates1 + dates2


    numberes = re.findall(
        r'(?<![a-zA-Z0-9])\+\d[\d\-()]{9,18}\d(?![a-zA-Z0-9])',
        text
    )

    files = re.findall(
        r'(?<![a-zA-Z0-9])[a-zA-Z0-9_\-\(\)]+\.(?!\d{2})[a-zA-Z0-9]{1,10}(?![a-zA-Z0-9])',
        text
    )


    print('Даты:', dates)
    print('Номера телефонов:', numberes)
    print('Файлы:', files)


if __name__ == "__main__":
    task1()
    task2()
    task3()
    task4()