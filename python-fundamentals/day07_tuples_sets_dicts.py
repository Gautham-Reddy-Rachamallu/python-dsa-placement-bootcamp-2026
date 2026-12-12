# Day 7 - tuples, sets, dictionaries

# Ex1 tuple + unpacking
n = (1, 3, 7)
a, b, c = n
print(a + b + c)
print(max(a, b, c))

# Ex2 unique count
nums = [4, 1, 4, 2, 1, 7]
print(len(set(nums)))   # 4

# Ex3 different letters (set; lower + remove spaces, store results back: strings are immutable)
sen = input("enter a sentence: ")
sen = sen.lower().replace(" ", "")
print(f"it has {len(set(sen))} different letters")

# Ex4 dict items (format pending: print(f"{k} is {v} years old"))
friends = {"gautham": 20, "ajeet": 21, "vedant": 19}
for k, v in friends.items():
    print(f"{k} is {v} years old")

# Ex5 letter counting pattern
word = input("enter the word:")
pattern = {}
for c in word:
    pattern[c] = pattern.get(c, 0) + 1
print(pattern)

# Ex6 KeyError fix two ways
d = {"a": 1}
print(d.get("b", 0))
print("b" in d)

# Phase 1 Q10 prime
num = int(input("enter a number:"))
is_prime = True
if num <= 1:
    is_prime = False
else:
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
print("Prime" if is_prime else "not prime")
