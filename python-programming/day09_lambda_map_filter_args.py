# Day 9: lambda, map, filter, *args, **kwargs (Dec 15-16, 2026)
double = lambda x: x * 2
bigger = lambda a, b: max(a, b)
print(sorted(["pear", "fig", "banana", "kiwi"], key=lambda w: len(w)))

nums = [5, 12, 7, 20, 3]
print(list(map(lambda n: n + 1, nums)))
print(list(filter(lambda n: n > 6, nums)))
print(list(map(lambda a: a * 2, filter(lambda n: n > 6, nums))))

def total(*args):
    sums = 0
    for i in args:
        sums += i
    return sums

def intro(**kwargs):
    for key in kwargs:
        print(key, "->", kwargs[key])

def describe(name, *hobbies, **info):
    print(name, hobbies, info)

def count_args(*args):
    return len(args)          # simpler than counting in a loop

def squares_of_odds(nums):
    return list(map(lambda m: m ** 2, filter(lambda m: m % 2 == 1, nums)))

# PENDING FIX: biggest(*args) - new number must replace best when it is GREATER.
def biggest(*args):
    best = args[0]
    for x in args:
        if x > best:
            best = x
    return best
