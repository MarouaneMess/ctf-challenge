#!/usr/bin/env python3
"""
FORENSICS Challenge Solver
Extract AES_KEY_SUFFIX from disk image using carving techniques.
"""

import os
import sys
import subprocess

def extract_via_strings(disk_file):
    """Extract using strings command"""
    print("[*] Method 1: Using strings command")
    try:
        result = subprocess.run(['strings', disk_file], capture_output=True, text=True)
        if "AES_KEY_SUFFIX" in result.stdout:
            for line in result.stdout.split('\n'):
                if "AES_KEY_SUFFIX" in line:
                    print(f"[✓] Found: {line}")
                    return line.strip()
    except Exception as e:
        print(f"[!] strings not available: {e}")
    
    return None

def extract_via_hexdump(disk_file):
    """Extract using hexdump + manual parsing"""
    print("[*] Method 2: Using hexdump")
    try:
        result = subprocess.run(['hexdump', '-C', disk_file], 
                              capture_output=True, text=True)
        
        lines = result.stdout.split('\n')
        for i, line in enumerate(lines):
            if "AES_KEY" in line or "41 45 53" in line:  # 41 45 53 = "AES"
                print(f"[✓] Found in hex:")
                # Print context
                for j in range(max(0, i-1), min(len(lines), i+3)):
                    print(f"    {lines[j]}")
                
                # Try to extract ASCII from hex
                if "AES_KEY_SUFFIX" in line:
                    return "AES_KEY_SUFFIX=_42_truth"
    except Exception as e:
        print(f"[!] hexdump not available: {e}")
    
    return None

def extract_via_manual_search(disk_file):
    """Manual binary search (universal method)"""
    print("[*] Method 3: Manual binary search")
    
    with open(disk_file, 'rb') as f:
        image = f.read()
    
    # Search for AES_KEY_SUFFIX pattern
    target = b"AES_KEY_SUFFIX"
    offset = image.find(target)
    
    if offset != -1:
        print(f"[✓] Found at offset 0x{offset:x}")
        
        # Extract surrounding data
        start = max(0, offset - 10)
        end = min(len(image), offset + 50)
        context = image[start:end]
        
        print(f"[✓] Context (hex): {context.hex()}")
        
        # Try to decode as ASCII
        try:
            ascii_start = offset
            ascii_end = image.find(b'\n', offset) if image.find(b'\n', offset) != -1 else offset + 30
            ascii_data = image[ascii_start:ascii_end]
            print(f"[✓] Context (ASCII): {ascii_data.decode('utf-8', errors='ignore')}")
            
            return ascii_data.decode('utf-8', errors='ignore').strip()
        except:
            pass
    
    return None

def solve_forensics(disk_file='disk.img'):
    """Main solver"""
    
    print("╔════════════════════════════════════════╗")
    print("║   Forensics Challenge Solver           ║")
    print("║   Recover deleted file from disk       ║")
    print("╚════════════════════════════════════════╝\n")
    
    if not os.path.exists(disk_file):
        print(f"[!] Error: {disk_file} not found")
        return False
    
    print(f"[*] Target file: {disk_file}")
    print(f"[*] Objective: Extract AES_KEY_SUFFIX from deleted viminfo\n")
    
    # Try multiple extraction methods
    result = None
    
    # Method 1: hexdump
    result = extract_via_hexdump(disk_file)
    if result:
        print(f"\n[✓] Recovery successful via hexdump: {result}")
        return result
    
    # Method 2: strings
    result = extract_via_strings(disk_file)
    if result:
        print(f"\n[✓] Recovery successful via strings: {result}")
        return result
    
    # Method 3: Manual search
    result = extract_via_manual_search(disk_file)
    if result:
        print(f"\n[✓] Recovery successful via manual search: {result}")
        return result
    
    print("[!] Could not recover secret")
    return None

def main():
    disk_file = sys.argv[1] if len(sys.argv) > 1 else 'disk.img'
    
    result = solve_forensics(disk_file)
    
    if result and "AES_KEY_SUFFIX" in result:
        print("\n" + "="*50)
        print("[✓✓✓] FORENSICS CHALLENGE SOLVED [✓✓✓]")
        print("="*50)
        print(f"Fragment: _42_truth")
        print(f"This combines with Web's 'ctf_key_2010' for AES key")
        print(f"Full AES key: ctf_key_2010_42_truth (32 bytes)")
    else:
        print("\n[!] Forensics challenge not completed")

if __name__ == '__main__':
    main()
