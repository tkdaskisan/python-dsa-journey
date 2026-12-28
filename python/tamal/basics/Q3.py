num = int(input('Enter a number: '))

dict_of_num_sq = dict()

for i in range(1, num + 1):
    dict_of_num_sq[i] = i * i

print(dict_of_num_sq)