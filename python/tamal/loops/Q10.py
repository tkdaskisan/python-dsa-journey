# Question 10
# Level 2

# Question: Write a program that accepts a sequence of whitespace-separated words as input and prints the words after removing all duplicate words and sorting them alphanumerically. Suppose the following input is supplied to the program: hello world and practice makes perfect and hello world again Then the output should be: again and hello makes perfect practice world

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input. We use a set container to remove duplicated data automatically and then use sorted() to sort the data.

words_with_whitespace = input('Enter the words with whitespace: ')

list_of_words = [word.strip() for word in words_with_whitespace.split(" ")]

list_of_words_nonrepeat = []
for word in list_of_words:
    if word not in list_of_words_nonrepeat:
        list_of_words_nonrepeat.append(word)

list_of_words_nonrepeat.sort()
print(" ".join(list_of_words_nonrepeat))

