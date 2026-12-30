# Level 2

# Question: Write a program that takes 2 digits, X, Y as input and generates a 2-dimensional array. The element value in the i-th row and j-th column of the array should be i*j. Note: i=0,1.., X-1; j=0,1,¡­Y-1. Example Suppose the following inputs are given to the program: 3,5 Then, the output of the program should be: [[0, 0, 0, 0, 0], [0, 1, 2, 3, 4], [0, 2, 4, 6, 8]]

X = int(input('Enter the value of X: '))
Y = int(input('Enter the value of Y: '))

two_D_list_Y = []
two_D_list_X = []

for x in range(0,X):
    for y in range(0,Y):
        two_D_list_Y.append(x*y)
    two_D_list_X.append(two_D_list_Y)
    two_D_list_Y = []

print(two_D_list_X)
        