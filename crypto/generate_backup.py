#!/usr/bin/env python3
"""
Crypto Challenge: Generate encrypted backup file
The backup is encrypted using AES-ECB with a key derived from:
  - server_key (from Web challenge): "ctf_key_2010"
  - forensics_suffix (from Forensics challenge): "_42_truth"
  
Full key: "ctf_key_2010_42_truth" (32 bytes = 256-bit)
"""

import os
import sys
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import base64

def generate_backup(output_file='backup.enc'):
    """
    Generate the encrypted backup file.
    
    Process:
    1. Start with plaintext content (contains a URL/hint to next challenge)
    2. Step 1: XOR with partial key
    3. Step 2: AES-ECB encrypt
    4. Step 3: Base64 encode
    5. Write to output file
    """
    
    # Content hint: The backup contains encrypted secrets linking to PWN
    plaintext = b"""BACKUP_METADATA=v2010.1.0
PLATFORM_STATUS=RECOVERED
CRITICAL_HASH=0xdeadbeefcafebabe

[*] Cross-Challenge Reference [*]
The hash above (0xdeadbeefcafebabe) is stored in:
  Location: /opt/legacy/key.bin
  Challenge: PWN service (port 5000)
  Target: Extract via format string vulnerability
  Fragment: 0xdeadbeef (first 4 bytes)

[*] Next Steps [*]
1. Exploit PWN service to leak memory
2. Retrieve value from /opt/legacy/key.bin
3. Use in Reverse challenge validator
4. Solve obfuscation puzzle
5. Check Git history for final word

Database Recovery Log:
  Generated: 2010-09-15
  Encrypted: AES-256-ECB
  Key: Derived from Web + Forensics challenges
  Status: [OK] Successfully Recovered in 2026

CHALLENGE_INTERCONNECT_VERIFIED=TRUE
"""
    
    # Components of the key (from other challenges)
    server_key = "ctf_key_2010"  # From Web challenge /api/debug
    forensics_suffix = "_42_truth"  # From Forensics challenge (viminfo)
    
    # Full derived key (32 bytes for AES-256)
    full_key = (server_key + forensics_suffix).encode()
    # Pad to 32 bytes if needed
    full_key = full_key[:32] if len(full_key) >= 32 else full_key + b'\x00' * (32 - len(full_key))
    
    print(f"[*] Server Key: {server_key}")
    print(f"[*] Forensics Suffix: {forensics_suffix}")
    print(f"[*] Derived Key (hex): {full_key.hex()}")
    print(f"[*] Derived Key (len): {len(full_key)}")
    
    # Step 1: XOR first phase (simple obfuscation)
    xor_key = b"xor_phase_2010"
    xor_phase = bytes([plaintext[i % len(plaintext)] ^ xor_key[i % len(xor_key)] for i in range(len(plaintext))])
    print(f"[*] After XOR: {xor_phase[:20]}...")
    
    # Step 2: AES-ECB encryption
    cipher = AES.new(full_key, AES.MODE_ECB)
    padded = pad(xor_phase, AES.block_size)
    ciphertext = cipher.encrypt(padded)
    print(f"[*] After AES-ECB: {ciphertext[:20]}... (len={len(ciphertext)})")
    
    # Step 3: Base64 encode
    encoded = base64.b64encode(ciphertext).decode('ascii')
    print(f"[*] After Base64: {encoded[:40]}...")
    
    # Write to file
    with open(output_file, 'w') as f:
        f.write(encoded)
    
    print(f"\n[✓] Backup generated: {output_file}")
    print(f"[✓] Size: {len(encoded)} bytes")
    print(f"\nTo solve:")
    print(f"  1. Get server_key from Web challenge (POST /api/debug + header)")
    print(f"  2. Get forensics_suffix from Forensics challenge (carving viminfo)")
    print(f"  3. Derive AES key: server_key + forensics_suffix")
    print(f"  4. Base64 decode backup.enc")
    print(f"  5. AES-ECB decrypt with derived key")
    print(f"  6. XOR decrypt with 'xor_phase_2010'")

if __name__ == '__main__':
    output = sys.argv[1] if len(sys.argv) > 1 else 'backup.enc'
    generate_backup(output)
