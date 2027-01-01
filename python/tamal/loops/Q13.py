# Question 13
# Level 2

# Question: Write a program that accepts a sentence and calculates the number of letters and digits. Suppose the following input is supplied to the program: hello world! 123 Then the output should be: LETTERS 10 DIGITS 3

string_words_numbers = input()

count_letter = 0
count_digit = 0 
for i in string_words_numbers:
    if i.isalpha():
        count_letter += 1
    if i.isdigit():
        count_digit += 1


print("LETTERS", count_letter, "DIGITS", count_digit)



