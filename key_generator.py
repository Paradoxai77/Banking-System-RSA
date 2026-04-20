from rsa_math import generate_large_prime, modular_inverse
import base64
import os

def int_to_bytes(val: int) -> bytes:
    """ Convert an integer to bytes """
    length = (val.bit_length() + 7) // 8
    return val.to_bytes(length, byteorder='big')

def create_pem(key_type: str, der_bytes: bytes) -> str:
    """ Basic PEM formatting """
    b64 = base64.b64encode(der_bytes).decode('ascii')
    lines = [b64[i:i+64] for i in range(0, len(b64), 64)]
    return f"-----BEGIN {key_type}-----\n" + "\n".join(lines) + f"\n-----END {key_type}-----\n"

def generate_keypair(bits=512):
    """
    Generates a public and private RSA keypair utilizing mathematically generated primes.
    """
    p = generate_large_prime(bits)
    q = generate_large_prime(bits)
    
    # Ensure primes are different
    while p == q:
        q = generate_large_prime(bits)
        
    n = p * q
    phi = (p - 1) * (q - 1)
    
    # Common public exponent
    e = 65537
    
    # Generate d using our Extended Euclidean module
    d = modular_inverse(e, phi)
    
    return ((n, e), (n, d))

def save_keys_to_files(public_key, private_key, pub_filename='public.pem', priv_filename='private.pem'):
    """
    Saves keys to custom simplified PEM format avoiding pycryptodome dependency
    since the environment may not support it natively.
    """
    n, e = public_key
    n2, d = private_key
    
    # We will just write the custom integer fields as standard string repr since full ASN.1 is complex.
    pub_data = f"{n}\n{e}".encode('utf-8')
    priv_data = f"{n}\n{d}".encode('utf-8')

    pub_pem = create_pem("RSA PUBLIC KEY", pub_data)
    priv_pem = create_pem("RSA PRIVATE KEY", priv_data)

    with open(pub_filename, 'w') as f:
        f.write(pub_pem)
        
    with open(priv_filename, 'w') as f:
        f.write(priv_pem)
        
    print(f"Keys successfully generated and formatted to {pub_filename} and {priv_filename}")

if __name__ == '__main__':
    print("Generating RSA Keys...")
    public, private = generate_keypair(256) # Using 256 for faster demo Generation
    save_keys_to_files(public, private)
