# Makefile for PWN Challenge Binary
# Compile with protections: NX, ASLR, Canary, PIE

CC = gcc
CFLAGS = -Wall -Wextra -O2 -Wl,-z,relro,-z,now -fPIE -pie -fstack-protector-strong
LDFLAGS = -z now -z relro

# Vulnerable binary (for debugging)
CFLAGS_VULN = -Wall -O0 -fno-stack-protector -z execstack

TARGET = pwn_service
TARGET_VULN = pwn_service_debug

.PHONY: all clean debug

all: $(TARGET) key.bin

# Secure build (for actual challenge)
$(TARGET): source.c
	$(CC) $(CFLAGS) -o $@ $^ $(LDFLAGS)
	@echo "[+] Built: $@ (with protections)"
	@file $@

# Debug build (without some protections for easier exploitation)
$(TARGET_VULN): source.c
	$(CC) $(CFLAGS_VULN) -o $@ $^
	@echo "[+] Built: $@ (debug, fewer protections)"

# Generate legacy key binary
key.bin:
	@echo -ne '\xef\xbe\xad\xde\xbe\xca\xfe\xca' > $@
	@echo "[+] Generated: $@ (0xdeadbeefcafebabe)"

# Show binary info
info: $(TARGET)
	@echo "=== Binary Information ==="
	@file $(TARGET)
	@echo ""
	@echo "=== Security Protections ==="
	@readelf -l $(TARGET) | grep -E "GNU_RELRO|GNU_STACK"
	@checksec --file=$(TARGET) 2>/dev/null || echo "checksec not installed, use: apt install checksec"

# Clean
clean:
	rm -f $(TARGET) $(TARGET_VULN) key.bin

# Run service (requires Docker)
docker-build:
	docker build -t forgotten-ctf-pwn .

docker-run:
	docker run -it --rm forgotten-ctf-pwn

.DEFAULT_GOAL := all
