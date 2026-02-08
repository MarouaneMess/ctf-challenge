# Installation Guide: The Forgotten CTF Platform

---

## 🖥️ System Requirements

### Minimum Specs
- **OS**: Linux (Ubuntu 20.04+), WSL2, or macOS
- **CPU**: 2 cores minimum
- **RAM**: 4GB minimum (8GB recommended)
- **Disk**: 1GB free space
- **Docker**: 20.10+
- **Docker Compose**: 1.29+

### Supported Platforms
- ✓ Ubuntu 20.04 / 22.04 (Recommended)
- ✓ Debian 11+
- ✓ macOS 11+ (with Docker Desktop)
- ✓ WSL2 (Windows with WSL2)
- ✓ Any Linux with Docker support

---

## 📦 Installation Steps

### Step 1: Clone/Download the Challenge

```bash
# Option A: If distributed as zip
unzip forgotten-ctf-platform.zip
cd forgotten-ctf-platform

# Option B: If distributed as git repo
git clone <repo-url> forgotten-ctf-platform
cd forgotten-ctf-platform
```

### Step 2: Install Docker & Docker Compose

#### Ubuntu/Debian
```bash
sudo apt-get update
sudo apt-get install -y \
    docker.io \
    docker-compose \
    python3 \
    python3-pip \
    gcc \
    make \
    netcat
```

#### Verify Installation
```bash
docker --version
docker-compose --version
python3 --version
```

#### Configure Docker Permissions (Optional)
```bash
# Allow running Docker without sudo
sudo usermod -aG docker $USER
newgrp docker

# Verify
docker ps  # Should work without sudo
```

#### macOS (with Homebrew)
```bash
brew install docker docker-compose
brew install --cask docker  # If needed
python3 -m pip install --upgrade pip
```

### Step 3: Install Python Dependencies

```bash
pip3 install -r crypto/requirements.txt
# Or manually:
pip3 install pycryptodome
```

### Step 4: Generate Challenge Artifacts

```bash
# Make script executable (if needed)
chmod +x startup.sh generate_all.py

# Generate all challenge files
./startup.sh

# OR manually
python3 generate_all.py
```

**Expected Output**:
```
[✓] backup.enc generated
[✓] PWN binary compiled
[✓] Reverse binary compiled
[✓] disk.img created
[✓] OSINT repository created
[✓] Attachments prepared
```

### Step 5: Build Docker Images

```bash
docker-compose build
```

**Expected Output**:
```
Building forgotten-ctf-web ... done
Building forgotten-ctf-pwn ... done
Building forgotten-ctf-attachments ... done
```

### Step 6: Start Services

```bash
docker-compose up -d
sleep 5
docker-compose ps
```

**Expected Output**:
```
NAME                        STATUS
forgotten-ctf-web           Up 5 seconds (healthy)
forgotten-ctf-pwn           Up 5 seconds
forgotten-ctf-attachments   Up 5 seconds
```

---

## ✅ Verification

### Test Web Service
```bash
curl http://localhost:3000/api/status
# Expected: {"status":"online","version":"2010.1.0",...}
```

### Test PWN Service
```bash
nc -zv localhost 5000
# Expected: Connection to localhost 5000 port [tcp/*] succeeded!
```

### Test Attachments
```bash
curl http://localhost:8080/
# Expected: HTML index with file listings
```

### Verify Fragment Discovery
```bash
# Web fragment
curl -X POST -H "X-CTF-Maintenance: true" http://localhost:3000/api/debug

# Forensics fragment
strings attachments/disk.img | grep AES_KEY_SUFFIX

# Reverse fragment
echo "rebuild" | ./attachments/validator

# OSINT fragment
grep -r "final_word" forgotten-ctf-repo/
```

---

## 🚀 Quick Start

### Option 1: Automated (Easy)
```bash
./startup.sh
```

### Option 2: Manual Steps
```bash
# 1. Generate artifacts
python3 generate_all.py

# 2. Build containers
docker-compose build

# 3. Start services
docker-compose up -d

# 4. Verify
docker-compose ps
```

### Option 3: Development Mode
```bash
# Build but keep container in foreground (easier debugging)
docker-compose up --build web

# In another terminal, test:
curl http://localhost:3000
```

---

## 📁 Directory Structure After Setup

```
forgotten-ctf-platform/
├── README.md                    # Main documentation
├── INSTALL.md                   # This file
├── WRITEUP.md                   # Complete solution
├── QA_CHECKLIST.md              # Validation steps
├── startup.sh                   # Quick start script
├── generate_all.py              # Master artifact generator
├── docker-compose.yml           # Service orchestration
│
├── web/                         # Web challenge
│   ├── Dockerfile
│   ├── app.js
│   ├── package.json
│   └── .env.example
│
├── pwn/                         # PWN challenge
│   ├── Dockerfile
│   ├── source.c
│   ├── Makefile
│   └── opt/legacy/key.bin
│
├── reverse/                     # Reverse challenge
│   ├── Makefile
│   ├── source.c
│   └── solver.py
│
├── forensics/                   # Forensics challenge
│   ├── generate_disk.py
│   └── extract_solver.py
│
├── crypto/                      # Crypto challenge
│   ├── generate_backup.py
│   ├── decrypt_solver.py
│   └── requirements.txt
│
├── osint/                       # OSINT challenge
│   ├── generate_repo_portable.py
│   └── generate_repo.sh
│
└── attachments/                 # Challenge files (generated)
    ├── backup.enc
    ├── binary
    ├── disk.img
    ├── validator
    └── forgotten-ctf-repo.zip
```

---

## 🔧 Configuration & Customization

### Change Ports
Edit `docker-compose.yml`:
```yaml
ports:
  - "3000:3000"    # Change to "3001:3000" for different host port
  - "5000:5000"    # Change to "5001:5000" for different host port
  - "8080:80"      # Change to "8081:80" for different host port
```

Then restart:
```bash
docker-compose down
docker-compose up -d
```

### Adjust Security Levels
Edit challenge source code and recompile:

**Web**: `web/app.js` - Change header name or add difficulty
**PWN**: `pwn/source.c` - Add/remove protections
**Reverse**: `reverse/source.c` - Change transformation logic
**Crypto**: `crypto/generate_backup.py` - Modify encryption

After changes:
```bash
python3 generate_all.py
docker-compose build --no-cache
docker-compose down && docker-compose up -d
```

### Change FLAG
All occurrences of `CSCC{r3bu1ld_7h3_42_truUUth_C0FF33_1S_H3R333}` should be updated in:
- `WRITEUP.md`
- `docs/` (if exists)
- Challenge descriptions

Search/replace:
```bash
grep -r "r3bu1ld_7h3_42_truUUth" . --include="*.md" --include="*.py" --include="*.js"
```

---

## 🐛 Troubleshooting

### Issue: Port Already in Use
```bash
# Find what's using the port
lsof -i :3000    # macOS
netstat -tulpn | grep 3000  # Linux

# Kill the process or use different port
```

### Issue: Docker Permission Denied
```bash
# Solution 1: Add user to docker group
sudo usermod -aG docker $USER
newgrp docker

# Solution 2: Use sudo
sudo docker-compose up -d
```

### Issue: Out of Memory
```bash
# Increase Docker memory limit
# In Docker Desktop settings, or:

# Free up system memory
docker system prune -a
```

### Issue: Binary Compilation Fails
```bash
# Install build essentials
sudo apt-get install build-essential

# Force recompile
rm pwn/pwn_service reverse/validator
python3 generate_all.py
```

### Issue: Git OSINT Not Working
```bash
# Verify git is installed
git --version

# If not, install it
sudo apt-get install git

# Regenerate OSINT repo
python3 osint/generate_repo_portable.py
```

### Issue: Crypto Decryption Fails
```bash
# Verify pycryptodome is installed
python3 -c "from Crypto.Cipher import AES; print('OK')"

# If not, install it
pip3 install pycryptodome

# Regenerate backup
rm attachments/backup.enc
python3 crypto/generate_backup.py attachments/backup.enc
```

### Issue: Services Won't Start
```bash
# Check logs
docker-compose logs web
docker-compose logs pwn

# Rebuild from scratch
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d
```

---

## 🧹 Cleanup

### Remove Containers (Keep Data)
```bash
docker-compose stop
```

### Full Cleanup
```bash
docker-compose down -v
rm -rf attachments/
rm forgotten-ctf-repo.zip
```

### Remove Docker Images
```bash
docker-compose down --rmi all
```

---

## 📊 System Information

### Check Docker Status
```bash
docker ps
docker ps -a          # All containers
docker images         # All images
docker volume ls      # All volumes
docker network ls     # All networks
```

### View Service Logs
```bash
docker-compose logs                # All services
docker-compose logs web            # Specific service
docker-compose logs -f --tail=50   # Follow last 50 lines
```

### Monitor Resources
```bash
docker stats          # Real-time resource usage
docker inspect <container>  # Detailed info
```

---

## 🔐 Security Notes

### Credentials in Containers
- ✓ This is a CTF environment for learning
- ✓ Do NOT use real credentials
- ✓ Do NOT use these containers in production
- ✓ Expose to internet at your own risk

### Vulnerability Status
- ✓ Intentional vulnerabilities for educational purposes:
  - Header-based authentication bypass
  - Format string vulnerability
  - Buffer overflow
  - Prototype pollution (optional)
  - Weak encryption
  - Plaintext secrets in history

---

## 📞 Support

### Check Documentation
1. Read [README.md](README.md) first
2. Review [WRITEUP.md](WRITEUP.md) for solutions
3. Check [QA_CHECKLIST.md](QA_CHECKLIST.md) for common issues

### Common Questions

**Q: Can I run this on Windows?**  
A: Yes, using Docker Desktop or WSL2

**Q: How long does setup take?**  
A: ~5-10 minutes with good internet (depends on Docker image pulls)

**Q: Can I run challenges offline?**  
A: Yes, everything is self-contained offline

**Q: Can multiple teams run this simultaneously?**  
A: Yes, spin up separate instances on different ports

**Q: Can I modify the challenges?**  
A: Yes, all source code provided

---

## ✨ Tips & Best Practices

1. **Run in Fresh Environment**: Use a fresh VM for isolation
2. **Backup Before Modifying**: Keep original challenge files
3. **Start with Web**: Less dependencies, good learning
4. **Use writeup as reference**: Not as cheating, but learning
5. **Try harder format**: Hints available in code comments

---

**Installation Guide Version**: 1.0  
**Last Updated**: 2026-02-08  
**Compatibility**: Ubuntu 20.04+, macOS 11+, WSL2  
