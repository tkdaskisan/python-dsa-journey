# Question 16
# Level 2

# Question: Use a list comprehension to square each odd number in a list, omitting the even numbers. The list is input as a sequence of comma-separated integers. Suppose the following input is supplied to the program: 1,2,3,4,5,6,7,8,9 Then the output should be: 1,9,25,49,81


string_of_odd_num_sq = ",".join(str(int(x.strip()) ** 2) for x in input().split(",") if int(x.strip()) % 2 != 0)

print(string_of_odd_num_sq)