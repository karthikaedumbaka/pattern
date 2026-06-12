row = 5
col = 5

# Reverse Star Pattern
for i in range(row):
    for j in range(col - i):
        print("* ", end="")
    print()
