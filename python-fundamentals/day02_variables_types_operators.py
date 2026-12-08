# Day 2 practice (Dec 7, 2026): variables, types, input, operators
name = "gautham"; college_year = 3; fav_subject = "python"
print(name, college_year, fav_subject, sep=" | ")

num = input("enter the number :")
print(int(num) * 2)
print(int(num) % 2 == 0)          # even check

a = int(input("num1 :")); b = int(input("num2 :"))
print("sum: ", a + b, "\ndifference: ", a - b, "\nproduct: ", a * b, "\nquotient: ", a / b)

m = int(input("min:"))
print(m // 60, "hours", m % 60, "min")

r = float(input("radius:"))
print("area of circle:", 3.14 * (r ** 2))
print(type(3.14 * (r ** 2)))     # float

d = int(input("give a 3 digit number : "))
print(d % 10, d // 10)

x = int(input("num1:")); y = int(input("num2:"))
print(x % y == 0)
age = int(input("Age: "))
print("Next year you will be", age + 1)   # Ex 6 fixed
