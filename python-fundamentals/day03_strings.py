# Day 3 (Dec 8, 2026): strings, indexing, slicing, methods, f-strings
word = input("type the word:")
print(word[0], word[-1], len(word), sep="|")          # first | last | length

print(word[::-1], word[::-1] == word)                  # reversed, palindrome check

full = input("enter the full name :")
print(full.split()[0])                                 # first name

sent = input("type a sentence:")
print(sent.upper(), sent.lower().count("a"), len(sent.strip()))

num = input("enter a 6 digit number:")
print(num[0:3], num[3:], num[2:4], sep="\n")

print(f"{word}-{word}-{word}")

name = input("name:"); year = input("year of birth:")
print(f"Hi {name}, you are {2026 - int(year)} years old")

print(f"{word[:3].upper()} ({len(word)})")             # assessment Q7
