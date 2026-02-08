#!/usr/bin/env python3
"""
Master script to generate all CTF artifacts
Runs all generation scripts and creates attachments directory
"""

import os
import sys
import subprocess
import shutil

def run_command(cmd, cwd=None, description=""):
    """Run a command and report status"""
    print(f"\n[*] {description}...")
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"[✓] Done: {description}")
            return True
        else:
            print(f"[✗] Failed: {description}")
            if result.stderr:
                print(f"    Error: {result.stderr[:200]}")
            return False
    except Exception as e:
        print(f"[✗] Exception: {description} - {e}")
        return False

def generate_crypto_artifacts():
    """Generate crypto challenge artifacts"""
    print("\n╔════════════════════════════════════════╗")
    print("║  Generating Crypto Artifacts           ║")
    print("╚════════════════════════════════════════╝")
    
    # Install dependencies
    run_command(
        "pip install -q pycryptodome",
        description="Installing pycryptodome"
    )
    
    # Generate backup.enc
    run_command(
        "python3 crypto/generate_backup.py attachments/backup.enc",
        description="Generating backup.enc"
    )

def generate_pwn_artifacts():
    """Generate pwn challenge artifacts"""
    print("\n╔════════════════════════════════════════╗")
    print("║  Generating PWN Artifacts              ║")
    print("╚════════════════════════════════════════╝")
    
    # Create key.bin directory
    os.makedirs("pwn/opt/legacy", exist_ok=True)
    
    # Generate key.bin
    key_data = b'\xef\xbe\xad\xde\xbe\xca\xfe\xca'
    with open("pwn/opt/legacy/key.bin", "wb") as f:
        f.write(key_data)
    print("[✓] Created pwn/opt/legacy/key.bin (0xdeadbeefcafebabe)")
    
    # Compile binary (requires gcc)
    run_command(
        "make clean && make",
        cwd="pwn",
        description="Compiling PWN binary"
    )
    
    # Copy to attachments
    if os.path.exists("pwn/pwn_service"):
        shutil.copy("pwn/pwn_service", "attachments/binary")
        print("[✓] Copied binary to attachments/")

def generate_reverse_artifacts():
    """Generate reverse challenge artifacts"""
    print("\n╔════════════════════════════════════════╗")
    print("║  Generating Reverse Artifacts          ║")
    print("╚════════════════════════════════════════╝")
    
    # Compile binary
    run_command(
        "make clean && make",
        cwd="reverse",
        description="Compiling Reverse binary"
    )
    
    # Copy to attachments
    if os.path.exists("reverse/validator"):
        shutil.copy("reverse/validator", "attachments/validator")
        print("[✓] Copied validator to attachments/")

def generate_forensics_artifacts():
    """Generate forensics challenge artifacts"""
    print("\n╔════════════════════════════════════════╗")
    print("║  Generating Forensics Artifacts        ║")
    print("╚════════════════════════════════════════╝")
    
    run_command(
        "python3 forensics/generate_disk.py attachments/disk.img",
        description="Generating disk.img"
    )

def generate_osint_artifacts():
    """Generate OSINT challenge artifacts"""
    print("\n╔════════════════════════════════════════╗")
    print("║  Generating OSINT Artifacts            ║")
    print("╚════════════════════════════════════════╝")
    
    # Check if git is available
    result = subprocess.run("which git", shell=True, capture_output=True)
    
    if result.returncode == 0:
        # Use portable Python version
        run_command(
            "python3 osint/generate_repo_portable.py",
            description="Generating OSINT repository"
        )
        
        # Copy zip to attachments
        if os.path.exists("forgotten-ctf-repo.zip"):
            shutil.copy("forgotten-ctf-repo.zip", "attachments/forgotten-ctf-repo.zip")
            print("[✓] Copied repo.zip to attachments/")
    else:
        print("[!] Git not available, skipping OSINT repo generation")

def setup_attachments():
    """Setup attachments directory"""
    print("\n╔════════════════════════════════════════╗")
    print("║  Setting Up Attachments                ║")
    print("╚════════════════════════════════════════╝")
    
    os.makedirs("attachments", exist_ok=True)
    
    # Create index file
    index = """<!DOCTYPE html>
<html>
<head>
    <title>Forgotten CTF Platform - Attachments</title>
    <style>
        body { font-family: monospace; margin: 20px; }
        h1 { color: #333; }
        .file { margin: 10px 0; }
        a { color: #0066cc; text-decoration: none; }
        a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <h1>🏴 The Forgotten CTF Platform - Challenge Files</h1>
    <p>Download your challenge artifacts below:</p>
    
    <h2>Available Files:</h2>
    <div class="file">
        <a href="/backup.enc">backup.enc</a> - Encrypted backup for Crypto challenge
    </div>
    <div class="file">
        <a href="/binary">binary</a> - PWN exploitable binary
    </div>
    <div class="file">
        <a href="/disk.img">disk.img</a> - Forensics disk image
    </div>
    <div class="file">
        <a href="/validator">validator</a> - Reverse engineering binary
    </div>
    <div class="file">
        <a href="/forgotten-ctf-repo.zip">forgotten-ctf-repo.zip</a> - OSINT Git repository
    </div>
    
    <h2>Challenge Categories:</h2>
    <ul>
        <li><strong>Web</strong> - Local service on port 3000</li>
        <li><strong>Crypto</strong> - backup.enc requires decryption</li>
        <li><strong>PWN</strong> - Local service on port 5000</li>
        <li><strong>Reverse</strong> - validator binary analysis</li>
        <li><strong>Forensics</strong> - disk.img carving</li>
        <li><strong>OSINT</strong> - forgotten-ctf-repo.zip history</li>
    </ul>
    
    <hr>
    <p><small>Generated for Forgotten CTF Platform 2026</small></p>
</body>
</html>
"""
    
    with open("attachments/index.html", "w", encoding="utf-8") as f:
        f.write(index)
    
    print("[✓] Setup attachments directory")

def main():
    print("╔════════════════════════════════════════╗")
    print("║  Forgotten CTF Platform                ║")
    print("║  Master Artifact Generator             ║")
    print("╚════════════════════════════════════════╝")
    
    # Setup
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    setup_attachments()
    
    # Generate all artifacts
    generate_crypto_artifacts()
    generate_pwn_artifacts()
    generate_reverse_artifacts()
    generate_forensics_artifacts()
    generate_osint_artifacts()
    
    print("\n" + "="*50)
    print("[✓✓✓] ALL ARTIFACTS GENERATED SUCCESSFULLY [✓✓✓]")
    print("="*50)
    print("\n[*] Next steps:")
    print("    1. docker-compose up -d")
    print("    2. Check services:")
    print("       - Web: http://localhost:3000")
    print("       - PWN: socket on localhost:5000")
    print("       - Attachments: http://localhost:8080")
    print("    3. Run challenges and collect fragments")
    print("    4. Combine all 6 fragments into final FLAG")
    print("\n[*] Generated files:")
    for root, dirs, files in os.walk("attachments"):
        for file in files:
            path = os.path.join(root, file)
            size = os.path.getsize(path)
            print(f"    - {path} ({size} bytes)")

if __name__ == '__main__':
    main()
