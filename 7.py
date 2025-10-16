# #Program to print the given curreny in its denominations
amount = int(input())
start_denomination = int(input())
    # A list of all available denominations in descending order
denominations = [100, 50, 20, 10, 5, 2, 1]    
    #holding the index of where to start in the list
start_index = -1 
    # set the start_index variable
match start_denomination:
        case 100:
            start_index = 0
        case 50:
            start_index = 1
        case 20:
            start_index = 2
        case 10:
            start_index = 3
        case 5:
            start_index = 4
        case 2:
            start_index = 5
        case 1:
            start_index = 6
    # We only proceed if a valid start_index was found.
if start_index != -1:
    remaining_amount = amount
    for note in denominations[start_index:]:
            # Calculate how many notes of the current denomination are needed.
            count = remaining_amount // note
            print("{} rupees note: {}".format(note,count))
            remaining_amount %= note     