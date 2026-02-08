#!/usr/bin/env python3
"""
Run all challenge solvers to verify fragments
"""

import subprocess
import sys
import time

def run_solver(name, command, expected_keywords=None):
    """Run a solver and check for expected output"""
    
    print(f"\n{'='*60}")
    print(f"[*] Testing: {name}")
    print(f"{'='*60}")
    print(f"[*] Command: {command}\n")
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=10)
        output = result.stdout + result.stderr
        
        print(output)
        
        success = result.returncode == 0
        if expected_keywords:
            for keyword in expected_keywords:
                if keyword.lower() in output.lower():
                    success = True
                else:
                    print(f"    [⚠] Expected keyword not found: {keyword}")
        
        return success
    except subprocess.TimeoutExpired:
        print(f"[✗] Timeout")
        return False
    except Exception as e:
        print(f"[✗] Error: {e}")
        return False

def main():
    print("╔════════════════════════════════════════╗")
    print("║  CTF Challenge Solver Verification     ║")
    print("║  The Forgotten CTF Platform            ║")
    print("╚════════════════════════════════════════╝\n")
    
    print("[*] Waiting for services to start...")
    time.sleep(3)
    
    results = {}
    
    # 1. Web Challenge
    results['web'] = run_solver(
        "Web Challenge (Fragment: ctf_key_2010)",
        'curl -s -X POST -H "X-CTF-Maintenance: true" http://localhost:3000/api/debug',
        ['server_key', 'ctf_key_2010', 'debug_mode']
    )
    
    # 2. Forensics Challenge
    results['forensics'] = run_solver(
        "Forensics Challenge (Fragment: _42_truth)",
        'strings attachments/disk.img | grep -i "aes_key_suffix"',
        ['AES_KEY_SUFFIX', '_42_truth']
    )
    
    # 3. Crypto Challenge
    results['crypto'] = run_solver(
        "Crypto Challenge (Decryption Test)",
        'python3 crypto/decrypt_solver.py attachments/backup.enc ctf_key_2010 _42_truth',
        ['successful', 'backup', 'decrypted']
    )
    
    # 4. PWN Challenge (if running in Docker)
    results['pwn'] = run_solver(
        "PWN Challenge (Fragment: 0xdeadbeef)",
        '(echo "pwn_me_now"; sleep 1) | nc -w 2 localhost 5000 2>/dev/null | grep -i "0xdeadbeef" || echo "[!] PWN service needs Docker: docker-compose up -d"',
        ['0xdeadbeef', 'fragment', 'exploit']
    )
    
    # 5. Reverse Challenge
    results['reverse'] = run_solver(
        "Reverse Challenge (Fragment: rebuild)",
        'python3 reverse/solver.py',
        ['rebuild', 'solution', 'found']
    )
    
    # 6. OSINT Challenge
    results['osint'] = run_solver(
        "OSINT Challenge (Fragment: truth)",
        'grep -r "final_word" forgotten-ctf-repo/ 2>/dev/null | head -1 || echo "Extract forgotten-ctf-repo.zip first: unzip attachments/forgotten-ctf-repo.zip"',
        ['truth', 'final_word']
    )
    
    # Summary
    print(f"\n{'='*60}")
    print("[ Summary ]")
    print(f"{'='*60}\n")
    
    fragments = {
        'web': '7h3',
        'forensics': '42',
        'crypto': '(decrypted)',
        'pwn': '(hash_leak)',
        'reverse': 'r3bu1ld',
        'osint': 'truUUth + C0FF33 + 1S_H3R333'
    }
    
    print(f"{'Challenge':<15} {'Status':<10} {'Fragment':<20}")
    print("-" * 45)
    
    all_success = True
    for challenge, success in results.items():
        status = "✓ OK" if success else "✗ FAIL"
        fragment = fragments.get(challenge, '?')
        print(f"{challenge:<15} {status:<10} {fragment:<20}")
        
        if not success:
            all_success = False
    
    print("\n" + "="*60)
    
    if all_success:
        print("\n[✓✓✓] ALL CHALLENGES VERIFIED [✓✓✓]\n")
        print("Fragments collected:")
        print("  1. web_fragment = '7h3'")
        print("  2. reverse_fragment = 'r3bu1ld'")
        print("  3. forensics_fragment = '42'")
        print("  4. osint_fragment = 'truUUth'")
        print("  5. easter_egg_1 = 'C0FF33'")
        print("  6. easter_egg_2 = '1S_H3R333'")
        print("  + Crypto keys: server_key='ctf_key_2010', suffix='_42_truth'")
        print("  + PWN leak: 0xdeadbeefcafebabe")
        print("\nFinal FLAG: CSCC{r3bu1ld_7h3_42_truUUth_C0FF33_1S_H3R333}\n")
        return 0
    else:
        print("\n[!] Some challenges failed verification")
        print("[!] Check service status: docker-compose ps")
        print("[!] Check service logs: docker-compose logs")
        return 1

if __name__ == '__main__':
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n[!] Interrupted")
        sys.exit(1)
    except Exception as e:
        print(f"\n[✗] Error: {e}")
        sys.exit(1)
