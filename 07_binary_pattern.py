row = 5

# Binary Pattern
for i in range(row):
    start = 0 if i % 2 == 0 else 1
    for j in range(i + 1):
        print(start, end="")
        start = 1 - start
    print()
