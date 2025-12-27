# int = 1
# str = "привет"
# while int < 11:
#     print(str) 
#     int += 1

# Задача 2
# cost = 20
# All = 110

# while(All >= cost):
#     All -= cost
#     print("Успешная покупка")

# print(f"У вас осталось {All} рублей")

# Задача 3

# random_number = 10
# input_number = int(input("Угадай какое число я загадал: "))
# while(input_number != random_number):
#     print("Не угадал")
#     if random_number > input_number:
#         print("Твое число меньше!")
#     elif random_number < input_number:
#         print("Твое число больше!")
#     input_number = int(input("Попробуй еще раз: "))
# print("Ура ты угадал")
# Цикл for
number = int(input("Введите число: "))
summa = 1 
for g in range(1, number + 1):
    summa *= g

print(f"Сумма чисел от 1 до {number} = {summa} ")





