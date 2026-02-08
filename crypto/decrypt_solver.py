#!/usr/bin/env python3
"""
CRYPTO CHALLENGE SOLVER
Decrypt backup.enc using:
  - server_key from Web challenge
  - forensics_suffix from Forensics challenge
"""

import sys
import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

def decrypt_backup(backup_file, server_key, forensics_suffix):
    """
    Decrypt backup using the provided keys.
    
    Process (reverse of generation):
    1. Base64 decode
    2. AES-ECB decrypt
    3. XOR decrypt
    4. Unpad
    """
    
    print("[*] Crypto Challenge Solver")
    print(f"[*] Backup file: {backup_file}")
    print(f"[*] Server key: {server_key}")
    print(f"[*] Forensics suffix: {forensics_suffix}")
    
    # Derive AES key
    full_key = (server_key + forensics_suffix).encode()
    full_key = full_key[:32] if len(full_key) >= 32 else full_key + b'\x00' * (32 - len(full_key))
    print(f"[*] Derived key (hex): {full_key.hex()}")
    
    # Read backup file
    with open(backup_file, 'r') as f:
        encoded = f.read()
    
    # Step 1: Base64 decode
    try:
        ciphertext = base64.b64decode(encoded)
        print(f"[✓] Base64 decoded: {len(ciphertext)} bytes")
    except Exception as e:
        print(f"[✗] Base64 decode failed: {e}")
        return None
    
    # Step 2: AES-ECB decrypt
    try:
        cipher = AES.new(full_key, AES.MODE_ECB)
        decrypted = cipher.decrypt(ciphertext)
        print(f"[✓] AES-ECB decrypted: {len(decrypted)} bytes")
    except Exception as e:
        print(f"[✗] AES-ECB decrypt failed: {e}")
        return None
    
    # Step 2.5: Unpad
    try:
        decrypted = unpad(decrypted, AES.block_size)
        print(f"[✓] Unpadded: {len(decrypted)} bytes")
    except Exception as e:
        print(f"[⚠] Unpad warning: {e}")
    
    # Step 3: XOR decrypt
    xor_key = b"xor_phase_2010"
    plaintext = bytes([decrypted[i] ^ xor_key[i % len(xor_key)] for i in range(len(decrypted))])
    print(f"[✓] XOR decrypted")
    
    # Try to decode as text
    try:
        plaintext_str = plaintext.decode('utf-8')
        print(f"\n[✓] Plaintext extracted:\n{plaintext_str}")
    except:
        print(f"\n[⚠] Plaintext (hex):\n{plaintext.hex()}")
        plaintext_str = None
    
    return plaintext_str

def main():
    if len(sys.argv) < 4:
        print("Usage: python3 decrypt_solver.py <backup.enc> <server_key> <forensics_suffix>")
        print("\nExample:")
        print("  python3 decrypt_solver.py backup.enc ctf_key_2010 _42_truth")
        print("\nWhere:")
        print("  - server_key: from Web challenge (endpoint /api/debug)")
        print("  - forensics_suffix: from Forensics challenge (viminfo content)")
        sys.exit(1)
    
    backup_file = sys.argv[1]
    server_key = sys.argv[2]
    forensics_suffix = sys.argv[3]
    
    result = decrypt_backup(backup_file, server_key, forensics_suffix)
    
    if result:
        print("\n[✓✓✓] DECRYPTION SUCCESSFUL [✓✓✓]")
        print("\nFragment from Crypto challenge obtained!")
        # Extract fragment
        if "BACKUP_DATA=" in result:
            print("[✓] Encrypted backup recovered successfully")
            print("[✓] Crypto fragment: Successfully derived AES key and decrypted backup")
    else:
        print("\n[✗✗✗] DECRYPTION FAILED [✗✗✗]")

if __name__ == '__main__':
    main()
