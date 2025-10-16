#Program to find who puts the last stone will win
N = int(input())             #number of stones
put = 0                      #counter for stones put
i = 1                        #counter for the turn
while (N > 0):
    if put + 1 > N:                  #ith round for Ramesh
        print("Ramesh")
        break
    put += 1
    if put + 2 * i >= N:             #2 * ith round for Suresh
        print("Suresh")
        break
    put += 2 * i
    i += 1

