str_of_words = input('Enter words in comma separated: ')

list_of_words = [x.strip() for x in str_of_words.split(',')]
list_of_words.sort(reverse=True)
print(",".join(list_of_words))
