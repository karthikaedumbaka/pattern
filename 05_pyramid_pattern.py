row = 5

# Pyramid Pattern
for i in range(row):
    for space in range(row - i - 1):
        print("-", end="")
    for star in range(i * 2 + 1):
        print("*", end="")
    print()
