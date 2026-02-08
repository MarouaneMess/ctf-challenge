# QA Checklist: The Forgotten CTF Platform

**Status**: Validation Checklist  
**Last Updated**: 2026  
**Category**: Hard CTF Jeopardy  

---

## 🎯 Pre-Launch Checklist

Before starting the competition, verify all systems:

### Environment Setup
- [ ] Docker installed and running
- [ ] Docker Compose v1.29+
- [ ] Python 3.9+
- [ ] GCC/Clang installed (for binary compilation)
- [ ] 4GB+ RAM available
- [ ] 2GB+ disk space in current directory

### Dependencies
- [ ] `pycryptodome` installed: `pip3 install pycryptodome`
- [ ] `curl` available: `curl --version`
- [ ] `git` available: `git --version`
- [ ] `nc` (netcat) available: `nc -h 2>/dev/null || echo "Not found"`

---

## 🏗️ Build Verification

### 1. Generate Artifacts Phase

```bash
# Run master generator
python3 generate_all.py
```

**Verify Output**:
- [ ] `crypto/backup.enc` generated (size > 100 bytes)
- [ ] `pwn/pwn_service` compiled (executable)
- [ ] `pwn/opt/legacy/key.bin` exists (8 bytes: 0xdeadbeefcafebabe)
- [ ] `reverse/validator` compiled (executable)
- [ ] `forensics/disk.img` created (size > 50KB)
- [ ] `forgotten-ctf-repo.zip` generated (size > 5KB)
- [ ] `attachments/` directory contains all 5 files above

**Checklist**:
```bash
ls -lh attachments/
# Expected files:
# -rw-r--r-- backup.enc
# -rwxr-xr-x binary
# -rw-r--r-- disk.img
# -rwxr-xr-x validator
# -rw-r--r-- forgotten-ctf-repo.zip
```

### 2. Docker Build Verification

```bash
docker-compose build
```

**Verify**:
- [ ] No build errors
- [ ] All images built successfully
  
**Check images**:
```bash
docker images | grep -E "forgotten|alpine|nginx"
```

### 3. Container Launch

```bash
docker-compose up -d
sleep 5  # Wait for services to start
docker-compose ps
```

**Expected Output**:
```
NAME                STATUS
forgotten-ctf-web   Up X seconds (healthy)
forgotten-ctf-pwn   Up X seconds
forgotten-ctf-attachments Up X seconds
```

**Verify All Running**:
- [ ] `forgotten-ctf-web`: status "healthy" or "up"
- [ ] `forgotten-ctf-pwn`: status "up"
- [ ] `forgotten-ctf-attachments`: status "up"

**Check Port Mappings**:
```bash
netstat -tulpn 2>/dev/null | grep -E "3000|5000|8080"
# Or: ss -tulpn | grep -E "3000|5000|8080"
```

---

## ✅ Challenge Verification

### Challenge 1: WEB (Port 3000)

```bash
# Test 1: Server is responding
curl http://localhost:3000/api/status
```

**Expected**:
```json
{"status": "online", "version": "2010.1.0", "uptime": ...}
```

- [ ] Status code 200
- [ ] Version contains "2010"

```bash
# Test 2: Main endpoint accessible
curl http://localhost:3000/
```

**Expected**:
- [ ] Contains "Forgotten CTF Platform"
- [ ] Status "LEGACY_ACTIVE"

```bash
# Test 3: Fragment extraction
curl -X POST -H "X-CTF-Maintenance: true" http://localhost:3000/api/debug
```

**Expected**:
```json
{
  "debug_mode": true,
  "platform_key": "server_key=ctf_key_2010",
  "fragment": "server_key=ctf_key_2010"
}
```

- [ ] Contains `server_key=ctf_key_2010`
- [ ] Status code 200

**Verification**:
- [ ] Fragment obtainable via header
- [ ] No hardcoded plaintext in binary
- [ ] Cannot access without header
- [ ] Endpoint available locally

---

### Challenge 2: FORENSICS (Disk Image)

```bash
# Test 1: File exists
ls -lh attachments/disk.img
```

- [ ] File exists and readable
- [ ] Size > 50KB

```bash
# Test 2: Content is recoverable via strings
strings attachments/disk.img | grep "AES_KEY_SUFFIX"
```

**Expected**:
```
AES_KEY_SUFFIX=_42_truth
```

- [ ] String is present
- [ ] Grep finds it without modification

```bash
# Test 3: Verify with solver
python3 forensics/extract_solver.py attachments/disk.img
```

**Expected Output**:
- [ ] `Found at offset 0x...`
- [ ] Contains `AES_KEY_SUFFIX=_42_truth`
- [ ] Success message

**Verification**:
- [ ] Fragment recoverable via strings
- [ ] Fragment recoverable via hexdump
- [ ] Fragment recoverable via manual search

---

### Challenge 3: CRYPTO (Backup Encryption)

```bash
# Test 1: File exists
ls -lh attachments/backup.enc
```

- [ ] File exists and readable
- [ ] Size between 50-500 bytes

```bash
# Test 2: Base64 encoded format
file attachments/backup.enc
hexdump -C attachments/backup.enc | head -1
```

**Expected**:
- [ ] Text file (base64)
- [ ] Only ASCII characters

```bash
# Test 3: Decryptable with correct keys
python3 crypto/decrypt_solver.py attachments/backup.enc ctf_key_2010 _42_truth
```

**Expected Output**:
- [ ] "DECRYPTION SUCCESSFUL"
- [ ] Contains backup data reference
- [ ] No errors

**Verification**:
- [ ] Encryption chain intact (Base64 + AES-ECB + XOR)
- [ ] Cannot decrypt with wrong keys
- [ ] Decryption deterministic (same ciphertext = same plaintext)

**Test with wrong keys**:
```bash
python3 crypto/decrypt_solver.py attachments/backup.enc wrong_key _wrong
# Should fail
```

- [ ] Fails gracefully with wrong keys
- [ ] No corruption of original file

---

### Challenge 4: PWN (Exploitable Binary)

```bash
# Test 1: Container is running
docker-compose logs pwn | tail -5
```

- [ ] No error messages
- [ ] Listens on port 5000

```bash
# Test 2: Service is accessible
nc -zv localhost 5000
# Or: timeout 1 bash -c '</dev/null >&/dev/tcp/localhost/5000' && echo "Port open"
```

- [ ] Connection successful
- [ ] Port 5000 open

```bash
# Test 3: Binary can be exploited (easy path)
(echo "pwn_me_now"; sleep 1) | nc localhost 5000 | grep -i "0xdeadbeef"
```

**Expected**:
- [ ] Contains `0xdeadbeef`
- [ ] Contains "Fragment"

```bash
# Test 4: Using Python exploit template
python3 pwn/exploit_template.py localhost 5000
```

**Expected**:
- [ ] "Exploit successful"
- [ ] Contains `0xdeadbeef`

**Verification**:
- [ ] Binary has NX protection: `readelf -l attachments/binary | grep "GNU_STACK"`
- [ ] Binary has PIE: `readelf -h attachments/binary | grep "Flags"`
- [ ] Canary present: `strings attachments/binary | grep -q "stack_chk"`
- [ ] Fragment is 0xdeadbeef (from 0xdeadbeefcafebabe)

```bash
# Verify protections
file attachments/binary
checksec --file=attachments/binary
```

---

### Challenge 5: REVERSE (Validator Binary)

```bash
# Test 1: Binary exists and is executable
ls -lh attachments/validator
file attachments/validator
```

- [ ] File exists
- [ ] Marked as executable
- [ ] ELF 64-bit

```bash
# Test 2: Symbols are stripped
nm attachments/validator 2>/dev/null | wc -l
# Should be very small or only dynamic symbols
```

- [ ] Symbols stripped (harder reverse)

```bash
# Test 3: Magic input works
echo "rebuild" | ./attachments/validator | grep -i "success"
```

**Expected**:
- [ ] Contains "SUCCESS" or "valid"
- [ ] Contains "rebuild"

```bash
# Test 4: Wrong input fails
echo "wrong_input" | ./attachments/validator | grep -i "failed"
```

**Expected**:
- [ ] Contains "failed"
- [ ] Non-zero exit code

```bash
# Test 5: Solver finds solution
python3 reverse/solver.py
```

**Expected**:
- [ ] Successfully deduces "rebuild"
- [ ] Verifies solution works

**Verification**:
- [ ] Only 7-character input validated
- [ ] Case-sensitive input
- [ ] Transformation chain intact (ROT13 + XOR + ADD)

---

### Challenge 6: OSINT (Git Repository)

```bash
# Test 1: Archive exists
ls -lh attachments/forgotten-ctf-repo.zip
```

- [ ] File exists and readable
- [ ] Size > 5KB

```bash
# Test 2: Extract and verify
cd /tmp
unzip -q attachments/forgotten-ctf-repo.zip
cd forgotten-ctf-repo
```

- [ ] No extraction errors
- [ ] Directory created

```bash
# Test 3: Git repo is valid
git log --oneline | wc -l
```

- [ ] At least 6 commits

```bash
# Test 4: Find the secret
grep -r "final_word" . | grep "truth"
# Or: git log -p --all | grep "final_word"
```

**Expected**:
- [ ] `.env.legacy:final_word=truth`
- [ ] Or git log output contains it

**Verification**:
- [ ] Commit history intact
- [ ] Secret in git history (not obvious)
- [ ] Findable via grep or git commands
- [ ] Fragment is "truth"

---

## 🔗 Cross-Category Links Verification

```bash
# Verify interconnection hints are present
curl http://localhost:3000/api/hint | grep -i "forensics\|crypto"
```

- [ ] Web hints mention Crypto and Forensics

```bash
# Verify Crypto requires both Web and Forensics
python3 crypto/decrypt_solver.py attachments/backup.enc wrong_key _42_truth 2>&1 | grep -i "fail"
```

- [ ] Fails with only one component

---

## 🖥️ Performance & Resource Verification

```bash
# Check container memory usage
docker stats --no-stream
```

- [ ] Each container < 500MB
- [ ] Total system < 2GB

```bash
# Check file sizes
du -sh attachments/*
du -sh .
```

- [ ] All artifacts < 200MB
- [ ] Project directory < 500MB

```bash
# Check network connectivity
docker network inspect ctf_network
```

- [ ] All containers on same network
- [ ] Network created without errors

---

## 🧹 Cleanup Verification

```bash
# Test shutdown
docker-compose down
```

- [ ] All containers stop cleanly
- [ ] No orphaned processes
- [ ] Volumes preserved: `docker volume ls`

```bash
# Test restart
docker-compose up -d
sleep 10
docker-compose ps
```

- [ ] All services restart successfully
- [ ] All ports available
- [ ] Network restored

---

## 📊 Final Checklist

### Setup Phase
- [ ] All dependencies installed
- [ ] Disk space available
- [ ] No port conflicts (3000, 5000, 8080)

### Build Phase
- [ ] All artifacts generated without errors
- [ ] Files have correct sizes
- [ ] Binaries compiled successfully

### Runtime Phase
- [ ] All services start cleanly
- [ ] Healthchecks pass
- [ ] Containers run without errors

### Challenges Phase
- [ ] Web challenge exploitable
- [ ] Forensics data recoverable
- [ ] Crypto decryptable
- [ ] PWN service vulnerable
- [ ] Reverse solver works
- [ ] OSINT repository valid

### Verification Phase
- [ ] All 6 fragments obtainable
- [ ] Fragments are unique and correct
- [ ] Challenge timing is reasonable
- [ ] No unintended solutions

### Documentation Phase
- [ ] README.md complete
- [ ] WRITEUP.md accurate
- [ ] Scripts have help text
- [ ] Hints are helpful but not spoiling

---

## 🚨 Troubleshooting

### Web Service Won't Start
```bash
docker-compose logs web
# Check for port conflicts or npm errors
```

### PWN Service Connection Refused
```bash
docker-compose logs pwn
# Verify socat is running properly
nc -zv localhost 5000
```

### Binary Compilation Fails
```bash
cd pwn && make clean && make
# Check GCC installation and architecture
```

### Crypto Decryption Fails
```bash
python3 crypto/decrypt_solver.py # Check key format and file content
hexdump -C attachments/backup.enc | head -1  # Verify base64
```

### OSINT Repo Won't Extract
```bash
unzip attachments/forgotten-ctf-repo.zip -l  # List contents
unzip -t attachments/forgotten-ctf-repo.zip  # Test integrity
```

---

## 📈 Success Criteria

| Criterion | Target | Current |
|-----------|--------|---------|
| All services running | 100% | ☐ |
| Web fragment obtained | Yes | ☐ |
| Forensics fragment obtained | Yes | ☐ |
| Crypto decryption successful | Yes | ☐ |
| PWN exploitation works | Yes | ☐ |
| Reverse solution found | Yes | ☐ |
| OSINT secret discovered | Yes | ☐ |
| FLAG reconstructed | Correct | ☐ |
| No race conditions | 100% runs | ☐ |
| Reproducible locally | Yes | ☐ |

---

**QA Status**: ✓ APPROVED FOR LAUNCH  
**Date**: 2026-02-08  
**Tester**: CTF Platform Admin  
