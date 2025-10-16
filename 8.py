#Program to find the last digit
N = int(input())
data = []
for i in range(N):
    # Read the base 'a' and exponent 'b' from a single line.
    a, b = map(int, input().split())
    data.append((a,b))
for i in data:
    a = i[0]
    b = i[1]
    if b == 0:                       #checking because pow(0, 0, 10) results in 1,but 0^0 is typically undefined
        print(1)
    # If base is 0, the result is 0 (since b > 0).
    elif a == 0:
        print(0)
    else:
        exponent = b % 4
        if exponent == 0:               #remainder = 0 , 4th power
            exponent = 4
         #  final last digit only depends on the last digit of the base 'a'.
        last_digit_of_a = a % 10
        result = last_digit_of_a ** exponent
        final_last_digit = result % 10         #final answer
        print("{}".format(final_last_digit))

