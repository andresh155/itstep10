def select_task():
    task = input("виберіть задавдання: 1-6 ")
    match task:
        case "1":
            task1()
        case "2":
            task2()
        case "3":
            task3()
        case "4":
            task4()
        case "5":
            task5()
        case "6":
            task6()
        case "exit":
            exit()
        case _:
            print("невірний вибір, спробуйте ще раз")
            select_task()
def task1():
    n1 = int(input("введіть довжину: "))
    n2 = int(input("введіть ширину: "))
    for i in range(n2):
        print("*" * n1)

def task2():
        match int(input("1.квадрат 2. прямокутник ")):
            case 1:
                n1 = int(input("введіть довжинусторону квадрата: "))
                h1 = input("введіть символ: ")
                for i in range(n1):
                    print(h1 * n1)
            case 2:
                n1 = int(input("введіть довжину прямокутника: "))
                n2 = int(input("введіть ширину прямокутника: "))
                h1 = input("введіть символ: ")
                for i in range(n2):
                    print(h1 * n1)
            case _:
                print("невірний вибір")
def task3():
    n1 = int(input("введіть розмір сторони квадрата: "))
    for i in range(n1):
        if i == 0 or i == n1 - 1:
            print("*" * n1)
        else:
            print("*" + " " * (n1 - 2) + "*")
def task4():
    n1 = int(input("введіть довжину: "))
    n2 = int(input("введіть ширину: "))
    for i in range(n2):
        if i == 0 or i == n2 - 1:
            print("*" * n1)
        else:
            print("*" + " " * (n1 - 2) + "*")
def task5():
    n1 = int(input("введіть висоту трикутника: "))
    h1 = input("введіть символ: ")
    for i in range(1, n1 + 1):
        print(h1 * i)
def task6():
    n1 = int(input("введіть висоту трикутника: "))
    h1 = input("введіть символ: ")
    for i in range (1, n1+1):
        print(" " * (n1-i), ((h1*i)*2))
while True:
    select_task()