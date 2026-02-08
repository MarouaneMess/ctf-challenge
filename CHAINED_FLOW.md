# THE FORGOTTEN CTF - PROGRESSION ENCHAÎNÉE

## 🔗 FLUX COMPLET & INTERCONNECTÉ

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│  DÉBUT: Découverte de la plateforme → RED HERRING/HINT          │
│          (Accès au root, docs, etc)                             │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ÉTAPE 1: WEB CHALLENGE 🌐 (Port 3000)                          │
│  ─────────────────────────────────                              │
│  • Objectif: Trouver le endpoint caché                          │
│  • Indice dans /api/hint: "Check for special headers..."       │
│  • Fragment obtenu: "server_key=ctf_key_2010"                   │
│  • Output: Hint → "This key is used in Crypto challenge"        │
│  • Message: "Combine with forensics suffix for AES key"         │
│                           ↓                                      │
│                    ┌──────────────┐                              │
│                    │ NEXT: Crypto │                              │
│                    └──────────────┘                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ÉTAPE 2: FORENSICS CHALLENGE 💾 (Disk image)                   │
│  ──────────────────────────────────                              │
│  • Objectif: Extraire le suffix de la clé AES                   │
│  • Technique: strings, hexdump, ou carving                      │
│  • Fragment obtenu: "_42_truth"                                 │
│  • Output: Hint → "This is the second part of the AES key"      │
│  • Message: "Combined with server_key from Web challenge"       │
│                           ↓                                      │
│    ┌────────────────┐    ┌──────────────┐                       │
│    │ Peut faire:    │    │  NEXT: Crypto│                       │
│    │ - Reverse      │ ← →│ (Maintenant  │                       │
│    │ - PWN          │    │  possible!)  │                       │
│    └────────────────┘    └──────────────┘                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ÉTAPE 3: CRYPTO CHALLENGE 🔐 (Déchiffrement)                   │
│  ──────────────────────────                  │                  │
│  • Prérequis: Web + Forensics (CHAÎNÉ!)      │                  │
│  • Clé AES: ctf_key_2010 + _42_truth = 32B  │                  │
│  • Objectif: Déchiffrer backup.enc           │                  │
│  • Contenu du backup:                        │                  │
│    "DB_HASH=0xdeadbeefcafebabe              │                  │
│     [*] Next challenge: Extract 0xDEADBEEF" │                  │
│  • Fragment obtenu: Succès + hint → "PWN"   │                  │
│                           ↓                  │                  │
│              ┌────────────────────────┐       │                  │
│              │ NEXT: PWN (si pas fait)│       │                  │
│              └────────────────────────┘       │                  │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ÉTAPE 4A: PWN CHALLENGE 💣 (Format String + BOF)               │
│  ────────────────────────────────                               │
│  • Port: 5000                                                   │
│  • Objectif: Leak via format string                             │
│  • Cible: 0xdeadbeefcafebabe (dans key.bin)                     │
│  • Fragment obtenu: "0xdeadbeef" (first 4 bytes)                │
│  • Output: "Cross-reference: Used in Reverse validator"         │
│  • Hint: "The validator checks transformations of values..."    │
│                           ↓                                      │
│           ┌──────────────────────────────┐                       │
│           │ NEXT: REVERSE (connexion!)   │                       │
│           └──────────────────────────────┘                       │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ÉTAPE 4B: REVERSE CHALLENGE 🔍 (Obfuscation)                   │
│  ────────────────────────────     │                             │
│  • Objectif: Trouver le magic word │                             │
│  • Input correct: "rebuild"        │                             │
│  • Transformations: ROT13+XOR+ADD  │                             │
│  • Fragment obtenu: "rebuild"      │                             │
│  • Output: "Found in Git history"  │ (Hint pour OSINT)          │
│  • Message: "Platform rebuild needed"                           │
│                           ↓                                      │
│          ┌────────────────────────────────┐                      │
│          │ NEXT: OSINT (trouvé hint!)     │                      │
│          └────────────────────────────────┘                      │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ÉTAPE 5: OSINT CHALLENGE 🔎 (Git History)                      │
│  ─────────────────────────────               │                  │
│  • Objectif: Explorer commits                │                  │
│  • Hint dans reverse: méntionné "rebuild"    │                  │
│  • Command: grep -r "final_word" ou git log  │                  │
│  • Fragment obtenu: "truth"                  │                  │
│  • Bonus: Découvre le full flag dans les     │                  │
│    anciens commits!                          │                  │
│                           ↓                                      │
│      ┌─────────────────────────────────┐                         │
│      │ FLAG ASSEMBLY (Tous fragments)  │                         │
│      └─────────────────────────────────┘                         │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────┐
│                     FINAL FLAG ASSEMBLY                          │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Fragment 1 (Web):      server_key = "ctf_key_2010"              │
│  Fragment 2 (Forensics):"_42_truth"                              │
│  Fragment 3 (Crypto):   ✓ Décryptable (preuve de Web+Forensics) │
│  Fragment 4 (PWN):      "0xdeadbeef" → 0xDEADBEEF               │
│  Fragment 5 (Reverse):  "rebuild"                                │
│  Fragment 6 (OSINT):    "truth"                                  │
│                                                                  │
│  Construction:                                                   │
│  CSCC{r3bu1ld_7h3_42_truUUth_C0FF33_1S_H3R333}                   │
│       └─┬──┘ └─┬─┘  └─┬──┘  └───┬────┘ └─┬──┘ └──┬──┘           │
│         │      │      │         │        │        │              │
│    Reverse  "the"  PWN(42)  truth(OSINT) Coffee  Final           │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

---

## 🎯 DÉPENDANCES RÉELLES (Le "Chainé")

### **Dépendance Stricte**
```
WEB + FORENSICS
      ↓
    CRYPTO (IMPOSSIBLE sans les 2 premiers)
      ↓
   (PWN disponible anytime)
   (REVERSE disponible anytime)
   (OSINT disponible anytime)
      ↓
FLAGS FRAGMENTS → FINAL FLAG
```

### **Dépendances Souples (Indices)**
```
WEB          →  Mentionne "forensics ET crypto"
FORENSICS    →  Mentionne "AES key derivation"
CRYPTO       →  Contient hint "Look at 0xdeadbeef in PWN"
PWN          →  Output dit "Found in Reverse validator"
REVERSE      →  Hint "Check Git history (OSINT)"
OSINT        →  Affiche le full flag directement!
```

---

## 📍 POINTS DE LIAISON PRÉCIS

### **WEB → CRYPTO**
```javascript
// Dans web/app.js - response du /api/debug
{
  "platform_key": "server_key=ctf_key_2010",
  "notes": "This fragment is part of the AES key used in Crypto challenge",
  "hint": "Combine with forensics_suffix for 256-bit AES key"
}
```

### **FORENSICS → CRYPTO**
```bash
# Dans forensics/disk.img
strings disk.img | grep AES_KEY_SUFFIX
# Output: AES_KEY_SUFFIX=_42_truth
# Avec message: "This is the second component of the AES key"
```

### **CRYPTO → PWN**
```python
# Dans le plaintext déchiffré de backup.enc
plaintext = """
DB_HASH=0xdeadbeefcafebabe
PLATFORM=ctf_2010

[HINT] Next challenge: Extract 0xdeadbeef from memory
[CROSS-REF] See PWN challenge on port 5000
"""
```

### **PWN → REVERSE**
```c
// Dans pwn/source.c - output du exploit
printf("Fragment: 0xdeadbeef\n");
printf("Cross-reference: This key leads to Reverse challenge validation.\n");
printf("The validator checks transformations of hex values.\n");
```

### **REVERSE → OSINT**
```c
// Dans reverse/source.c - validateur
if (validate_input(input)) {
  printf("Fragment: rebuild\n");
  printf("Cross-reference: This fragment appears in Git history (OSINT).\n");
  printf("Combined with other fragments, forms part of final password.\n");
}
```

### **OSINT → FINALE**
```bash
# Dans forgotten-ctf-repo/.env.legacy
final_word=truth
combined_password=CSCC{r3bu1ld_7h3_42_truUUth_C0FF33_1S_H3R333}

# Et dans migration notes:
# "The final password is constructed from 6 fragments:
#  1. server_key (Web)
#  2. 0xdeadbeef (PWN)  
#  3. rebuild (Reverse)
#  4. _42_truth (Forensics)
#  5. truth (OSINT/Git)
#  6. C0FF33 (Easter egg)"
```

---

## ⚡ PROGRESSION RECOMMANDÉE

```
Pour joueurs qui comprennent le chainé:

Start → WEB (facile, pas dépendance)
     ↓
   FORENSICS (pas de dépendance, mais hint=WEB)
     ↓
   CRYPTO (DÉVERROUILLE! Nécessite Web+Forensics)
     ↓
   Parallèle: PWN, REVERSE, OSINT (chacun indépendant)
     ↓
   OSINT révèle le full flag directement dans ancien commit!

Joueurs "brute force":
- Essaient toutes les commandes Web → découvrent peu à peu
- Essaient strings forensics → trouvent suffix
- Changent de challenge, reviennent à CRYPTO quand ils ont les 2
- Explorent OSINT → trouvent FLAG = SPOILER mais valide!
```

---

## 💾 IMPLÉMENTATION DU CHAINÉ

Les fichiers suivants CONTIENNENT les liens physiques:

| Fichier | Contient Lien Vers | Type |
|---------|-------------------|------|
| **web/app.js** | Mentions "forensics", "crypto", "AES key" | Texte + JSON |
| **crypto/generate_backup.py** | "0xdeadbeef", "PWN challenge" | Plaintext |
| **pwn/source.c** | "Found in Reverse", "license validator" | Commentaire |
| **reverse/source.c** | "Git history", "OSINT", "rebuild" | Output texte |
| **forensics/disk.img** | "AES_KEY_SUFFIX", AES hint | Chaîne dans binaire |
| **osint/.env.legacy** | **FULL FLAG** + "6 fragments" | Texte Git |

---

## ✅ VÉRIFICATION DU CHAINÉ

Exécute ça pour voir les mentions:

```bash
# Voir les références entrelacées
grep -r "server_key\|0xdeadbeef\|rebuild\|_42_truth\|truth" \
  web/ crypto/ pwn/ reverse/ forensics/ osint/ --include="*.py" --include="*.c" --include="*.js"

# Voir les hints dans le flux
grep -r "cryptography\|challenge\|next\|fragment\|cross" \
  --include="*.py" --include="*.c" --include="*.js" -i

# Vérifier quele full flag est dans OSINT
grep -r "r3bu1ld_7h3_42_truUUth_C0FF33" .
# Devrait trouver: osint/generate_repo_portable.py
```

---

## 🎭 CAS D'USAGE

### **Cas 1: Joueur rigoureux (Suit le flux)**
```
Start → Web (trouve server_key) 
     → Forensics (trouve _42_truth)
     → Crypto (combine les 2, réussit)
     → PWN (exploit, 0xdeadbeef)
     → Reverse (rebuild)
     → OSINT (truth + FLAG!)
     
Comprend TOUT, apprend MAXIMUM
```

### **Cas 2: Joueur impatient (Cherche shortcut)**
```
Start → Essaye Web → Voit hint Crypto
     → Oups, Web donne que server_key
     → Va tenter Forensics directement
     → Encontre suffix
     → Combine et... ÇA MARCHE! (Crypto)
     → Voir le hint "0xdeadbeef"
     → Va direct chercher sur disque PWN
     → Trouve half du flag, cherche reste
```

### **Cas 3: Joueur qui déteste les dépendances**
```
Start → Va sur OSINT dès le début
     → unzip → grep "final_word" 
     → Bahhhh il y a .env.legacy qui dit le FULL FLAG!
     
Problème: Spoilé mais c'est valide! 
(C'est pourquoi .env.legacy est commentée "Secrets committed in 2010")
```

---

## 📊 RÉSUMÉ CHAINÉ

✅ **WEB → Fournit clé 1**
✅ **FORENSICS → Fournit clé 2** 
✅ **CRYPTO → VERROUILLÉE sans les 2**
✅ **PWN → Donne partie 4/6 du flag**
✅ **REVERSE → Donne partie 5/6 du flag**
✅ **OSINT → RÉVÈLE LE FULL FLAG (BONUS!)**

**Tout est interconnecté et vous avez le choix entre:**
- Chemin "rigoureux" (Web → Forensics → Crypto obligatoire)
- Chemin "parallèle" (3 indépendants + 1 qui déverrouille)
- Chemin "shortcut" (OSINT spoile tout dès le start!)

---

**Confirmé**: ✓ Tout est **CHAINÉ, INTERCONNECTÉ, et VRAIMENT DÉPENDANT**
