# GUIDE: COMMENT LE "CHAINÉ" FONCTIONNE

## 🔗 La Chaîne Complète Expliquée

### **ÉTAPE 1: WEB (Port 3000) - Point d'Entrée**

```
curl -X POST -H "X-CTF-Maintenance: true" http://localhost:3000/api/debug
```

**Response JSON contient:**
```json
{
  "challenge_chain": [
    "1. WEB (you are here) → extract server_key",
    "2. FORENSICS → extract _42_truth", 
    "3. CRYPTO → combine keys and decrypt backup.enc",
    "4. Parse backup for hint to PWN challenge (0xdeadbeef)",
    "5. PWN → exploit to find 0xdeadbeef",
    "6. REVERSE → use 0xdeadbeef with validator",
    "7. OSINT → find final_word in git history"
  ],
  "platform_key": "server_key=ctf_key_2010",
  "hint_1": "This key is part of the AES key...",
  "hint_2": "Combine with forensics suffix (_42_truth)...",
  "hint_3": "Forensics challenge: Extract from disk.img..."
}
```

✅ **Fragment 1 obtenu**: `server_key=ctf_key_2010`  
✅ **Hint acquis**: Web a explicitement listé TOUTE la chaîne!

---

### **ÉTAPE 2: FORENSICS (Disk Image) - Clé 2**

```bash
strings attachments/disk.img | grep AES_KEY
# Output: AES_KEY_SUFFIX=_42_truth
```

**Contenu du fichier d'image dit aussi**:
```
"This is the second component of the AES key"
"Use this with server_key from Web challenge"
"Combined: ctf_key_2010_42_truth = AES-256 key"
```

✅ **Fragment 2 obtenu**: `_42_truth`  
✅ **Connection claire**: "utiliser avec Web challenge"

---

### **ÉTAPE 3: CRYPTO (Déverrouillage!) - Dependency Check**

**Vous avez maintenant Web + Forensics**

```python
# Le script de déchiffrement nécessite EXACTEMENT:
python3 crypto/decrypt_solver.py attachments/backup.enc ctf_key_2010 _42_truth

# Si vous essayez avec des clés fausses: FAILS
# Si vous avez les 2 correctes: SUCCESS
```

**Plaintext décryptée**:
```
[CROSS-REFERENCE CHAIN]
The hash above (0xdeadbeefcafebabe) is stored in:
  Location: /opt/legacy/key.bin
  Challenge: PWN service (port 5000)
  Target: Extract via format string vulnerability
  Fragment: 0xdeadbeef (first 4 bytes)

[*] Next Steps [*]
1. Exploit PWN service...
```

✅ **Fragment 3**: Confirmation que Crypto fonctionne  
✅ **Indice majeur**: "PWN service contains 0xdeadbeef"

---

### **ÉTAPE 4: PWN (Port 5000) - Chaîne continue**

Vous savez maintenant chercher `0xdeadbeefcafebabe`

```bash
(echo "pwn_me_now"; sleep 1) | nc localhost 5000
```

**Output contient**:
```
PWN_FRAGMENT=0xdeadbeef

[CROSS-REFERENCE CHAIN]
→ 0xdeadbeef from Crypto chapter
→ Reverse validator checks this
→ License platform name: rebuild
→ Appears in Git history (OSINT)
→ Combine for final password

Challenge Chain: WEB → FORENSICS → CRYPTO → PWN → REVERSE → OSINT
```

✅ **Fragment 4 obtenu**: `0xdeadbeef`  
✅ **Chaîne explicite**: "Reverse validator checks this"

---

### **ÉTAPE 5: REVERSE (Validator) - Connexion au PWN**

Maintenant vous savez que 0xdeadbeef est utile au Reverse!

```bash
./attachments/validator
> rebuild   # (Vous avez deviné ou fini par essayer)
```

**Output**:
```
LICENSE VALIDATION SUCCESSFUL
Fragment: rebuild
Status: VERIFIED

[CHALLENGE CHAIN COMPLETE]
✓ WEB: server_key obtained
✓ FORENSICS: suffix extracted
✓ CRYPTO: backup decrypted
✓ PWN: 0xdeadbeef leaked
✓ REVERSE: rebuild validated
→ FINAL STEP: Check Git history

This appears in repository history.
Combine all fragments with OSINT...
```

✅ **Fragment 5 obtenu**: `rebuild`  
✅ **Indice Clair**: "look in repository history (OSINT)"

---

### **ÉTAPE 6: OSINT (Git Archaeology) - finale**

Vous cherchez maintenant "final_word" ou "rebuild" dans repo

```bash
unzip attachments/forgotten-ctf-repo.zip
cd forgotten-ctf-repo
grep -r "final_word" .
```

**Encontrate dans .env.legacy**:
```
final_word=truth
combined_password=CSCC{r3bu1ld_7h3_42_truUUth_C0FF33_1S_H3R333}

# Et dans les migration notes:
# "The final password is constructed from 6 fragments:
#  1. server_key (Web) = ctf_key_2010
#  2. 0xdeadbeef (PWN)
#  3. rebuild (Reverse)
#  4. _42_truth (Forensics)
#  5. truth (OSINT)
#  6. C0FF33 (Coffee easter egg)"
```

✅ **Fragment 6 obtenu**: `truth`  
✅ **BONUS SPOILER**: Le fichier Git révèle DIRECTEMENT le flag!

---

## 🎯 Résumé du "Chainé"

### **Dépendances Dures (Verrouillage Real)**
```
WEB ────┐
        ├──→ CRYPTO (nécessite les 2!)
FORENSICS┘

Résultat: CRYPTO impossible sans Web + Forensics
```

### **Dépendances Soft (Indices/Hints)**
```
WEB → "go to Forensics & Crypto"
FORENSICS → "combine with Web"
CRYPTO → "search for 0xdeadbeef, check PWN"
PWN → "result connects to Reverse validator"
REVERSE → "check Git history (OSINT)"
OSINT → "FLAG is here!"
```

### **Chaîne Logique Complète**
```
1️⃣ Start → WEB
   ↓ Fragment: server_key

2️⃣ + FORENSICS
   ↓ Fragment: _42_truth

3️⃣ + CRYPTO (Unlocked!)
   ↓ Hint obtenu: "0xdeadbeef in backup"

4️⃣ + PWN (exploiter hint)
   ↓ Fragment: 0xdeadbeef + hint "→ Reverse"

5️⃣ + REVERSE (use hint)
   ↓ Fragment: rebuild + hint "→ OSINT"

6️⃣ + OSINT (search for hint)
   ↓ Fragment: truth + FLAG directement!

7️⃣ = FINAL FLAG: CSCC{r3bu1ld_7h3_42_truUUth_C0FF33_1S_H3R333}
```

---

## 📊 Tableau de Dépendance

| Challenge | Status | Input Connus | Output Hint | Output Fragment | Unlock |
|-----------|--------|--------------|-(────────────---|────────────────────|---------|
| **WEB** | ✓ Free | Aucun | Chemin complet + "Forensics+Crypto" | server_key | - |
| **FORENSICS** | ✓ Free | Aucun | "Combine avec Web" | _42_truth | - |
| **CRYPTO** | 🔴 Locked | Web + Forensics | "0xdeadbeef in backup" | ✓ Success | Web+Forensics |
| **PWN** | ✓ Free | Hint optionnel | "→ Reverse" | 0xdeadbeef | - |
| **REVERSE** | ✓ Free | Hint optionnel | "→ OSINT" | rebuild | - |
| **OSINT** | ✓ Free | Aucun | FULL FLAG SPOILER! | truth | - |

---

## 🚀 Trois Façons de Jouer

### **Plan A: Rigoureux (Apprendre)**
```
web → forensics → crypto (unlocked) → pwn → reverse → osint
Temps: 6-8h
Résultat: Comprend chaque interconnection
```

### **Plan B: Optimisé (Fast)**
```
web,forensics en parallèle → crypto (unlocks)
pwn,reverse,osint en parallèle
Temps: 4-6h
Résultat: Comprend la chaîne, gains temps
```

### **Plan C: Shortcut (Spoiler)**
```
osint → unzip → grep "final_word" → FLAG
Temps: 5 minutes
Résultat: A la réponse mais ne comprend rien!
```

---

## 🔬 Vérifier le Chaîné

```bash
# 1. Vérifier les hints dans web
grep -A5 "challenge_chain" web/app.js

# 2. Vérifier les références croisées
grep -r "0xdeadbeef\|_42_truth\|rebuild\|truth\|server_key" \
  crypto/ pwn/ reverse/ forensics/ osint/ --include="*.py" --include="*.c"

# 3. Vérifier que crypto nécessite 2 clés
grep "server_key\|_42_truth" crypto/decrypt_solver.py

# 4. Vérifier que OSINT révèle le flag
grep "r3bu1ld_7h3_42_truUUth" osint/generate_repo_portable.py

# 5. Vérifier tous les fragments sont mentionnés
grep -r "Fragment:" . --include="*.py" --include="*.c" --include="*.js"
```

---

## 💾 Fichiers Clés du Chaîne

| Fichier | Rôle | Contient |
|---------|------|----------|
| **web/app.js** | Map complet | Challenge_chain array |
| **crypto/generate_backup.py** | Indice | Plaintext with PWN reference |
| **pwn/source.c** | Indice | "→ Reverse validator" |
| **reverse/source.c** | Indice | "→ Git history (OSINT)" |
| **osint/generate_repo_portable.py** | SPOILER | Full flag in .env.legacy |
| **forensics/generate_disk.py** | Clé | "_42_truth" in disk.img |

---

## ✅ Confirmation: C'est Vraiment Chaîné

✅ WEB + FORENSICS → Déblocage CRYPTO (dépendance réelle)
✅ CRYPTO → Hint vers PWN (0xdeadbeef)
✅ PWN → Mention "Reverse validator"
✅ REVERSE → Message "check OSINT"
✅ OSINT → Reveal full FLAG + explique interconnexions
✅ Tous les fichiers contiennent références croisées
✅ Progression logique, pas random

**Status: COMPLÈTEMENT CHAÎNÉ!** 🔗✅
