# Day 8 - functions (def, parameters, return, defaults, scope)

def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

def count_even(nums):
    count = 0
    for i in nums:
        if i % 2 == 0:
            count = count + 1
    return count

def average(nums):
    sums = 0
    for i in nums:
        sums = sums + i
    return sums / len(nums)

def count_vowels(s):
    count = 0
    n = s.lower()
    for i in list(n):
        if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
            count = count + 1
    return count

# PENDING fixes: is_prime (use n % i, decide after loop, False for 0/1),
# reverse_string (build new string rev = ch + rev), stats (return smallest first),
# largest(nums) with best = nums[0] (skipped).
# Debug: print vs return -> total = add(2,3) gives None when add only prints; fix: return a + b.
