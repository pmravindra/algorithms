# Bitwise Operations have time complexity of O(1)

# AND (&) checks if the bits both equal 1 and sums them up
x = 43
y = 1
is_even = (x & y) == 0  # Faster than x % 2 == 0
print(bin(x), "\n", bin(y))
print(is_even)

# OR (|) checks when at least one bit is 1 in the same position

x = 43
y = 13
or_check = x | y
print(bin(x), "\n", bin(y))
print (or_check)

# XOR (^) - returs 1 when bits are different in the same position

x = 43
y = 13
xor_check = x ^ y
print(bin(x), "\n", bin(y))
print (xor_check)

# NOT (~) - flips all bit

x = 43
y = 13
not_check = x ^ y
print(bin(x), "\n", bin(y))
print (not_check)



# Left Shift (<<) - multiplies by powers of 2
# Right Shift (>>) - divides by powers of 2