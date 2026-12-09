# Day 4 (Dec 9, 2026): if / elif / else, logical operators, nested conditions
num = int(input("enter a number:"))
if num > 0: print("positive")
elif num < 0: print("negative")
else: print("zero")

year = int(input("enter the year:"))
if year > 2026: print("invalid")
else: print("age:", 2026 - year)

mark = int(input("enter the mark:"))
if mark > 100 or mark < 0: print("invalid")
elif mark >= 40: print("pass")
else: print("fail")

a = int(input()); b = int(input()); c = int(input())
if a <= b and c <= b: print(b)       # <= fixes the 5,5,3 tie bug
elif b <= a and c <= a: print(a)
else: print(c)

n = int(input("enter the number:"))
print("even" if n % 2 == 0 else "odd")
print("divisible by 5" if n % 5 == 0 else "not divisible by 5")

age = int(input("enter the age:"))
if 0 <= age <= 121:
    if age < 13: print("child")
    elif 13 <= age <= 19: print("teen")
    elif 20 <= age <= 59: print("adult")
    else: print("senior")
else:
    print("not possible to live")

year = int(input("enter the year:"))
if year % 4 == 0 and not (year % 100 == 0): print("leap year")
elif year % 400 == 0: print("leap year")
else: print("not leap year")

user = input("user:"); pw = input("password:")
print("login ok" if user == "admin" and pw == "1234" else "denied")

c = input("character:")
if c.isalpha():
    print("vowel" if c.lower() in "aeiou" else "consonant")
else:
    print("not a letter")
