# Makefile for Reverse Challenge Binary
# Build with minimal symbols for harder reverse engineering

CC = gcc
CFLAGS_DEBUG = -Wall -g -O0
CFLAGS_RELEASE = -Wall -O2 -s  # -s: strip symbols

TARGET = validator
TARGET_DEBUG = validator_debug

.PHONY: all clean debug

all: $(TARGET)

# Release build (stripped symbols)
$(TARGET): source.c
	$(CC) $(CFLAGS_RELEASE) -o $@ $^
	@echo "[+] Built: $@ (release, symbols stripped)"
	@file $@
	@echo ""
	@echo "[*] Try to reverse engineer the validator binary"
	@echo "[*] Use: strings, objdump, radare2, ghidra, etc."

# Debug build (with symbols for learning)
$(TARGET_DEBUG): source.c
	$(CC) $(CFLAGS_DEBUG) -o $@ $^
	@echo "[+] Built: $@ (debug, with symbols)"

# Show binary info
info: $(TARGET)
	@echo "=== Binary Information ==="
	@file $(TARGET)
	@echo ""
	@echo "=== Strings ==="
	@strings $(TARGET) | grep -i -E "rebuild|license|fragment|hint"
	@echo ""
	@echo "=== Disassembly (partial) ==="
	@objdump -d $(TARGET) | head -50

# Clean
clean:
	rm -f $(TARGET) $(TARGET_DEBUG)

.DEFAULT_GOAL := all
