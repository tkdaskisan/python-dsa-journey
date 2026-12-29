
C = 50
H = 30
string_D = input('Enter comma separated numbers: ')
list_D = [i.strip() for i in string_D.split(',')]

list_num_D = []
for num in list_D:
    Q = ((2 * C * int(num))/H)**0.5
    list_num_D.append(round(Q))

print(",".join(map(str,list_num_D)))