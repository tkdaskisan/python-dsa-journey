list_of_bin_str = [x.strip() for x in input().split(',')]

list_of_bin_num_div_by_5 = []
for num in list_of_bin_str:
    dec_num = 0
    i = 3
    for digit in num:
        dec_num += int(digit) * (2 ** i)
        i -= 1
    if dec_num % 5 == 0:
        list_of_bin_num_div_by_5.append(num)
    

print(",".join(list_of_bin_num_div_by_5))