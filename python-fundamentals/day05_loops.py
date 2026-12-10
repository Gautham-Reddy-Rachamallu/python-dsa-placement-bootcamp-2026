# Day 5 - loops (for, while, range, break, continue, nested)

# 1. digit counter (0 has 1 digit)
num = int(input("enter the number:"))
count = 0
if num == 0:
    count = 1
while num > 0:
    num = num // 10
    count = count + 1
print(count)

# 2. multiplication table
n = int(input("enter the number:"))
for i in range(1, 11):
    print(f"{n}x{i}={n*i}")

# 3. factorial
n = int(input("enter the number:"))
i = 1
fac = 1
while i <= n:
    fac = i * fac
    i = i + 1
print(f"{n}! gives {fac}")

# 4. star triangle
for i in range(4):
    for j in range(i + 1):
        print("*", end="")
    print()

# 5. reverse digits (printed)
num = int(input("enter the number:"))
while num > 0:
    print(num % 10, end="")
    num = num // 10

# 6. prime check (flag variable; decide AFTER the loop)
num = int(input("enter the number:"))
if num <= 1:
    print("not prime")
else:
    is_prime = True
    i = 2
    while i <= num - 1:
        if num % i == 0:
            is_prime = False
            break
        i = i + 1
    if is_prime:
        print("prime")
    else:
        print("not prime")

# 7. sum of digits (assessment Q8)
num = int(input("enter the number:"))
sums = 0
while num > 0:
    i = num % 10
    num = num // 10
    sums = sums + i
print(sums)
