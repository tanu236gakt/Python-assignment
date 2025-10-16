#Program to find nth term and sum upto nth term in the AP series
a1 = int(input("Enter first term:"))              #first term
d = int(input("Enter common difference:"))         #common difference
n = int(input("Enter the number of term:"))         #number of term
#finding the nth term
nth_term = a1 + (n - 1) *d
#sum upto nth term 
sum_nth = n/2 * (2*a1 +(n - 1)*d)
#printing the nth term
print("The {}th term in the AP is :{}".format(n,nth_term))
#printing the sum upto nth term
print("The sum upto {}th term in the AP is :{}".format(n,sum_nth))