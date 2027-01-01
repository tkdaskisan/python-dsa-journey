# Question 11
# Level 2

# Question: Write a program which accepts a sequence of comma-separated 4 digit binary numbers as its input and then check whether they are divisible by 5 or not. The numbers that are divisible by 5 are to be printed in a comma-separated sequence. Example: 0100,0011,1010,1001 Then the output should be: 1010 Notes: Assume the data is input by console.

list_of_bin_str = [x.strip() for x in input().split(',')]

#my own code
list_of_bin_num_div_by_5 = []
# for num in list_of_bin_str:
#     dec_num = 0
#     i = 3
#     for digit in num:
#         dec_num += int(digit) * (2 ** i)
#         i -= 1
#     if dec_num % 5 == 0:
#         list_of_bin_num_div_by_5.append(num)
    

# print(",".join(list_of_bin_num_div_by_5))


#learned way
for num in list_of_bin_str:
    if int(num,2) % 5 == 0:
        list_of_bin_num_div_by_5.append(num)

print(",".join(list_of_bin_num_div_by_5)) 

