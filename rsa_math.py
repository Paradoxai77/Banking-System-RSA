import random

def is_prime(n, k=40):
    """
    Miller-Rabin primality test.
    Returns True if n is probably prime.
    """
    if n == 2 or n == 3:
        return True
    if n <= 1 or n % 2 == 0:
        return False
    
    # Write n-1 as d * 2^r
    r = 0
    d = n - 1
    while d % 2 == 0:
        r += 1
        d //= 2
        
    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = modular_exponentiation(a, d, n)
        if x == 1 or x == n - 1:
            continue
        
        for _ in range(r - 1):
            x = modular_exponentiation(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def generate_prime_candidate(length):
    """ Generate an odd integer randomly """
    p = random.getrandbits(length)
    # Ensure it's odd and has the exact bit length
    p |= (1 << length - 1) | 1
    return p

def generate_large_prime(length=1024):
    """ Generate a prime number of the given bit length """
    p = 4
    while not is_prime(p, 40):
        p = generate_prime_candidate(length)
    return p

def gcd(a, b):
    """ Euclidean algorithm to calculate Greatest Common Divisor """
    while b != 0:
        a, b = b, a % b
    return a

def extended_euclidean(a, b):
    """
    Extended Euclidean Algorithm.
    Returns (gcd, x, y) such that a*x + b*y = gcd(a, b).
    This is used to find the modular inverse.
    """
    if a == 0:
        return b, 0, 1
    
    gcd_val, x1, y1 = extended_euclidean(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd_val, x, y

def modular_inverse(e, phi):
    """
    Finds the modular inverse of e modulo phi.
    Throws Exception if the inverse does not exist.
    """
    gcd_val, x, y = extended_euclidean(e, phi)
    if gcd_val != 1:
        raise Exception("Modular inverse does not exist")
    else:
        return x % phi

def modular_exponentiation(base, exp, mod):
    """
    Computes (base^exp) % mod using square-and-multiply algorithm.
    """
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        exp = exp >> 1
        base = (base * base) % mod
    return result

def test_math():
    print("Testing core math modules...")
    prime = generate_large_prime(256)
    print(f"Generated 256-bit prime: {prime}")
    print(f"Primality check: {is_prime(prime)}")
    
    print("Testing Extended Euclidean...")
    gcd_val, x, y = extended_euclidean(3, 11)
    print(f"gcd(3, 11) = {gcd_val}, 3*{x} + 11*{y} = {3*x + 11*y}")
    
    print(f"Inverse of 3 mod 11: {modular_inverse(3, 11)}")

if __name__ == '__main__':
    test_math()
