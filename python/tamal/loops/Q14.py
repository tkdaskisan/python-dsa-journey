string_input = input()

count_upper = 0
count_lower = 0

for i in string_input:
    if i.isalpha():
        if i.isupper():
            count_upper += 1
        else:
            count_lower += 1

print("UPPER CASE", count_upper, "LOWER CASE", count_lower)