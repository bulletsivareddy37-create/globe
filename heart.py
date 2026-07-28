n = int (input())

# Upper Part
for i in range(n // 2, n, 2):

    # Left spaces
    for j in range(1, n - i, 2):
        print(" ", end="")

    # Left stars
    for j in range(i):
        print("*", end="")

    # Middle spaces
    for j in range(n - i):
        print(" ", end="")

    # Right stars
    for j in range(i):
        print("*", end="")

    print()

# Lower Part
for i in range(n, 0, -1):

    # Leading spaces
    for j in range(n - i):
        print(" ", end="")

    # Stars
    for j in range(2 * i - 1):
        print("*", end="")

    print()