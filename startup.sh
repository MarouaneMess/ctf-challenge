#!/bin/bash
# Forgotten CTF Platform - Quick Start Script

set -e

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║  The Forgotten CTF Platform             ║${NC}"
echo -e "${BLUE}║  Quick Start Script                     ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════╝${NC}"
echo ""

# Check prerequisites
echo -e "${YELLOW}[*] Checking prerequisites...${NC}"

check_command() {
    if ! command -v $1 &> /dev/null; then
        echo -e "${RED}[✗] $1 not found. Please install it.${NC}"
        exit 1
    else
        echo -e "${GREEN}[✓] $1 found${NC}"
    fi
}

check_command "docker"
check_command "docker-compose"
check_command "python3"

# Option parsing
if [ "$1" == "cleanup" ]; then
    echo -e "${YELLOW}[*] Cleaning up... ${NC}"
    docker-compose down -v
    rm -rf attachments/
    rm -f forgotten-ctf-repo.zip
    echo -e "${GREEN}[✓] Cleanup complete${NC}"
    exit 0
fi

if [ "$1" == "logs" ]; then
    SERVICE=$2
    if [ -z "$SERVICE" ]; then
        docker-compose logs -f
    else
        docker-compose logs -f "$SERVICE"
    fi
    exit 0
fi

if [ "$1" == "status" ]; then
    docker-compose ps
    exit 0
fi

if [ "$1" == "stop" ]; then
    docker-compose stop
    exit 0
fi

# Default: Full setup
echo ""
echo -e "${YELLOW}[*] Generate artifacts...${NC}"

if [ -f "generate_all.py" ]; then
    python3 generate_all.py
else
    echo -e "${RED}[✗] generate_all.py not found${NC}"
    exit 1
fi

echo ""
echo -e "${YELLOW}[*] Building Docker images...${NC}"
docker-compose build

echo ""
echo -e "${YELLOW}[*] Starting services...${NC}"
docker-compose up -d

echo ""
echo -e "${YELLOW}[*] Waiting for services to be ready...${NC}"
sleep 5

echo ""
echo -e "${YELLOW}[*] Checking service health...${NC}"
docker-compose ps

echo ""
echo -e "${GREEN}✓✓✓ SETUP COMPLETE ✓✓✓${NC}"
echo ""
echo -e "${BLUE}Services Available:${NC}"
echo -e "  ${GREEN}Web${NC}        : http://localhost:3000"
echo -e "  ${GREEN}PWN${NC}        : localhost:5000 (nc/netcat)"
echo -e "  ${GREEN}Attachments${NC} : http://localhost:8080"
echo ""
echo -e "${BLUE}Helpful Commands:${NC}"
echo -e "  ${YELLOW}./startup.sh logs${NC}              - View logs"
echo -e "  ${YELLOW}./startup.sh logs web${NC}         - View web logs"
echo -e "  ${YELLOW}./startup.sh status${NC}           - Check service status"
echo -e "  ${YELLOW}./startup.sh stop${NC}             - Stop services"
echo -e "  ${YELLOW}./startup.sh cleanup${NC}          - Remove all containers"
echo ""
echo -e "${BLUE}Start Solving:${NC}"
echo -e "  1. curl http://localhost:3000           (Web challenge)"
echo -e "  2. strings attachments/disk.img | grep AES_KEY  (Forensics)"
echo -e "  3. python3 crypto/decrypt_solver.py...  (Crypto)"
echo -e "  4. nc localhost 5000                    (PWN)"
echo -e "  5. attachments/validator                (Reverse)"
echo -e "  6. cd forgotten-ctf-repo && git log     (OSINT)"
echo ""
echo -e "${BLUE}Read the documentation:${NC}"
echo -e "  - README.md        : Overview and quick start"
echo -e "  - WRITEUP.md       : Complete solution guide"
echo -e "  - QA_CHECKLIST.md  : Validation steps"
echo ""
