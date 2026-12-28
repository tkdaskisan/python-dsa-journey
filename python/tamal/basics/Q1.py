list_of_num = []

for num in range(2000,3201):
    if num % 7 == 0 and num % 5 != 0:
        list_of_num.append(str(num))

print(",".join(list_of_num))