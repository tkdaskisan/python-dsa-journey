num = int(input("Enter a number to find Factorial: "))
factorial = num
if num > 1:
    while num > 1:
        factorial = factorial * (num - 1)
        num = num - 1
else:
    factorial = 1

print(factorial)