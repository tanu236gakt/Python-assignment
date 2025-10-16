#Program to find the duration of each work
N = int(input())                 #taking no of works by user
all_input = []                 #creating a list to store all durations of N works 
for i in range (N):                                  #loop to take app input in one go
    work_input = list(map(int,input().split()))      #converting input to list
    all_input.append(work_input)                         #adding more input in list
#noow processing the input given to required result   
for i in all_input :
    SH ,SM ,EH, EM = i
    start_min  = SH * 60 +SM                 #converting starting time to minutes
    end_min = EH * 60 + EM                   #converting ending time to minutes
    duration_min = end_min - start_min       #calculating the duration minute
    hours = duration_min // 60               #converting to hours and
    minutes = duration_min % 60              #convering to minutes
    #printing the duration he studies
    print("{} {}".format(hours,minutes))