import random
number = random.randint(1, 10)
tries = 3
while tries > 0:
    user = int(input("Введи число від 1 до 10: "))
    if user == number:
        print("Ти вгадав!")
        break
    if user > number:
        print("Менше")
    if user < number:
        print("Більше")
    tries = tries - 1
if tries == 0:
    print("Спроби закінчились")
    print("Загадане число було:", number)