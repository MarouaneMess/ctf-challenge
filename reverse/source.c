#include <stdio.h>
#include <string.h>
#include <stdlib.h>

// Obfuscated validator for Reverse challenge
// Input is transformed through: ROT13 -> XOR -> ADD -> comparison
// Target: "rebuild"

// Expected transformations:
// "rebuild" -> ROT13 -> "erohyq" 
// Then XOR with key: 0x42
// Then ADD transformation: shift each byte by position

#define SECRET_ROT 13
#define SECRET_XOR 0x42
#define EXPECTED_LEN 7

const unsigned char encrypted_target[] = {
    // This is what "rebuild" becomes after:
    // 1. ROT13
    // 2. XOR 0x42
    // 3. ADD position
    0x6c, 0x62, 0x6c, 0x7a, 0x60, 0x70, 0x6e
};

// Simple ROT13 function
char rot13(char c) {
    if (c >= 'a' && c <= 'z') {
        return ((c - 'a' + 13) % 26) + 'a';
    }
    if (c >= 'A' && c <= 'Z') {
        return ((c - 'A' + 13) % 26) + 'A';
    }
    return c;
}

// Validate input
int validate_input(const char *input) {
    if (strlen(input) != EXPECTED_LEN) {
        return 0;
    }
    
    unsigned char transformed[EXPECTED_LEN];
    
    // Step 1: Apply ROT13
    for (int i = 0; i < EXPECTED_LEN; i++) {
        transformed[i] = rot13(input[i]);
    }
    
    // Step 2: XOR with constant
    for (int i = 0; i < EXPECTED_LEN; i++) {
        transformed[i] ^= SECRET_XOR;
    }
    
    // Step 3: ADD position-based offset
    for (int i = 0; i < EXPECTED_LEN; i++) {
        transformed[i] += i;
    }
    
    // Step 4: Compare with encrypted target
    if (memcmp(transformed, encrypted_target, EXPECTED_LEN) == 0) {
        return 1;  // Valid
    }
    
    return 0;  // Invalid
}

void print_banner() {
    printf("╔════════════════════════════════════════╗\n");
    printf("║     Legacy License Validator v2010    ║\n");
    printf("║                                        ║\n");
    printf("║   Enter the platform name to verify:   ║\n");
    printf("╚════════════════════════════════════════╝\n\n");
}

int main() {
    print_banner();
    
    char input[256];
    printf("License key> ");
    
    if (fgets(input, sizeof(input), stdin) == NULL) {
        printf("Error reading input\n");
        return 1;
    }
    
    // Remove newline
    input[strcspn(input, "\n")] = '\0';
    
    if (validate_input(input)) {
        printf("\n╔════════════════════════════════════════╗\n");
        printf("║    LICENSE VALIDATION SUCCESSFUL      ║\n");
        printf("║                                        ║\n");
        printf("║  Platform Name: %s                  ║\n", input);
        printf("║  Fragment: r3bu1ld                     ║\n");
        printf("║  Status: VERIFIED                      ║\n");
        printf("║                                        ║\n");
        printf("║  [CHALLENGE CHAIN COMPLETE]            ║\n");
        printf("║  ✓ WEB: server_key obtained           ║\n");
        printf("║  ✓ FORENSICS: suffix extracted        ║\n");
        printf("║  ✓ CRYPTO: backup decrypted           ║\n");
        printf("║  ✓ PWN: 0xdeadbeef leaked             ║\n");
        printf("║  ✓ REVERSE: rebuild validated         ║\n");
        printf("║  → FINAL STEP: Check Git history      ║\n");
        printf("║    Search for 'final_word' in         ║\n");
        printf("║    forgotten-ctf-repo/                ║\n");
        printf("║                                        ║\n");
        printf("║  Platform rebuild keyword found!       ║\n");
        printf("║  This appears in repository history.   ║\n");
        printf("║  Combine all fragments with OSINT      ║\n");
        printf("║  to reconstruct the platform.          ║\n");
        printf("╚════════════════════════════════════════╝\n");
        
        printf("\nREVERSE_FRAGMENT=r3bu1ld\n");
        return 0;
    } else {
        printf("\n[!] License validation failed.\n");
        printf("[!] Hint: Reverse engineer the transformation logic\n");
        printf("[!]       Input must be exactly 7 characters\n");
        printf("[!]       Transformations: ROT13 -> XOR -> ADD position\n");
        return 1;
    }
}
