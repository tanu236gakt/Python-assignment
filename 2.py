#program to print the greatest number among three numbers using ternary operator
n1 = int(input())
n2 = int(input())
n3 = int(input())
#using nested ternary operator
#greater to store the maximum number
greater = n1 if n1 > n2 and n1 > n3 else n2 if n2 > n3 else n3
#printing the greatest among three given numbers 
print("Gretest number among {},{},{} is :{}".format(n1,n2,n3,greater))