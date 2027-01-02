# Question 18
# Level 3

# Question: A website requires the users to input username and password to register. Write a program to check the validity of password input by users. Following are the criteria for checking the password:

# At least 1 letter between [a-z]
# At least 1 number between [0-9]
# At least 1 letter between [A-Z]
# At least 1 character from [$#@]
# Minimum length of transaction password: 6
# Maximum length of transaction password: 12 Your program should accept a sequence of comma-separated passwords and will check them according to the above criteria. Passwords that match the criteria are to be printed, each separated by a comma. Example If the following passwords are given as input to the program: ABd1234@1,a F1#,2w3E*,2We3345 Then, the output of the program should be: ABd1234@1

list_of_passwords = input().split(",")

list_of_correct_passwords = []

for password in list_of_passwords:
    count_upper = 0
    count_lower = 0
    count_number = 0
    count_spec = 0
    password_len = len(password) 
    flag = 0
    if password_len >= 6 and password_len <= 12: 
        for i in password:
            if i.isalpha():
                if i.isupper():
                    count_upper += 1
                else:
                    count_lower += 1
            elif i.isnumeric():
                count_number += 1
            elif i in ['$','@','#']:
                count_spec += 1
            else:
                flag = 1
                break
        if count_upper != 0 and count_lower != 0 and count_number != 0 and count_spec != 0 and flag == 0:
            list_of_correct_passwords.append(password)

print(",".join(list_of_correct_passwords))