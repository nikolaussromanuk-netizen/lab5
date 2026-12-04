import re

def task1():
    with open("task1-en.txt", 'r') as f:
        text = f.read()

    ans1 = re.findall(r'\b\w*e\b', text)
    ans2 = re.findall(r'\([0-9]+\)', text)
    print(len(ans1))
    print(ans2)
    #print(ans1)


def task2():
    with open("task2.html", 'r') as f:
        text = f.read()
    a = re.findall(r'[1-9][0-9]*px', text)
    b = re.findall(r'[1-9][0-9]*x[1-9][0-9]*', text)
    print(a,b)


if __name__ == "__main__":
    task1()
    task2()