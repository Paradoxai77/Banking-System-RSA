import hashlib
from rsa_math import modular_exponentiation

class TransactionSigner:
    def __init__(self, private_key):
        self.n, self.d = private_key
        
    def sign_transaction(self, amount: float, receiver_id: str) -> str:
        """
        Hashes the transaction amount and receiver, then signs it.
        """
        transaction_data = f"{amount}|{receiver_id}"
        hash_obj = hashlib.sha256(transaction_data.encode())
        hash_int = int(hash_obj.hexdigest(), 16)
        
        # S = M^d mod n
        signature = modular_exponentiation(hash_int, self.d, self.n)
        return str(signature)

class VerificationEngine:
    def __init__(self, public_key):
        self.n, self.e = public_key
        
    def verify_transaction(self, amount: float, receiver_id: str, signature: str) -> bool:
        """
        Takes the signature and public key to confirm the transaction is valid.
        """
        transaction_data = f"{amount}|{receiver_id}"
        hash_obj = hashlib.sha256(transaction_data.encode())
        expected_hash_int = int(hash_obj.hexdigest(), 16)
        
        # M' = S^e mod n
        try:
            sig_num = int(signature)
        except ValueError:
            return False
            
        calculated_hash_int = modular_exponentiation(sig_num, self.e, self.n)
        
        # To avoid modulus cutoff issues in hashing, verify equivalence directly modulo N
        # (Assuming the 256-bit hash is smaller than N)
        return (expected_hash_int % self.n) == calculated_hash_int
