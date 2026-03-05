n = int(input("Enter a number between 3 and 9: "))

while n < 3 or n > 9:
    n = int(input("Invalid input. Enter a number between 3 and 9: "))

# Top half
for i in range(1, n + 1):
    print("*" * i)

# Bottom half
for i in range(n - 1, 0, -1):
    print("*" * i)