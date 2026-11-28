import re

def task1():
    with open("task1-en.txt", 'r') as f:
        text = f.read()

    ans1 = re.findall(r'\b\w*e\b', text)
    ans2 = re.findall(r'\([0-9]+\)', text)
    print(len(ans1))
    print(ans2)
    #print(ans1)



if __name__ == "__main__":
    task1()