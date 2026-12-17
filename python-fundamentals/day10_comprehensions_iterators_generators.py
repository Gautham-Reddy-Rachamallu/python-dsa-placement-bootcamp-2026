# Day 10: comprehensions, iterators, generators (Dec 16-17, 2026)
nums = [3, 8, 5, 12, 7]
print([n + 5 for n in nums])
print([n for n in nums if n > 4])
print([n ** 2 for n in nums if n % 2 == 1])
print([int(n) for n in ["3", "10", "7"]])
print([len(w) for w in ["a", "bb", "ccc"]])        # build the list, no append inside
print([w for w in ["tree", "sun", "garden", "pen"] if len(w) > 3])

it = iter("cat")
print(next(it), next(it), next(it))                 # a 4th next(it) raises StopIteration

def count_up(n):
    i = 1
    while i <= n:
        yield i
        i += 1

def evens(n):
    i = 2
    while i <= n:
        yield i
        i += 2                                      # no if needed

def squares(n):
    for i in range(1, n + 1):
        yield i ** 2

print(list((x ** 3 for x in range(1, 5))))          # generator expression -> [1, 8, 27, 64]
