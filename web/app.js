const express = require('express');
const bodyParser = require('body-parser');
require('dotenv').config();

const app = express();
app.use(bodyParser.json());

const PORT = process.env.PORT || 3000;

// Hardcoded credentials for simulation
const VALID_USERS = {
  'admin': {
    password: 'weak_password_123',
    role: 'user'
  },
  'ctf_admin': {
    password: 'ctf_admin_2010',
    role: 'admin'
  }
};

// Session storage (simulated)
const sessions = new Map();

// ============================================
// VULNERABLE LOGIN ENDPOINT (Weak validation)
// ============================================
app.post('/api/login', (req, res) => {
  const { username, password } = req.body;

  if (!username || !password) {
    return res.status(400).json({ error: 'Missing credentials' });
  }

  // Vulnerability 1: Case-insensitive check (bypass)
  const user = Object.keys(VALID_USERS).find(
    u => u.toLowerCase() === username.toLowerCase()
  );

  if (!user || VALID_USERS[user].password !== password) {
    return res.status(401).json({ error: 'Invalid credentials' });
  }

  // Create session
  const sessionId = require('crypto').randomBytes(16).toString('hex');
  sessions.set(sessionId, {
    username: user,
    role: VALID_USERS[user].role,
    loggedInAt: new Date()
  });

  res.json({
    success: true,
    message: `Logged in as ${user}`,
    sessionId: sessionId
  });
});

// ============================================
// PUBLIC ENDPOINTS
// ============================================
app.get('/', (req, res) => {
  res.json({
    platform: 'The Forgotten CTF Platform',
    version: '2010.1.0',
    status: 'LEGACY_ACTIVE',
    hint: 'Look for maintenance endpoints...'
  });
});

app.get('/api/status', (req, res) => {
  res.json({
    status: 'online',
    version: '2010.1.0',
    uptime: process.uptime()
  });
});

// ============================================
// DEBUG ENDPOINT (Main Vulnerability)
// ============================================
// Vulnerability: Checks for custom header X-CTF-Maintenance: true
// This allows maintenance access with ANY sessionId or loggedInAt bypass
app.post('/api/debug', (req, res) => {
  // Check for magic header
  const maintenanceHeader = req.headers['x-ctf-maintenance'];

  if (maintenanceHeader !== 'true') {
    return res.status(403).json({
      error: 'Forbidden',
      message: 'This endpoint requires maintenance access',
      hint: 'Check for special headers...'
    });
  }

  // Vulnerability 2: If header is present, return sensitive data immediately
  // No actual session validation needed
  return res.json({
    debug_mode: true,
    platform_key: 'server_key=ctf_key_2010',
    message: 'Maintenance access granted',
    fragment: '7h3',
    server_key: 'ctf_key_2010',
    hint_1: 'This key is part of the AES key used in Crypto challenge',
    hint_2: 'Combine with forensics suffix (_42_truth) for 256-bit key',
    hint_3: 'Forensics challenge: Extract from disk.img via carving',
    hint_4: 'When you have both keys, crypto challenge will be solvable',
    challenge_chain: [
      '1. WEB (you are here) → extract server_key',
      '2. FORENSICS → extract _42_truth', 
      '3. CRYPTO → combine keys and decrypt backup.enc',
      '4. Parse backup for hint to PWN challenge (0xdeadbeef)',
      '5. PWN → exploit to find 0xdeadbeef',
      '6. REVERSE → use 0xdeadbeef with validator',
      '7. OSINT → find final_word in git history'
    ],
    notes: 'This platform was abandoned in 2010. All challenges are interconnected.'
  });
});

// ============================================
// ADVANCED DEBUG (Requires real session + header)
// ============================================
app.post('/api/debug/advanced', (req, res) => {
  const { sessionId } = req.body;
  const maintenanceHeader = req.headers['x-ctf-maintenance'];

  // Check both header AND session
  if (maintenanceHeader !== 'true') {
    return res.status(403).json({ error: 'Missing maintenance header' });
  }

  if (!sessionId || !sessions.has(sessionId)) {
    return res.status(401).json({ error: 'Invalid or missing sessionId' });
  }

  const session = sessions.get(sessionId);

  // Only admin role
  if (session.role !== 'admin') {
    return res.status(403).json({ error: 'Insufficient privileges' });
  }

  res.json({
    debug_data: {
      all_users: Object.keys(VALID_USERS),
      session_info: session,
      fragment: 'server_key=ctf_key_2010',
      crypto_hint: 'This key is used in crypto challenge with forensics suffix'
    }
  });
});

// ============================================
// VULNERABILITY: Prototype Pollution (Bonus)
// ============================================
// Allows setting arbitrary object properties via JSON merge
app.post('/api/settings', (req, res) => {
  const settings = {
    theme: 'dark',
    language: 'en'
  };

  // Vulnerable: Deep merge without sanitization
  function merge(target, source) {
    for (let key in source) {
      if (source.hasOwnProperty(key)) {
        if (typeof source[key] === 'object' && source[key] !== null) {
          if (!target[key]) target[key] = {};
          merge(target[key], source[key]);
        } else {
          target[key] = source[key];
        }
      }
    }
  }

  try {
    merge(settings, req.body);
    res.json({ settings, message: 'Settings updated' });
  } catch (e) {
    res.status(500).json({ error: e.message });
  }
});

// ============================================
// EXPLOIT DETECTION / HINT ENDPOINT
// ============================================
app.get('/api/hint', (req, res) => {
  res.json({
    hints: [
      'The X-CTF-Maintenance header is interesting...',
      'Have you tried POST /api/debug with special headers?',
      'The server_key obtained here is needed for Crypto challenge',
      'Cross-category challenge: use server_key + forensics suffix for AES key'
    ]
  });
});

// ============================================
// ERROR HANDLING
// ============================================
app.use((req, res) => {
  res.status(404).json({
    error: 'Not found',
    path: req.path,
    hint: 'Try /api/hint for guidance'
  });
});

app.use((err, req, res, next) => {
  console.error('Error:', err);
  res.status(500).json({
    error: 'Internal server error',
    message: process.env.NODE_ENV === 'development' ? err.message : 'Server error'
  });
});

// ============================================
// START SERVER
// ============================================
app.listen(PORT, () => {
  console.log(`🚀 Web Server running on http://localhost:${PORT}`);
  console.log(`🔑 Fragment available at: POST /api/debug with header X-CTF-Maintenance: true`);
});

module.exports = app;
