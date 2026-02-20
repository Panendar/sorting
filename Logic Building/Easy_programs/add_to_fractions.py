# Algorithm to Add Two Fractions
# Find a common denominator by finding the LCM (Least Common Multiple) of the two denominators.
# Change the fractions to have the same denominator and add both terms.
# Reduce the final fraction obtained into its simpler form by dividing both the numerator and denominator by their largest common factor.

# from GCDorHCF_LCM import LCM, GCD
def GCD(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def LCM(a, b):
    return (a * b) // GCD(a, b)

def add_fractions(n1, d1, n2, d2):
    lcm = LCM(d1, d2)           # Find LCM of denominators
    new_n1 = n1 * (lcm // d1)       # Convert fractions to common denominator
    new_n2 = n2 * (lcm // d2) 
    numerator = new_n1 + new_n2     # Add numerators
    denominator = lcm
    gcd = GCD(numerator, denominator)       # Simplify using GCD
    numerator = numerator // gcd
    denominator = denominator // gcd
    print("Result:", numerator, "/", denominator)


add_fractions(1, 2, 3, 4)