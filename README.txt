╔══════════════════════════════════════════════════════╗
║          ПАЛЕ МЕНИДЖЪР PWA - README                 ║
╚══════════════════════════════════════════════════════╝

FILES:
  index.html     - Main app
  db.js          - Database (127,140 items)
  manifest.json  - PWA config
  sw.js          - Service worker (offline)
  icon-192.png   - App icon
  icon-512.png   - App icon
  server.py      - Local HTTPS server

══════════════════════════════════════════════════════
 OPTION 1: GitHub Pages (FREE, recommended)
══════════════════════════════════════════════════════
1. Create account at github.com
2. New repository (e.g. "pale-manager"), set PUBLIC
3. Upload ALL files from this folder
4. Settings -> Pages -> Source: main branch / root
5. Wait 1-2 min -> your URL: https://USERNAME.github.io/pale-manager
6. Open on Android Chrome -> menu -> "Add to Home Screen"

══════════════════════════════════════════════════════
 OPTION 2: Local server (same WiFi network)
══════════════════════════════════════════════════════
Requirements: Python 3 + OpenSSL installed on PC

1. Run:  python server.py
2. Open Chrome on phone
3. Type the URL shown (https://192.168.x.x:8443)
4. Tap "Advanced" -> "Proceed to site" (SSL warning)
5. Use the app! Camera scanning works.
6. Menu -> "Add to Home Screen" to install

══════════════════════════════════════════════════════
 HOW TO INSTALL ON ANDROID
══════════════════════════════════════════════════════
Once the app is open in Chrome:
  - Tap the 3-dot menu (top right)
  - Tap "Add to Home Screen" or "Install app"
  - Tap "Add"
  - App icon appears on home screen!

Works offline after first load (service worker caches everything).

══════════════════════════════════════════════════════
 FEATURES
══════════════════════════════════════════════════════
- Camera barcode scanning (EAN-13, Code128, etc.)
- Manual barcode OR article number entry
- Create pallets with custom names
- Add items with quantity control
- Edit quantities, delete items
- Save to browser storage (survives browser close)
- Export to Excel (.xlsx)
- Works OFFLINE after first load
