#!/bin/bash
# Final project structure verification

echo "╔════════════════════════════════════════╗"
echo "║  Project Structure Verification        ║"  
echo "║  The Forgotten CTF Platform            ║"
echo "╚════════════════════════════════════════╝"
echo ""

# List main files
echo "[*] Core Files:"
ls -lh *.md *.yml *.py *.sh 2>/dev/null | awk '{print "  " $9 " (" $5 ")"}'

echo ""
echo "[*] Web Challenge:"
ls -lh web/* 2>/dev/null | awk 'NR>1 {print "  " $9}'

echo ""
echo "[*] Crypto Challenge:"
ls -lh crypto/* 2>/dev/null | awk 'NR>1 {print "  " $9}'

echo ""
echo "[*] PWN Challenge:"
ls -lh pwn/* 2>/dev/null | awk 'NR>1 {print "  " $9}'

echo ""
echo "[*] Reverse Challenge:"
ls -lh reverse/* 2>/dev/null | awk 'NR>1 {print "  " $9}'

echo ""
echo "[*] Forensics Challenge:"
ls -lh forensics/* 2>/dev/null | awk 'NR>1 {print "  " $9}'

echo ""
echo "[*] OSINT Challenge:"
ls -lh osint/* 2>/dev/null | awk 'NR>1 {print "  " $9}'

echo ""
echo "[*] Total File Count:"
find . -type f \( -not -path "./.git/*" -not -path "*/__pycache__/*" \) | wc -l | awk '{print "  " $1 " files"}'

echo ""
echo "[*] Total Size:"
du -sh . --exclude=".git" --exclude="__pycache__" 2>/dev/null | awk '{print "  " $1}'

echo ""
echo "✓ Structure ready for deployment"
