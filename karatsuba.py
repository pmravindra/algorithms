# Multiplication Algorithm of two n-digit integers
# O(n^log(3)) time complexity, given that each karatsuba multiply requires 3 multiplication operations on half-sized numbers, and the addition operations scale with time complexity O(n)

def karatsuba_multiply(x, y):
    if len(str(x)) == 1 or len(str(y)) == 1:
        return x * y
    else:
        # determine number of digits, n
        n = max(len(str(x)), len(str(y)))

        # Need to create the "divide" baseline to determine a, b, c, d
        n_by_2 = n // 2

        # We can use // to round down so that odd-digit integers prioritize b, d
        # By dividing by 10^(n/2) we can "select" the appropriate digits of the integer
        # % will alway surface the 
        # Let's declare a, b, c, d
        a = x // 10**n_by_2
        b = x % 10**n_by_2
        c = y // 10**n_by_2
        d = y % 10**n_by_2

        #Recursion:
        ac = karatsuba_multiply(a, c)
        bd = karatsuba_multiply(b, d)
        abcd = karatsuba_multiply(a + b, c + d)

        ad_plus_bc = abcd - ac - bd

        #x = 10**(n/2)*(a+b)
        #y = 10**(n/2)*(c+d)
        return (10**(2*n_by_2)*(ac) + 10**(n_by_2)*(ad_plus_bc) + bd)


print(karatsuba_multiply(123456789, 5678))
                        