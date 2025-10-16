#Program to perform bit operations
# The given integer value in hexadecimal.
val = 0xCAFE
print("Original value: val = {}".format(hex(val)))
# Test if at least three of the last four bits (LSB) are on
# Use a bitwise AND  take the last four bits.
last_four_bits = val & 0xF
# Convert the result to a binary string and count the number of '1's.
set_bits_count = bin(last_four_bits).count('1')

# Check if the count is greater than or equal to 3.
is_at_least_three = set_bits_count >= 3
print(" {}".format(is_at_least_three))

# Reverse the byte order (e.g., 0xCAFE -> 0xFECA).
low_byte_shifted = (val & 0x00FF) << 8
high_byte_shifted = (val & 0xFF00) >> 8
# Combine the two shifted bytes using a bitwise OR.
reversed_val = low_byte_shifted | high_byte_shifted
print(" Reversed order in hexadecimal: {}".format(hex(reversed_val)))

#  Rotate(0xCAFE => 0xECAF).
bits_to_wrap = val & 0x000F
shifted_val = val >> 4
wrapped_bits_shifted = bits_to_wrap << 12
# Combine the shifted value with the wrapped bits.
rotated_val = shifted_val | wrapped_bits_shifted
print("Rotated four bits in hexadecimal: {}".format(hex(rotated_val)))

