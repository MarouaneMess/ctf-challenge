#!/bin/bash
# OSINT Challenge: Generate local Git repository with history
# Contains historical commits with secret clues

REPO_NAME="forgotten-ctf-repo"
ZIP_OUTPUT="forgotten-ctf-repo.zip"

echo "[*] OSINT Challenge: Git History Generation"
echo "[*] Creating repository: $REPO_NAME"

# Create temporary directory
rm -rf "$REPO_NAME" __pycache__
mkdir -p "$REPO_NAME"
cd "$REPO_NAME"

# Initialize git repo
git init
git config user.email "ctf@forgotten.local"
git config user.name "CTF Admin 2010"

# ============================================
# Commit 1: Initial platform setup
# ============================================
echo "[*] Commit 1: Initial setup"

cat > README.md << 'EOF'
# The Forgotten CTF Platform

Legacy competition platform from 2010.

## Initial Release

Basic infrastructure setup for CTF competitions.
EOF

cat > config.json << 'EOF'
{
  "platform_name": "Forgotten CTF",
  "version": "2010.1.0",
  "environment": "legacy"
}
EOF

git add .
git commit -m "Initial commit: Platform setup v2010.1.0"

# ============================================
# Commit 2: User management module
# ============================================
echo "[*] Commit 2: User module"

cat > users.py << 'EOF'
# User management module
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
EOF

git add users.py
git commit -m "Add user management module"

# ============================================
# Commit 3: Crypto utilities
# ============================================
echo "[*] Commit 3: Crypto module"

cat > crypto_utils.py << 'EOF'
# Encryption utilities
import hashlib

def derive_key(server_key, suffix):
    """
    Derive encryption key from components.
    Used in backup encryption.
    """
    combined = server_key + suffix
    # Key derivation: simple concatenation + padding
    return combined[:32]

# Example usage (values must be discovered in challenges)
# SERVER_KEY = "???" # Find in Web challenge
# SUFFIX = "???" # Find in Forensics challenge
# DERIVED_KEY = derive_key(SERVER_KEY, SUFFIX)
EOF

git add crypto_utils.py
git commit -m "Add cryptographic utilities for key derivation"

# ============================================
# Commit 4: Sensitive data commit (to be found)
# ============================================
echo "[*] Commit 4: Configuration (with secrets in history)"

cat > .env.legacy << 'EOF'
# LEGACY CONFIGURATION - NEVER COMMIT IN PRODUCTION
# But this is what happened in 2010...

# Platform metadata
PLATFORM_NAME=forgotten-ctf
PLATFORM_VERSION=2010.1.0

# Fragment discovered in old commits
final_word=truUUth
osint_fragment=truUUth

# Backend settings
DB_HOST=localhost
DB_PORT=5432
DB_USER=ctf_admin

# Coffee supply tracking (easter egg)
coffee_supply_code=C0FF33

# Hint for final assembly
assembly_suffix=1S_H3R333

# Development note
SECRET_HINT="Platform fragments scattered across infrastructure"
EOF

git add .env.legacy
git commit -m "Add environment configuration"

# ============================================
# Commit 5: Platform rebuild notes
# ============================================
echo "[*] Commit 5: Migration notes"

cat > MIGRATION_NOTES.md << 'EOF'
# Platform Migration Notes

## To-Do for 2024 Recovery

- [ ] Rebuild the entire infrastructure
- [ ] Migrate from legacy systems
- [ ] Verify all components work
- [ ] Key components: server_key, aes_suffix, deadbeef_token, rebuild_status

## Legacy Fragment Tracking

Platform uses distributed fragments:
1. Web service: server key component
2. PWN challenge: memory hash
3. Reverse validator: license keyword
4. Forensics: disk recovery suffix
5. Git history: final_word discovery
6. Easter egg: coffee supply code

## Commands to recover

```
git log --all --grep="truth"
git show <commit>
git log -p --all | grep -i "final_word"
```
EOF

git add MIGRATION_NOTES.md
git commit -m "Add migration notes for future recovery"

# ============================================
# Commit 6: Obfuscate / Minor update
# ============================================
echo "[*] Commit 6: Code cleanup"

cat > test.py << 'EOF'
# Test script
def test_platform():
    print("Platform test OK")
    return True
EOF

git add test.py
git commit -m "Add test script and minor cleanup"

# ============================================
# Show git log (for demo)
# ============================================
echo ""
echo "╔════════════════════════════════════════╗"
echo "║   Git Repository Created Successfully  ║"
echo "╚════════════════════════════════════════╝"
echo ""
echo "[*] Git Log:"
git log --oneline

echo ""
echo "[*] To find the secret:"
echo "    git log --all"
echo "    git log --grep='truth'"
echo "    git show <commit-hash>"
echo "    grep -r 'final_word' ."
echo ""

# ============================================
# Create zip archive
# ============================================
cd ..

echo "[*] Creating archive: $ZIP_OUTPUT"
zip -r "$ZIP_OUTPUT" "$REPO_NAME" > /dev/null 2>&1

if [ -f "$ZIP_OUTPUT" ]; then
    SIZE=$(du -h "$ZIP_OUTPUT" | cut -f1)
    echo "[✓] Archive created: $ZIP_OUTPUT ($SIZE)"
else
    echo "[!] Failed to create archive"
fi

echo ""
echo "[✓✓✓] OSINT Repository Setup Complete [✓✓✓]"
echo ""
echo "Fragment to find: final_word=truth"
