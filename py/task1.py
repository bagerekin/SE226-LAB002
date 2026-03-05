num = int(input("Enter a positive integer greater than 1: "))

steps = 0
print(num, end="")

while num != 1:
    if num % 2 == 0:
        num = num // 2
    else:
        num = num * 3 + 1

    print(" →", num, end="")
    steps += 1

print("\nTotal steps:", steps)