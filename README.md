# The Forgotten CTF Platform

## 🎯 Résumé Narratif

Vous avez découvert les archives d'une vieille plateforme CTF disparue dans les années 2010 — *The Forgotten Platform*. Les administrateurs ont fragmenté la clé d'une coffre-fort finale à travers 6 systèmes distincts : une webapp Node.js vulnérable, des fichiers cryptés, un binaire exploitable en format string, un reverse engeniering, une image disque oubliée en forensics, et un dépôt Git perdu. En reconstituant chaque fragment (`7h3`, `r3bu1ld`, `42`, `truUUth`, `C0FF33`, `1S_H3R333`), vous reconstituerez le mot de passe de la plateforme : **CSCC{r3bu1ld_7h3_42_truUUth_C0FF33_1S_H3R333}**.

---

## 📋 Table Jeopardy & Flux Chaîné

| # | Catégorie  | Challenge | Points | **Prérequis** | Fragment | Hint Vers |
|---|-----------|-----------|--------|--------------|----------|-----------|
| 1 | **Web** | Debug Panel Access | 250 | Aucun | `7h3` | → Crypto |
| 2 | **Forensics** | Recover Deleted Data | 250 | Aucun | `42` | → Crypto |
| 3 | **Crypto** | Decrypt Backup | 250 | **#1 + #2** ⚠️ | (déchiffrement) | → PWN |
| 4 | **PWN** | Format String + BOF | 300 | Aucun | (leak) | → Reverse |
| 5 | **Reverse** | License Validator | 250 | Aucun | `r3bu1ld` | → OSINT |
| 6 | **OSINT** | Git Archaeology | 200 | Aucun | `truUUth` + Easter eggs | **= FINAL FLAG** |

**🔗 CHAÎNE PRINCIPALE**:
```
WEB (1) + FORENSICS (2) → CRYPTO (3) ⚠️ DÉPENDANCE!
                                   ↓
PWN (4) + REVERSE (5) + OSINT (6) = Fragments restants
                                   ↓
FINAL FLAG: CSCC{r3bu1ld_7h3_42_truUUth_C0FF33_1S_H3R333}
```

**🔓 Déblocage**: 
- ✓ Web/Forensics/PWN/Reverse/OSINT: Indépendants
- ⚠️ **CRYPTO: VERROUILLÉ** jusqu'à obtention de Web + Forensics
- 💡 Chaque fragment contient des indices vers le prochain challenge

---

## 🗂️ Arborescence du Projet

```
forgotten-ctf-platform/
│
├── README.md                          # Ce fichier
├── docker-compose.yml                 # Lancement intégrée tous services
├── WRITEUP.md                         # Solution officielle complète
├── QA_CHECKLIST.md                    # Checklist de validation
│
├── web/                               # Challenge Web (Node.js + Express)
│   ├── Dockerfile
│   ├── package.json
│   ├── app.js
│   ├── .env.example
│   └── routes/
│       └── debug.js
│
├── crypto/                            # Challenge Crypto (AES + XOR)
│   ├── generate_backup.py             # Génère backup.enc
│   ├── decrypt_solver.py              # Solver officiel
│   └── requirements.txt
│
├── pwn/                               # Challenge Pwn (ELF 64-bit, format string)
│   ├── Dockerfile
│   ├── Makefile
│   ├── source.c
│   ├── exploit_template.py
│   └── opt/
│       └── legacy/
│           └── key.bin                # 0xdeadbeefcafebabe
│
├── reverse/                           # Challenge Reverse (Rust/C obfusqué)
│   ├── Makefile
│   ├── source.c
│   ├── solver.py
│   └── obfuscate.py
│
├── forensics/                         # Challenge Forensics (Disk image)
│   ├── generate_disk.py               # Crée disk.img + supprime fichier
│   ├── extract_solver.py              # Solver officiel
│   ├── viminfo_template.txt
│   └── requirements.txt
│
├── osint/                             # Challenge OSINT (Git history)
│   ├── generate_repo.sh               # Crée repo.zip
│   ├── repo_setup.sh                  # Script de setup
│   └── commands.txt                   # Commandes Git découverte
│
└── attachments/                       # Fichiers fournis aux joueurs
    ├── backup.enc
    ├── binary
    ├── disk.img
    └── forgotten-ctf-repo.zip
```

---

## 📦 Installation et Lancement

### Prérequis
- Docker & Docker Compose (>= 20.10)
- Python 3.9+
- Linux/Ubuntu (ou WSL2 sur Windows)

### Lancement Rapid
```bash
cd forgotten-ctf-platform

# Générer les artefacts
./generate_all.sh

# Démarrer docker-compose
docker-compose up -d

# Vérifier les services
docker-compose ps

# Logs
docker-compose logs -f web     # Web service
docker-compose logs -f pwn     # PWN service
```

### Structure des Fragments
La FLAG finale est construite comme :
```
CSCC{r3bu1ld_7h3_42_truUUth_C0FF33_1S_H3R333}
      └─────────────────┬───────────────────┘
      reconstituée via les 6 fragments
```

---

## 🔗 FLUX INTERCONNECTÉ (Tout est Chaîné!)

```
┌─────────────────────────────────────────────────────────┐
│                   DÉMARRAGE CTF                        │
│          Découverte plateforme 2010 oubliée           │
└──────────────────────┬──────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
   
  🌐 WEB (3000)   💾 FORENSICS     💣 PWN (5000)
  ✓ Indépendant   ✓ Indépendant    ✓ Indépendant
  Hint: "forensics & combine"  │
       │              │        │     🔍 REVERSE      🔎 OSINT
       │ server_key   │        │     ✓ Indépendant   ✓ Indépendant
       │              │        │           │              │
       │    _42_truth │        │    0xdeadbeef       truth
       │              │        │           │              │
       └──────┬───────┘        │           └────┬──────────┘
              │                │                │
              ▼                │                │
         🔐 CRYPTO             │                │
      ⚠️ VERROUILLÉ!          │                │
      (Req: Web+Forensics)     │                │
           │                   │                │
           Hint: 0xdeadbeef────┘                │
           │                                    │
           └────────────────┬───────────────────┘
                            ▼
                        🎯 ASSEMBLY
                    Tous les fragments
                            │
                            ▼
                      FINAL FLAG
            CSCC{r3bu1ld_7h3_42_truUUth_C0FF33_1S_H3R333}
```

**Clés du Chainé:**
- 🟢 **Challenges Indépendants**: Web, Forensics, PWN, Reverse, OSINT
- 🔴 **Challenge Verrouillé**: CRYPTO nécessite Web + Forensics
- 💡 **Indices**: Chaque fragment contient hints vers le prochain
- 🔗 **Références Croisées**: Mentions dans outputs, comments, fichiers

---

## 🎯 Progression Recommandée (Mais Flexible)

**Path 1: Rigoureux (Comprendre le chaîne)**
```
1. Web (obtiens server_key)
   └─ Lit hint: "needs forensics"
2. Forensics (obtiens _42_truth)  
   └─ Lit hint: "combine for AES"
3. Crypto (combine les 2)
   └─ Déchiffre backup → hint "0xdeadbeef in PWN"
4. PWN (exploit, obtiens 0xdeadbeef)
   └─ Output: "connects to Reverse"
5. Reverse (utilise valeur)
   └─ Hint: "check Git history"
6. OSINT (cherche "final_word")
   └─ → FLAG FINAL!
```

**Path 2: Parallèle (Optimiser temps)**
```
1. Web → server_key (rapide)
2. Forensics → _42_truth (rapide)
3. Crypto → déverrouillé! decrypt (medium)
   Pendant ce temps (parallèle):
4. PWN → 0xdeadbeef (medium)
5. Reverse → rebuild (hard)
6. OSINT → truth (rapide)
   → Combine tous fragments
```

**Path 3: Shortcut (SPOILER)**
```
1. OSINT direct → unzip → grep "final_word"
2. Voir .env.legacy → FLAG EST LÀ!
3. Mais comprendre rien du reste...
```

---

## ⚡ Quick Start Joueurs

1. **Télécharger les artefacts** :
   ```bash
   ls attachments/
   # backup.enc, binary, disk.img, forgotten-ctf-repo.zip
   ```

2. **Commencer par Web** (moins de dépendances, indices) :
   ```bash
   curl http://localhost:3000  # Si local
   curl -H "X-CTF-Maintenance: true" http://localhost:3000/api/debug
   ```

3. **Utiliser les indices** pour sauter entre catégories

4. **Reconstruire la FLAG** en combinant tous les fragments

---

## 🧪 Validation (QA)

Voir [QA_CHECKLIST.md](QA_CHECKLIST.md) pour vérifier que :
- [ ] Web service démarre
- [ ] Crypto decryption fonctionne
- [ ] Pwn service accessible
- [ ] Reverse binary exécutable
- [ ] Forensics disk.img valide
- [ ] OSINT repo.zip explorable
- [ ] Tous les fragments récupérables
- [ ] FLAG finale correcte

---

## 📖 Writeup Complet

Voir [WRITEUP.md](WRITEUP.md) pour étapes exactes et payloads.

---

## 🛠️ Configuration Adaptable

- **Ports** : Voir `docker-compose.yml`, afficher en port 3000 (Web), 5000 (Pwn)
- **Difficultés** : Augmenter/diminuer selon niveau équipe
- **Points** : Adapter points Jeopardy dans la table
- **FLAG** : Remplacer `CSCC{...}` dans les sources
- **Timeout** : Ajuster timeouts dans containers

---

## 📝 Notes Techniques

- **Web** : Node.js 18 + Express, prototype pollution via endpoint debug
- **Crypto** : XOR + AES-ECB, clé dérivée du Web + Forensics
- **Pwn** : ELF 64-bit, format string + BOF, canary + PIE
- **Reverse** : Obfusque C ou Rust, transformations chaîne
- **Forensics** : Image disque vFAT simple, carving fichier supprimé
- **OSINT** : Git repo local, commits séquenciels avec clés

---

## ❓ FAQ

**Q: Faut-il Internet ?**  
R: Non. OSINT est local (repo.zip), tout est offline.

**Q: En combien de temps avoir la FLAG ?**  
R: ~4-6 heures pour équipe expérimentée (hard). 8-10h pour intermédiaire.

**Q: Peut-on réordonner les catégories ?**  
R: Oui, mais Web en premier recommandé (moins d'effets de bord).

**Q: Comment vérifier ma FLAG ?**  
R: `echo "CSCC{r3bu1ld_7h3_42_truUUth_C0FF33_1S_H3R333}"` = FLAG attendue

---

**Auteur** : CTF Platform Architect (2026)  
**Niveau** : Hard (Jeopardy)  
**Durée estimée** : 4-8h  
**Catégories** : 6 (Web, Crypto, Pwn, Reverse, Forensics, OSINT)  
**Points** : 1450
