# Day 6 - lists (indexing, slicing, methods, traversal)

# Ex1 print every item
n = [3, 6, 9, 12]
for i in n:
    print(i)

# Ex2 total and average
sums = 0
n = [72, 85, 90, 64]
for i in n:
    sums = sums + i
print(sums / len(n))   # 77.75

# Ex3 largest number: PENDING (redo with a 'biggest' variable starting at the first item)

# Ex4 count evens
n = [1, 2, 3, 4, 5, 6, 8]
count = 0
for i in n:
    if i % 2 == 0:
        count = count + 1
print(count)   # 4

# Ex5 squares with append
n = [1, 2, 3, 4, 5]
m = []
for i in n:
    m.append(i ** 2)
print(m)

# Ex6 debug: range(len(a) + 1) goes one index too far -> IndexError; use range(len(a))

# Assessment Q8: count numbers above the average
nums = [10, 20, 30, 40]
sums = 0
for i in nums:
    sums = sums + i
avg = sums / len(nums)
count = 0
for i in nums:
    if i > avg:
        count = count + 1
print(count)   # 2
