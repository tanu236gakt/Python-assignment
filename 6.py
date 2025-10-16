#Program to reverse a number and prints it reversed sum
N = int(input())        #number of cases
nums = []
#list to store all input in one go 
for i in range(N):
    n1,n2 = map(int,input().split())  #map() is used to take splitted value as integer
    nums.append((n1,n2))                      #adding the input in list
for i in nums:
    n1 = i[0]                       #getting the first number from the list
    n2 = i[1]                       #getting the second number from the list
    #reversing number 2    
    revn1 = 0
    temp = n1
    while temp > 0:
        rem = temp % 10
        revn1 = (revn1 * 10) + rem
        temp = temp //10 
    #reversing number 2    
    revn2 = 0
    temp2 = n2
    while temp2 > 0:
        rem = temp2 % 10
        revn2 = (revn2 * 10) + rem
        temp2 = temp2 //10 
#adding the reversed number
    sum_rev = revn1 + revn2
# reversing the sum
    rev_sum = 0
    t = sum_rev
    while t > 0:
        rem = t % 10
        rev_sum = (rev_sum * 10) + rem
        t = t //10 
# printing the reversed sum
    print("{}".format(rev_sum))