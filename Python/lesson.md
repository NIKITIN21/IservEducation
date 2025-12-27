## Мой первый калькулятор:
```
print("Введите первое число: ")
numberA = int(input())
print("Введите второе число: ")
numberB = int(input())
print(f"Сумма чисел {numberA} и {numberB} равна {numberA + numberB}")
print(f"Разность чисел {numberA} и {numberB} равна {numberA - numberB}")
print(f"произведение чисел {numberA} и {numberB} равна {numberA * numberB}")
print(f"Частное чисел {numberA} и {numberB} равна {numberA / numberB}")
```
## Операторы сравнения
```
#Сравним переменные, используя все операторы 
a = 12 * 3
b = 18 * 2
print(a, b) # Вывод значений пременных
print("-" * 50)
print("a == b:", a == b)# равно
print("a != b:", a != b)# не равно
print("a < b:", a < b)# меньше 
print("a <= b:", a <= b)# меньше либо равно
print("a > b:", a > b)# больше
print("a >= b:", a >= b)# больше или равно
print("-" * 50)
print(a > 20 and b > 40)
print(a > 20 and b < 40)
print(a == 20 or b == 40)
print (not a < 20)
print (not a >  20)
```
## Операторы
```
and
or
not
```
## оператор деления
```
// - целочисленное
% - остаточное 
** - возведение в степень
```
##
```
age = int(input("Введите ваш возраст"))

if(age<18):
    print("Вы не соверненнолетний")
elif(age >= 18 and age <= 30):
    print("Вы подписаны на рассылку 'Повестка'")
else:
    print("Кайфуй")
```
## Практика с циклом WHILE
```
#Задача 1 работа с циклом while
userinput = 1
proizvedenie = 1

while userinput != 0:
proizvedenie *= userinput
userinput = int(input("Введите ваше число: "))

(f"Произведение ваших чисел равно: {proizvedenie}")
```
## Практика с циклом FOR
```
for i in range(1, 101):
    if (i % 3 == 0 or i % 5 == 0):
        print()
    else:
        print(i)
```
## Срезы строк
```
st = input("Введите текст: ")
a = int(input("Введите a: "))
b = int(input("Введите b: "))
print(st[a:b])
st = input("Введите текст: ")
ts = st[::-1]
if (st == ts):
     print("Вы ввели палиндром")
else:
     print("Вы ввели не палиндром")
st = input("Введите предложение со зп: ")
st = st.replace(",", "")
st = st.replace(".", "")
st = st.replace("!", "")
st = st.replace("?", "")
st = st.replace(":", "")
st = st.replace(";", "")
print("Отредактивный текст: ", st)
```
## задача 1 работа со списками
```
lst = ["apple", "banana", "cherry"]
lst.append("orange")
lst.insert(1,"lemon")
lst.remove("banana")
print(lst)
```
## библиотека math
```
import math
part_1_1 = math.cos(math.pi/3) + math.log2(16)
part_1_2 = sum([math.factorial(n) + 1 for n in range(0,4)])
part_1 = part_1_1 * part_1_2
part_2 = (math.sqrt(25) - abs(-5)) ** math.sin(math.pi/2)
part_3 = (3 ** 2 + 4 ** 2) / 5 * (math.tan(0) + 1)
result = part_1 + part_2 - part_3
print(result)
```

## черепаха
```
import turtle

screen = turtle.Screen()
screen.setup(600, 600)
screen.bgcolor("lightblue")
screen.title("Веселый смайлик - Изучаем Turtle")

t = turtle.Turtle()
t.speed(5)
t.width(3)
t.penup()
t.goto(0,-100)
t.pendown()
t.color("black", "yellow")
t.begin_fill()
t.circle(100)
t.end_fill()
t.penup()
t.goto(-40,30)
t.pendown()
t.color("black", "white")
t.begin_fill()
t.circle(20)
t.end_fill()
t.penup()
t.goto(-40, 40)
t.pendown()
t.color("black", "black")
t.begin_fill()
t.circle(10)
t.end_fill()
t.penup()
t.goto(40,30)
t.pendown()
t.color("black", "white")
t.begin_fill()
t.circle(20)
t.end_fill()
t.penup()
t.goto(40, 40)
t.pendown()
t.color("black", "black")
t.begin_fill()
t.circle(10)
t.end_fill()
t.penup()
t.goto(-60, 20)
t.pendown()
t.color("black")
t.width(5)
t.setheading(-60)
t.circle(70, 120)
t.hideturtle
screen.exitonclick()
```