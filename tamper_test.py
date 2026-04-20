from key_generator import generate_keypair
from transaction import TransactionSigner, VerificationEngine

def run_tamper_demo():
    print("--- RSA-Secure Tamper Demonstration ---")
    
    # 1. Generate keys 
    print("\n1. Generating cryptographic keys...")
    public_key, private_key = generate_keypair(256)
    print(f"Public Key (n, e) = ..., {public_key[1]}")
    
    # 2. Setup standard transaction
    amount = 500.0
    receiver = "BOB123"
    print(f"\n2. Initiating Transaction: ${amount} to {receiver}")
    
    # 3. Sign the transaction
    signer = TransactionSigner(private_key)
    signature = signer.sign_transaction(amount, receiver)
    print(f"Signature Generated: {signature[:30]}...")

    # 4. Verify legitimate transaction
    verifier = VerificationEngine(public_key)
    is_valid = verifier.verify_transaction(amount, receiver, signature)
    print(f"\n3. Verifying Legitimate Transaction:")
    print(f"Result: {'VALID' if is_valid else 'INVALID'}")
    
    # 5. Tamper test
    tampered_amount = 500.1 # Changed by .1 unit!
    print(f"\n4. Intercepted! Tampering transaction amount to: ${tampered_amount}")
    is_tampered_valid = verifier.verify_transaction(tampered_amount, receiver, signature)
    print(f"Result for tampered calculation: {'VALID (FAILED SEC)' if is_tampered_valid else 'INVALID (SECURE)'}")
    print("------------------------------------------")

if __name__ == '__main__':
    run_tamper_demo()
