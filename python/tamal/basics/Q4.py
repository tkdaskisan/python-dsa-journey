string_of_num = input('Enter numbers with comma separated: ')

list_of_num = string_of_num.split(',')
tuple_of_num = tuple(list_of_num)
print(list_of_num,tuple_of_num)
