#Program to find maximum number of cakes after grouping
N = int(input())
data = []
for i in range(N):
    item = int(input())# Read the total number of lemon cakes for the current case 
    data.append((item))
for n in data:
    max_left = -1          #Default to -1
    best_group= 1         # Default to 1
    # Loop through every possible group size 'a' from 1 to n
    for a in range(1, n + 1):
      # Calculating the number of leftover cakes for the current group size
      current_leftover = n % a
      # Checking if group has more leftovers
      if current_leftover >= max_left:
        max_left = current_leftover
        best_group = a
    print("{}".format(best_group))