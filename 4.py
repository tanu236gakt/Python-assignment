#Program to convert measurements in inches to foot,yard,cm and meter
measurement = int(input("Enter the measurement in inches :"))  #taking input from user
#1 foot = 12 inches 
foot = measurement / 12
#1 yard = 36 inches
yard = measurement /36
#1 cm = 2.54 inches
cm = measurement * 2.54
#1 m = 39.37 inches
m = measurement / 39.37
# PRINTING THE MEASUREMENTS CONVERTED 
print("Measurement : {} inches = {:.4f} foot".format(measurement,foot))
print("Measurement : {} inches = {:.4f} yard".format(measurement,yard))
print("Measurement : {} inches = {} centimeter".format(measurement,cm))
print("Measurement : {} inches = {:.4f} meter".format(measurement,m))
