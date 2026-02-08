# Configuration & Customization Guide

This document explains how to adapt the challenge for your needs.

---

## 🎯 Scoring & Difficulty Customization

### Current Configuration
```json
{
  "challenges": [
    {
      "name": "Debug Panel Access",
      "category": "Web",
      "difficulty": "Hard",
      "points": 250
    },
    {
      "name": "Decrypt Legacy Backup",
      "category": "Crypto",
      "difficulty": "Hard",
      "points": 250
    },
    {
      "name": "Format String + BOF",
      "category": "Pwn",
      "difficulty": "Hard",
      "points": 300
    },
    {
      "name": "Obfuscated License Validator",
      "category": "Reverse",
      "difficulty": "Hard",
      "points": 250
    },
    {
      "name": "Recover Deleted Data",
      "category": "Forensics",
      "difficulty": "Hard",
      "points": 250
    },
    {
      "name": "Git History Archaeology",
      "category": "OSINT",
      "difficulty": "Hard",
      "points": 200
    }
  ],
  "total_points": 1450,
  "difficulty_level": "Hard",
  "category_count": 6
}
```

### Edit Scoring

Modify in these files:

| File | Section | Modification |
|------|---------|--------------|
| `README.md` | Table Jeopardy | Points column |
| `WRITEUP.md` | Scoring section | If documented |
| Challenge files | Comments | If documented |

Example:
```bash
sed -i 's/| 250 |/| 100 |/g' README.md   # Reduce Web points to 100
```

---

## 🎚️ Difficulty Levels

### Easy Mode (500 total points)
1. **Web**: 100 → Reduce obfuscation, add direct endpoint
2. **Forensics**: 100 → Use `grep` instead of carving
3. **Crypto**: 100 → Provide key hints
4. **PWN**: 100 → Disable canary, simplify
5. **Reverse**: 100 → Include debug symbols
6. **OSINT**: 100 → Single obvious commit

**Changes required**:
```bash
# Web: Reduce protection
# Edit web/app.js - make debug endpoint directly accessible

# PWN: Remove protections
# Edit pwn/Makefile: CFLAGS = -Wall -O0 -fno-stack-protector

# Reverse: Keep symbols
# Edit reverse/Makefile: CFLAGS_RELEASE = -Wall -O2  # Remove -s flag

# Crypto: Provide key derivation hint
# Edit crypto/generate_backup.py - add plaintext comment

# OSINT: Make secret obvious
# Edit osint/generate_repo_portable.py - add README hint
```

### Medium Mode (800 total points)
Mix of easy and hard challenges. Recommended for intermediate teams.

### Hard Mode (1450 total points) ✓ DEFAULT
Current configuration. All protections enabled.

### Extreme Mode (2000+ total points)
Add chaining requirements:
- Challenge 2 requires output from Challenge 1
- Challenge 3 requires output from Challenges 1+2
- etc.

**Implementation**:
```bash
# Modify generate_all.py to enforce dependency checking
# Modify docker-compose to add dependencies: field
# Add validation scripts to verify prerequisite completion
```

---

## 🚀 Performance Optimization

### Reduce Build Time
```bash
# Skip Docker builds if using pre-built images
docker-compose pull

# Use lighter base images (already using alpine)
# Currently optimal for size
```

### Reduce Memory Usage
```yaml
# docker-compose.yml - Add resource limits
services:
  web:
    deploy:
      resources:
        limits:
          memory: 256M
        reservations:
          memory: 128M
```

### Parallel Execution
```bash
# Run multiple instances on different ports
for port in 3000 3001 3002; do
  PORT=$port docker-compose up -d web
done
```

---

## 🔒 Security Customization

### Hardening (Increase Difficulty)

#### Web
```bash
# Increase header obscurity
# In web/app.js, change header name from "X-CTF-Maintenance" to random

# Add CORS restrictions
# Require Origin header check

# Add rate limiting
# npm install express-rate-limit
```

#### PWN
```bash
# Enable more protections
# In pwn/Makefile, add: -fstack-protector-all -fcf-protection=full

# Increase ASLR entropy
# Run in container with ASLR enabled
```

#### Reverse
```bash
# Add code obfuscation
# Use LLVM obfuscator or Tigress
# Scramble control flow
```

#### Crypto
```bash
# Add additional layers
# Include an HMAC verification step
# Require key derivation function (PBKDF2)
```

---

## 🌍 Multi-Instance Deployment

### Docker Swarm
```bash
# Initialize swarm
docker swarm init

# Deploy service
docker stack deploy -c docker-compose.yml ctf_stack

# Scale services
docker service scale ctf_stack_web=3
```

### Kubernetes
```yaml
# adapt docker-compose to Kubernetes manifests
# Use Kompose: kompose convert -f docker-compose.yml -o k8s/

apiVersion: apps/v1
kind: Deployment
metadata:
  name: forgotten-ctf-web
spec:
  replicas: 3
  template:
    spec:
      containers:
      - name: web
        image: forgotten-ctf-web:latest
        ports:
        - containerPort: 3000
```

### Load Balancing (Multiple Teams)
```bash
# Use nginx as reverse proxy
# Route team1.ctf.local → instance1:3000
# Route team2.ctf.local → instance2:3000
```

---

## 🎓 Educational Variants

### Learning Path 1: Web Security
- Focus: Web challenge first (30%)
- Then: Crypto (20%)
- Optional: Others (50%)

### Learning Path 2: Binary Exploitation
- Focus: PWN challenge first (35%)
- Then: Reverse (30%)
- Optional: Others (35%)

### Learning Path 3: Digital Forensics
- Focus: Forensics (40%)
- Then: OSINT (20%)
- Then: Reverse (20%)
- Optional: Others (20%)

---

## 🔧 Adding New Challenges

### Template for New Category
```
Create directory: challenges/my_category/
```

**Files needed**:
```
my_category/
├── Dockerfile (optional)
├── source.c / source.py  (challenge code)
├── generate_{artifact}.py (artifact generator)
├── solve_{artifact}.py    (solver script)
└── README.md             (challenge description)
```

**Update files**:
1. Add service to `docker-compose.yml`
2. Add artifact generation to `generate_all.py`
3. Add fragment to README.md Jeopardy table
4. Update FLAG in `README.md` and `WRITEUP.md`

---

## 🎭 Custom Themes

### Change Platform Name
```bash
# Global search/replace
find . -type f \( -name "*.py" -o -name "*.js" -o -name "*.md" \) \
  -exec sed -i 's/Forgotten CTF/My Challenge/g' {} \;

find . -type f \( -name "*.py" -o -name "*.js" -o -name "*.md" \) \
  -exec sed -i 's/2010/2026/g' {} \;
```

### Custom Docker Registry
```bash
# Tag images for registry
docker tag forgotten-ctf-web:latest myregistry.azurecr.io/forgotten-ctf-web:latest

# Push
docker push myregistry.azurecr.io/forgotten-ctf-web:latest

# Deploy from registry
sed -i 's|forgotten-ctf-web:latest|myregistry.azurecr.io/forgotten-ctf-web:latest|' docker-compose.yml
```

---

## 📊 Monitoring & Statistics

### Enable Challenge Tracking
```python
# Add to each service:
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Log fragment submission
logger.info(f"FRAGMENT_OBTAINED:{category}:{fragment_hash}")
```

### Parse Submission Logs
```bash
# Extract all fragments obtained
docker-compose logs | grep "FRAGMENT_OBTAINED"

# Generate statistics
grep "FRAGMENT_OBTAINED" logs.txt | wc -l  # Total fragments
```

---

## 🔄 Version Control & Git Integration

### Track Changes
```bash
git init
git add .
git commit -m "Initial CTF challenge setup"
git tag -a v1.0 -m "Release 1.0"
```

### Branch for Variants
```bash
git checkout -b difficulty/easy
# ...modify for easy difficulty...
git commit -a -m "Easy difficulty variant"

git checkout -b difficulty/medium
# ...modify for medium difficulty...
git commit -a -m "Medium difficulty variant"
```

---

## 📝 Configuration Files

### Create `config.json` for customization
```json
{
  "platform": {
    "name": "The Forgotten CTF Platform",
    "version": "2026.1.0",
    "theme": "dark"
  },
  "challenges": {
    "web": {
      "enabled": true,
      "points": 250,
      "difficulty": "hard"
    },
    "crypto": {
      "enabled": true,
      "points": 250,
      "difficulty": "hard"
    }
  },
  "scoring": {
    "total_points": 1450,
    "time_limit_hours": 8
  }
}
```

### Load configuration
```python
import json

with open('config.json', 'r') as f:
    config = json.load(f)

POINTS = config['challenges'][category]['points']
DIFFICULTY = config['challenges'][category]['difficulty']
```

---

## 🎯 Validation & Testing

### Test Modifications
```bash
# Re-generate artifacts after config changes
python3 generate_all.py

# Verify all services still work
docker-compose down && docker-compose up -d
sleep 10
./validate.sh  # Run validation

# Check each fragment is still obtainable
for category in web crypto pwn reverse forensics osint; do
  echo "Testing $category..."
  # Call appropriate solver
done
```

---

## 💾 Backup & Recovery

### Backup Configuration
```bash
tar -czf ctf_backup_$(date +%Y%m%d).tar.gz \
  docker-compose.yml \
  config.json \
  web/ crypto/ pwn/ reverse/ forensics/ osint/
```

### Restore from Backup
```bash
tar -xzf ctf_backup_20260208.tar.gz
python3 generate_all.py
docker-compose up -d
```

---

## 🚀 Deployment Scenarios

### Local (Development)
```bash
# Simple docker-compose up
./startup.sh
```

### Single Server (Production)
```bash
# Dedicated VM/Server
docker-compose up -d

# Use Docker volumes for persistence
# Enable firewall rules
```

### Cloud Deployment (Azure/AWS/GCP)
```bash
# Use container registry
# Deploy via CI/CD pipeline
# Use managed databases if scaling
```

### Competition with Multiple Teams
```bash
# Each team gets separate instance
# Central leaderboard aggregates scores
# Load balancer distributes traffic
```

---

**Configuration Guide Version**: 1.0  
**Last Updated**: 2026-02-08
