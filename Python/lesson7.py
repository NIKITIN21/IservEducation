def welcome(user_name, current_hour):
    if current_hour < 0 or current_hour > 24:
        print(f"{user_name}, вы живёте по другому времени")
    elif current_hour > 22 or current_hour < 4:
        print(f"Доброй ночи, {user_name}")
    elif current_hour >= 4 and current_hour < 12:
        print(f"Доброе утро, {user_name}")
    elif current_hour >= 12 and current_hour < 16:
        print(f"Добрый день, {user_name}")
    else:
        print(f"Добрый вечер, {user_name}")

def summ(numberList):
    summa = 0
    for i in range(len(numberList)):
        summa += numberList[i]
    return summa

def minimum(a, b):
    if a < b:
        return a 
    else:
        return b

def sum_range_numbers(countNumbers):
    return summ(range(countNumbers + 1))


def maximum(a, b):
    if a < b:
        return b 
    else:
        return a

def fact(n):
    
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(fact(4))
