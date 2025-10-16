#Program to print pascal's triangle
N = int(input())                #number of lines
#Loop for number of lines
for i in range(N): 
    num = 1                              #for printing the first line
    for j in range(i + 1):
        print(num,end = " ")              
        num = num * (i - j) // (j + 1)   #formula to calculate the pascal's triangle number
    print("")

