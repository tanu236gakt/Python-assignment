#Program to find the loss in parnership
N = int (input())         #number of partners
X = int(input())          #least Skills required in Partners
skill =[]
for i in range(N):        # loop to take skill of ith person
    Yi = int(input())
    skill.append(Yi)       
for i in skill:        
    if i >= X :               #comparing the skills criteria
        print("YES")
    else:
        print("NO")