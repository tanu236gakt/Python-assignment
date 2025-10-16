#Program to print the staircase
N = int(input())                 #number of rows or lines
#first loop for lines
for i in range(N):
    #2nd loop for printing levels at each line
    for j in range(i + 1):
        print("#",end ="")                # prints (#) according to number of lines
    print(" ")                             # printing new line
