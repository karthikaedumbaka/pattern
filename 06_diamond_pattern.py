row = 5

# Diamond Pattern
for i in range(row):
    for j in range(i + 1):
        print("*", end="")
    print()

for i in range(row - 2, -1, -1):
    for j in range(i + 1):
        print("*", end="")
    print()
