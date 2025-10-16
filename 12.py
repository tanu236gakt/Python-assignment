#Program to print LCM and GCD 
T = int (input())
nums = []
#list to store all input in one go 
for i in range(T):
    data = list(map(int,input().split()))  #map() is used to take splitted value as integer
    nums.append(data)                      #adding the input in list
for i in nums:
    X,Y = i
    #original values of x and y for LCM
    x = X
    y = Y
    #finding the gcd
    if (X < Y):
        gcd = X
    else:
        gcd = Y
    
    j = gcd
    while j > 0:
        if (X % j == 0 and Y % j == 0):
            gcd = j
            break                #exits the loop immediately
        j -= 1                   #decrementing the counter

    #finding the LCM
    if x == 0 or y == 0:
        lcm = 0
    else:
        lcm = (x * y) //gcd        
    print("{} {}".format(gcd,lcm))   
