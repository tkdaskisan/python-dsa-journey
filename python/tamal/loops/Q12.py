# Q12
# Level 2

# Question: Write a program which will find all such numbers between 1000 and 3000 (both included) such that each digit of the number is an even number. The numbers obtained should be printed in a comma-separated sequence on a single line.

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.

# my own way
list_of_evendigit_num = []
# for num in range(1000,3001):
#     if num % 2 == 0:
#         flag = len(str(num))
#         for digit in str(num):
#             if int(digit) % 2 == 0:
#                 flag -= 1
#             if flag == 0:
#                 list_of_evendigit_num.append(num)

 


#learned way
for num in range(1000,3001,2):
    for digit in str(num):
        if int(digit) % 2 != 0:
            break
    else:
        list_of_evendigit_num.append(num)

print(",".join([str(x) for x in list_of_evendigit_num]))