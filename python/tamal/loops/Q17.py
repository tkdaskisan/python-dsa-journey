# Question 17
# Level 2

# Question: Write a program that computes the net amount of a bank account based on a transaction log from console input. The transaction log format is shown as following: D 100 W 200

# D means deposit while W means withdrawal. Suppose the following input is supplied to the program: D 300 D 300 W 200 D 100 Then the output should be: 500


string_of_acc_statement = input().split()

D_sum = 0
W_sum = 0
for i in range(len(string_of_acc_statement)):
    if string_of_acc_statement[i] == "D":
        D_sum += int(string_of_acc_statement[i+1])
    if string_of_acc_statement[i] == "W":
        W_sum += int(string_of_acc_statement[i+1])

print(D_sum - W_sum)
