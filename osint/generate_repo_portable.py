#!/usr/bin/env python3
"""
OSINT Challenge: Generate Git repository with history
More portable than bash script.
"""

import os
import subprocess
import shutil
import zipfile

def run_git(cmd, cwd):
    """Execute git command in directory"""
    full_cmd = f"git -C {cwd} {cmd}"
    result = subprocess.run(full_cmd, shell=True, capture_output=True, text=True)
    return result.returncode == 0, result.stdout, result.stderr

def create_osint_repo(repo_name='forgotten-ctf-repo'):
    """Create Git repository with sensitive history"""
    
    print("╔════════════════════════════════════════╗")
    print("║  OSINT Challenge: Git Repository Gen   ║")
    print("╚════════════════════════════════════════╝\n")
    
    print(f"[*] Repository: {repo_name}")
    
    # Clean if exists
    if os.path.exists(repo_name):
        shutil.rmtree(repo_name)
    
    os.makedirs(repo_name)
    
    # Initialize repo
    print("[*] Initializing git repository...")
    run_git("init", repo_name)
    run_git('config user.email "ctf@forgotten.local"', repo_name)
    run_git('config user.name "CTF Admin 2010"', repo_name)
    
    # ============================================
    # Commit 1: Initial setup
    # ============================================
    print("[*] Commit 1: Initial setup")
    
    readme = """# The Forgotten CTF Platform

Legacy competition platform from 2010.

## Initial Release

Basic infrastructure setup for CTF competitions.
"""
    
    config = """{
  "platform_name": "Forgotten CTF",
  "version": "2010.1.0",
  "environment": "legacy"
}
"""
    
    with open(os.path.join(repo_name, 'README.md'), 'w') as f:
        f.write(readme)
    
    with open(os.path.join(repo_name, 'config.json'), 'w') as f:
        f.write(config)
    
    run_git("add .", repo_name)
    run_git('commit -m "Initial commit: Platform setup v2010.1.0"', repo_name)
    
    # ============================================
    # Commit 2: User module
    # ============================================
    print("[*] Commit 2: User management")
    
    users_py = """# User management module
class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.role = "user"

# Default users for testing
USERS = {
    "admin": "weak_password_123",
    "ctf_admin": "ctf_admin_2010"
}
"""
    
    with open(os.path.join(repo_name, 'users.py'), 'w') as f:
        f.write(users_py)
    
    run_git("add users.py", repo_name)
    run_git('commit -m "Add user management module"', repo_name)
    
    # ============================================
    # Commit 3: Crypto utilities (with key hint)
    # ============================================
    print("[*] Commit 3: Crypto utilities")
    
    crypto = """# Encryption utilities
import hashlib

def derive_key(server_key, suffix):
    \"\"\"
    Derive encryption key from components.
    Used in backup encryption.
    Components from other challenges:
    - server_key: from Web challenge
    - suffix: from Forensics excavation
    \"\"\"
    combined = server_key + suffix
    return combined[:32]

# Example usage (values must be discovered in challenges)
# SERVER_KEY = "???" # Find in Web challenge
# SUFFIX = "???" # Find in Forensics challenge
# DERIVED_KEY = derive_key(SERVER_KEY, SUFFIX)
"""
    
    with open(os.path.join(repo_name, 'crypto_utils.py'), 'w') as f:
        f.write(crypto)
    
    run_git("add crypto_utils.py", repo_name)
    run_git('commit -m "Add cryptographic utilities"', repo_name)
    
    # ============================================
    # Commit 4: CRITICAL - Configuration with secrets
    # ============================================
    print("[*] Commit 4: Sensitive configuration")
    
    env_legacy = """# LEGACY CONFIGURATION - SECURITY INCIDENT
# Secrets accidentally committed in 2010

PLATFORM_NAME=forgotten-ctf
PLATFORM_VERSION=2010.1.0

# Fragment discovered in old commits
final_word=truUUth
osint_fragment=truUUth

# Backend
DB_HOST=localhost
DB_PORT=5432
DB_USER=ctf_admin

# Coffee supply tracking (easter egg)
coffee_supply_code=C0FF33

# Hint for final assembly
assembly_suffix=1S_H3R333

# Development note
SECRET_HINT="Platform fragments scattered across infrastructure"
"""
    
    with open(os.path.join(repo_name, '.env.legacy'), 'w') as f:
        f.write(env_legacy)
    
    run_git("add .env.legacy", repo_name)
    run_git('commit -m "Add environment variables"', repo_name)
    
    # ============================================
    # Commit 5: Migration documentation
    # ============================================
    print("[*] Commit 5: Migration notes")
    
    migration = """# Platform Migration Guide (2024)

## Recovery Steps

To rebuild the forgotten platform, extract these fragments:

1. **Web Challenge**: Exploit debug endpoint for key component
2. **Crypto Challenge**: Decrypt backup with derived key
3. **PWN Challenge**: Exploit binary to leak memory values
4. **Reverse Challenge**: Discover correct validator input
5. **Forensics Challenge**: Recover deleted data from disk
6. **OSINT Challenge**: Search git history for fragments (YOU ARE HERE)

## Git Commands to Discover

```bash
# View all commits
git log --oneline

# Find commits mentioning truth
git log --grep="truth"

# Show specific commit
git show <hash>

# Search file history
git log -p --all | grep "final_word"

# Alternative search
grep -r "final_word" .
```

## Challenge Interconnections

- Web -> Crypto (key derivation)
- Forensics -> Crypto (suffix component)  
- Pwn -> Reverse (value transformation)
- OSINT -> All (final assembly fragment)

Fragments must be combined in the proper format and order.
"""
    
    with open(os.path.join(repo_name, 'MIGRATION.md'), 'w') as f:
        f.write(migration)
    
    run_git("add MIGRATION.md", repo_name)
    run_git('commit -m "Add migration documentation"', repo_name)
    
    # ============================================
    # Commit 6: Code update (clean)
    # ============================================
    print("[*] Commit 6: Code cleanup")
    
    test = """# Test script
def test_platform():
    print("CTF Platform 2010 - Test OK")
    return True

if __name__ == "__main__":
    test_platform()
"""
    
    with open(os.path.join(repo_name, 'test.py'), 'w') as f:
        f.write(test)
    
    run_git("add test.py", repo_name)
    run_git('commit -m "Add tests"', repo_name)
    
    # ============================================
    # Show repository status
    # ============================================
    print("\n" + "="*50)
    print("[✓] Repository created successfully")
    print("="*50)
    
    success, stdout, _ = run_git("log --oneline", repo_name)
    print("\nCommit history:")
    for line in stdout.strip().split('\n'):
        print(f"  {line}")
    
    print("\n[*] To find the OSINT fragment:")
    print("    1. Extract the zip file")
    print("    2. cd forgotten-ctf-repo")
    print("    3. grep -r 'final_word' . ")
    print("    4. Or: git log --all")
    print("    5. Fragment: truUUth")
    print("    6. Easter eggs: C0FF33, 1S_H3R333")
    
    return repo_name

def create_zip(repo_name='forgotten-ctf-repo', output='forgotten-ctf-repo.zip'):
    """Create zip archive of repository"""
    
    print(f"\n[*] Creating archive: {output}")
    
    if os.path.exists(output):
        os.remove(output)
    
    with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(repo_name):
            # Skip .git internals if needed
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path)
                zf.write(file_path, arcname)
    
    size = os.path.getsize(output) / 1024
    print(f"[✓] Archive created: {output} ({size:.1f} KB)")
    
    return output

def main():
    import sys
    
    repo = sys.argv[1] if len(sys.argv) > 1 else 'forgotten-ctf-repo'
    
    # Create repository
    create_osint_repo(repo)
    
    # Create zip
    create_zip(repo, f"{repo}.zip")
    
    print("\n" + "="*50)
    print("[✓✓✓] OSINT Challenge Setup Complete [✓✓✓]")
    print("="*50)

if __name__ == '__main__':
    main()
