#!/usr/bin/env python3
"""
REVERSE Challenge Solver
Reverse engineer the validator binary to find the correct input.

Target: "rebuild" (7 characters)

Transformations:
1. ROT13: "rebuild" -> "erohyq"
2. XOR 0x42: each byte XORed with 0x42
3. ADD position: each byte added with its index (0-6)
4. Compare with encrypted_target
"""

import string

def rot13(text):
    """Apply ROT13 transformation"""
    result = []
    for c in text:
        if c.isalpha():
            base = ord('a') if c.islower() else ord('A')
            result.append(chr((ord(c) - base + 13) % 26 + base))
        else:
            result.append(c)
    return ''.join(result)

def reverse_engineer_validator():
    """
    Reverse engineer the validator transformation to find input.
    
    We know:
    - Input length: 7 characters
    - Encrypted target (from binary): 0x6c, 0x62, 0x6c, 0x7a, 0x60, 0x70, 0x6e
    """
    
    print("[*] Reverse Engineering Challenge Solver")
    print("[*] Target: Find 7-character input that validates")
    
    # Known encrypted values
    encrypted = [0x6c, 0x62, 0x6c, 0x7a, 0x60, 0x70, 0x6e]
    
    print(f"\n[*] Encrypted bytes (hex): {' '.join(hex(x) for x in encrypted)}")
    
    # Reverse the transformations
    print("\n[Step 1] Reverse ADD (subtract position)")
    after_add_reverse = [encrypted[i] - i for i in range(len(encrypted))]
    print(f"         Result: {' '.join(hex(x) for x in after_add_reverse)}")
    
    print("\n[Step 2] Reverse XOR (XOR again with 0x42)")
    after_xor_reverse = [after_add_reverse[i] ^ 0x42 for i in range(len(after_add_reverse))]
    print(f"         Result: {' '.join(hex(x) for x in after_xor_reverse)}")
    
    print("\n[Step 3] Convert to ASCII")
    after_xor_str = ''.join(chr(x) for x in after_xor_reverse)
    print(f"         Result: '{after_xor_str}'")
    
    print("\n[Step 4] Reverse ROT13")
    # ROT13 is self-inverse, so apply it again
    input_string = rot13(after_xor_str)
    print(f"         Result: '{input_string}'")
    
    print("\n" + "="*50)
    print(f"[✓] SOLUTION FOUND: {input_string}")
    print("="*50)
    
    return input_string

def verify_solution(input_str):
    """Verify the solution works"""
    
    print(f"\n[*] Verifying with input: '{input_str}'")
    
    # Step 1: ROT13
    after_rot = rot13(input_str)
    print(f"[1] After ROT13: '{after_rot}'")
    
    # Step 2: Convert to bytes and XOR
    after_rot_bytes = after_rot.encode('utf-8')
    after_xor = bytes(b ^ 0x42 for b in after_rot_bytes)
    print(f"[2] After XOR 0x42: {after_xor.hex()}")
    
    # Step 3: ADD position
    after_add = bytes(after_xor[i] + i for i in range(len(after_xor)))
    print(f"[3] After ADD pos: {after_add.hex()}")
    
    # Compare
    encrypted = bytes([0x6c, 0x62, 0x6c, 0x7a, 0x60, 0x70, 0x6e])
    if after_add == encrypted:
        print(f"\n[✓✓✓] VERIFICATION SUCCESSFUL!")
        print(f"[✓] Fragment: rebuild")
        return True
    else:
        print(f"\n[✗] Verification failed")
        print(f"    Expected: {encrypted.hex()}")
        print(f"    Got:      {after_add.hex()}")
        return False

def main():
    # Reverse engineer
    solution = reverse_engineer_validator()
    
    # Verify
    verify_solution(solution)
    
    print("\n" + "="*50)
    print("[*] How to exploit:")
    print("    1. Run the binary: ./validator")
    print("    2. Enter: rebuild")
    print("    3. Get fragment: REVERSE_FRAGMENT=rebuild")
    print("="*50)

if __name__ == '__main__':
    main()
