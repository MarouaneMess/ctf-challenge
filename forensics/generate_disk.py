#!/usr/bin/env python3
"""
FORENSICS Challenge: Generate disk image with deleted file
Creates a vFAT-like disk image with a deleted .viminfo file.
The file contains: AES_KEY_SUFFIX=_42_truth

This can be recovered via:
- hexdump/strings (carving)
- Forensics tools (sleuthkit, photorec)
- Manual binary analysis
"""

import os
import struct

def create_vfat_disk_image(output_file='disk.img'):
    """
    Create a minimal vFAT disk image with deleted file recovery capability.
    
    Structure:
    - Boot sector
    - FAT (File Allocation Table)
    - Root directory
    - Data clusters (includes deleted file content)
    """
    
    print("[*] Forensics Challenge: Disk Image Generation")
    print(f"[*] Output: {output_file}")
    
    # File content to hide - contains fragment 42
    secret_content = b"AES_KEY_SUFFIX=_42_truth\nFRAGMENT=42\nPLATFORM_YEAR=2010\n"
    viminfo_name = b".viminfo"
    
    # For simplicity, we'll create a raw "disk" that contains:
    # 1. Boot sector (simulated)
    # 2. File data (viminfo content)
    # 3. Directory entry (partially deleted)
    # 4. Some padding and noise
    
    disk_data = bytearray(0x10000)  # 64KB simple disk
    
    # ============================================
    # SECTOR 0: Boot sector (MBR/VBR simulation)
    # ============================================
    boot = bytearray(512)
    boot[0:4] = b'\xeb\x3c\x90'  # JMP instruction
    boot[3:11] = b'FORGOTTEN'    # OEM ID
    boot[11:13] = struct.pack('<H', 512)  # Bytes per sector
    boot[13] = 8  # Sectors per cluster
    boot[14:16] = struct.pack('<H', 1)  # Reserved sectors
    boot[16] = 2  # Number of FATs
    boot[17:19] = struct.pack('<H', 224)  # Root entries
    boot[19:21] = struct.pack('<H', 0x2000)  # Total sectors
    boot[21] = 0xF0  # Media descriptor (floppy)
    boot[22:24] = struct.pack('<H', 9)  # Sectors per FAT
    boot[23:25] = struct.pack('<H', 18)  # Sectors per track
    boot[25:27] = struct.pack('<H', 2)  # Heads
    boot[510:512] = b'\x55\xaa'  # Boot signature
    
    # Add hint in boot sector
    boot[200:220] = b'FORGOTTEN_PLATFORM'
    
    disk_data[0:512] = boot
    
    # ============================================
    # SECTOR 1-2: FAT tables
    # ============================================
    fat_sector = bytearray(512)
    fat_sector[0:3] = b'\xf0\xff\xff'  # FAT signature
    fat_sector[3:5] = struct.pack('<H', 0xffff)  # EOF marker
    fat_sector[5:7] = struct.pack('<H', 0xffff)  # EOF marker for data cluster
    
    disk_data[512:1024] = fat_sector
    disk_data[1024:1536] = fat_sector
    
    # ============================================
    # SECTOR 3-4: Root directory with deleted entry
    # ============================================
    root_dir = bytearray(512)
    
    # Directory entry 0: Some normal file
    entry = bytearray(32)
    entry[0:8] = b'README  '
    entry[8:11] = b'TXT'
    entry[11] = 0x20  # Attributes: archive
    entry[22:24] = struct.pack('<H', 1)  # Start cluster
    entry[28:32] = struct.pack('<I', 100)  # File size
    
    root_dir[0:32] = entry
    
    # Directory entry 1: DELETED marker (0xE5) + .viminfo
    deleted_entry = bytearray(32)
    deleted_entry[0] = 0xE5  # Deleted marker
    deleted_entry[1:8] = b'VIMINFO'
    deleted_entry[8:11] = b'   '
    deleted_entry[11] = 0x20  # Attributes
    deleted_entry[22:24] = struct.pack('<H', 2)  # Start cluster
    deleted_entry[28:32] = struct.pack('<I', len(secret_content))  # File size
    
    root_dir[32:64] = deleted_entry
    
    disk_data[1536:2048] = root_dir
    
    # ============================================
    # Data clusters: Place file content
    # (This is where carving tools will find it)
    # ============================================
    # Cluster 1: README file content
    readme_content = b"Welcome to Forgotten CTF Platform 2010\nLegacy disk image for forensics challenge\n"
    disk_data[2048:2048+len(readme_content)] = readme_content
    
    # Cluster 2: .viminfo file content (will appear as deleted but recoverable)
    viminfo_offset = 2048 + 4096  # Cluster 2 at offset
    disk_data[viminfo_offset:viminfo_offset+len(secret_content)] = secret_content
    
    # Add some noise/slack space to make it more realistic
    noise_offset = viminfo_offset + len(secret_content)
    disk_data[noise_offset:noise_offset+200] = b'\x00' * 200
    
    # ============================================
    # Recovery hint: Embed the secret in multiple places
    # ============================================
    # Add as comment in data area (for easier string recovery)
    hint_offset = 0xA000
    disk_data[hint_offset:hint_offset+len(secret_content)] = secret_content
    
    # Add unallocated space hint
    hint_offset2 = 0xB000
    disk_data[hint_offset2:hint_offset2+50] = b"Hint: carving will find the AES_KEY_SUFFIX in unallocated space\n"
    
    # ============================================
    # Write disk image
    # ============================================
    with open(output_file, 'wb') as f:
        f.write(disk_data)
    
    print(f"[✓] Disk image created: {output_file} ({len(disk_data)} bytes)")
    print(f"\n[*] Recovery methods:")
    print(f"    1. strings {output_file} | grep AES_KEY")
    print(f"    2. hexdump -C {output_file} | grep -A2 -B2 'AES_KEY'")
    print(f"    3. photorec (formal forensics tool)")
    print(f"    4. file carving with magic bytes")
    
    return output_file

def verify_recovery(disk_file='disk.img'):
    """Verify that the secret can be recovered"""
    print(f"\n[*] Verifying recovery capability...")
    
    with open(disk_file, 'rb') as f:
        image = f.read()
    
    secret = b"AES_KEY_SUFFIX=_42_truth"
    
    if secret in image:
        offset = image.find(secret)
        print(f"[✓] Secret found at offset 0x{offset:x}")
        print(f"[✓] Content: {secret.decode()}")
        print(f"[✓] Fragment obtainable via carving")
        return True
    else:
        print(f"[✗] Secret not found in disk image")
        return False

def main():
    import sys
    output = sys.argv[1] if len(sys.argv) > 1 else 'disk.img'
    
    create_vfat_disk_image(output)
    verify_recovery(output)

if __name__ == '__main__':
    main()
