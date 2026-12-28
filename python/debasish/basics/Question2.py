#Question 2
#Level 1

#Question: Write a program which can compute the factorial of a given number. The results should be printed in a comma-separated sequence on a single line. Suppose the following input is supplied to the program: 8 Then the output should be: 40320


num = int(input("Enter a number to find Factorial: "))
factorial = 1
    
for i in range(0,num-1):
    factorial=factorial*(num-i)
    
print(factorial)
