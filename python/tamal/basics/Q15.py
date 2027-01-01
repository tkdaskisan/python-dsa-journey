# Question 15
# Level 2

# Question: Write a program that computes the value of a+aa+aaa+aaaa with a given digit as the value of a. Suppose the following input is supplied to the program: 9 Then the output should be: 11106


#my own way
number_input = int(input())

result = number_input + 11 * number_input + 111 * number_input + 1111 * number_input

print(result)

#learning way
a = input().strip()
result = int(a) + int(a * 2) + int(a * 3) + int(a * 4)
print(result)
