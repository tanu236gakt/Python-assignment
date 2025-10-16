#program to find area of square wire formed by arc of that wire
angle = 60   #given angle
radius = 42   #given radius of arc
#formula to find total length
total_len = angle/360 * 2 * 22/7 * radius     #total length is the perimeter of square
#perimeter = 4 * side
side_of_square = total_len/4                  #finding each side of square
area_of_square = side_of_square * side_of_square
print("Area of square wire of side {} is : {} sq unit ".format(side_of_square,area_of_square))