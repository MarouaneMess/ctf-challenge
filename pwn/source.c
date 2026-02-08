#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sys/types.h>
#include <fcntl.h>

// Compile: gcc -fno-stack-protector -z execstack -o pwn_service source.c
// But WITH canary + PIE + NX for challenge (next version)
// Current: gcc -Wall -Wl,-z,relro,-z,now -fPIE -pie -fstack-protector-strong source.c -o pwn_service

// Global data (to demonstrate format string leak)
unsigned long secret_canary = 0xdeadbeefcafebabe;
unsigned long heap_base = 0x4141414141414141;
unsigned long libc_leak = 0x0;

void read_legacy_key() {
    // Read /opt/legacy/key.bin to simulate accessing protected data.
    // This is the target for the exploit.
    FILE *fp = fopen("/opt/legacy/key.bin", "rb");
    if (fp) {
        unsigned char bytes[8];
        if (fread(bytes, 1, 8, fp) == 8) {
            secret_canary = *(unsigned long *)bytes;
            printf("[+] Legacy key loaded (simulated)\n");
        }
        fclose(fp);
    }
}

void print_banner() {
    printf("╔════════════════════════════════════════╗\n");
    printf("║   Forgotten CTF Platform - PWN Service ║\n");
    printf("║          (Version 2010.1.0)            ║\n");
    printf("╚════════════════════════════════════════╝\n\n");
}

void vulnerable_function(char *user_input) {
    // Vulnerable to format string attack!
    // Also vulnerable to buffer overflow (combined attack).
    
    char buffer[64];
    
    // Vulnerability 1: Format String
    printf("Processing input: ");
    printf(user_input);  // <-- FORMAT STRING VULN: user can control format
    printf("\n");
    
    // Vulnerability 2: Buffer Overflow
    strcpy(buffer, user_input);  // <-- BUFFER OVERFLOW: no bounds check
    
    printf("Buffer content: %s\n", buffer);
}

void protected_function() {
    // This function would be called after successful exploitation.
    // Gets executed by jumping over the canary.
    printf("\n");
    printf("╔════════════════════════════════════════╗\n");
    printf("║       !!! EXPLOIT DETECTED !!!         ║\n");
    printf("║   Memory leak successful                ║\n");
    printf("║   Value: 0xdeadbeefcafebabe             ║\n");
    printf("║                                        ║\n");
    printf("║   [CROSS-REFERENCE CHAIN]              ║\n");
    printf("║   → 0xdeadbeef from Crypto chapter     ║\n");
    printf("║   → Reverse validator checks this      ║\n");
    printf("║   → License platform name: rebuild     ║\n");
    printf("║   → Appears in Git history (OSINT)     ║\n");
    printf("║   → Combine for final password         ║\n");
    printf("║                                        ║\n");
    printf("║   Challenge Chain: WEB → FORENSICS →   ║\n");
    printf("║   CRYPTO → PWN → REVERSE → OSINT       ║\n");
    printf("╚════════════════════════════════════════╝\n");
    printf("\n");
    
    printf("HASH_LEAKED=0xdeadbeefcafebabe\n");
}

int main(int argc, char *argv[]) {
    print_banner();
    
    // Initialize with protected data
    read_legacy_key();
    
    printf("Enter your command (max 256 chars):\n> ");
    fflush(stdout);
    
    char input[256];
    
    // Read user input
    // This is the common exploitation point
    if (fgets(input, sizeof(input), stdin)) {
        // Remove newline
        input[strcspn(input, "\n")] = '\0';
        
        // Check for magical command
        if (strcmp(input, "pwn_me_now") == 0) {
            printf("[!] Debug mode activated\n");
            printf("[*] Canary value: 0x%lx\n", secret_canary);
            printf("[*] Heap base: 0x%lx\n", heap_base);
            printf("[*] But you should leak it via format string!\n\n");
            
            // Give one free hint of the key
            printf("[*] Legacy key hint: The answer is in /opt/legacy/key.bin\n");
            printf("[*] Fragment value: 0xdeadbeef (first 4 bytes of 0xdeadbeefcafebabe)\n");
            protected_function();
            return 0;
        }
        
        // Process normal input
        vulnerable_function(input);
    }
    
    printf("\nGoodbye!\n");
    return 0;
}
