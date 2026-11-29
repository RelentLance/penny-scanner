# Penny Scanner (McDonough, GA 30253: Home Depot, Lowe's, Dollar General, Walmart)

Adapted from Code-Monkey-Man/penny-scanner (Clarksville, TN), itself from jbozarth206/penny-scanner (Clermont, FL).
The location lives in one file: region.py. This copy is set to McDonough / South Metro Atlanta.

Changes in this copy (November 29, 2026):
- region.py, labels and the bundled list switched to McDonough, GA.
- Lowe's: ClearanceFinds now links its monthly penny list with full URLs, which made the Lowe's refresh fail
  from Nov 28. The fetcher accepts both link styles, falls back to this/last month's list URL, reads "2¢"-style
  prices, and fills Lowe's state counts (store names end in "(#1153)", which the old pattern missed).
- update_list.py reads and writes its files as UTF-8, so it runs on Windows.
- "Start Penny Scanner.bat": one double-click to run it on a Windows PC.

## Run it on your Windows computer
1. Install Python from https://www.python.org/downloads/ (on the first installer screen, tick
   "Add python.exe to PATH"). Nothing else to install: the app uses only Python's standard library.
2. Unzip this folder somewhere permanent, e.g. Documents\penny-scanner.
3. Double-click "Start Penny Scanner.bat". It opens http://localhost:8000 in your browser, then refreshes the
   lists (a few minutes; reload the page when the window says Done). Keep that window open while you use it.
- Type a Lowe's item #, Home Depot SKU or UPC into Scan, or use Deals List -> "Near McDonough".
- A webcam works for barcode scanning on localhost. Your phone can't use the camera against this PC (browsers
  only allow the camera on https), so for scanning in the store use the GitHub Pages setup below.
- Manual refresh without the launcher: open a terminal in the folder and run `python update_list.py`.

## Put it on your phone (free, about 10 minutes, refreshes itself every morning)
1. On github.com create a new **public** repository named `penny-scanner` (no README).
2. On its "uploading an existing file" page, drag in everything in this folder except `raw` and `__pycache__`
   (include the `vendor` folder and `refresh.yml`), then Commit changes.
3. Settings -> Pages -> Build and deployment -> Source: **GitHub Actions**.
4. Open `refresh.yml` on github.com, click the pencil (Edit), and in the file-name box put `.github/workflows/`
   in front of the name so it becomes `.github/workflows/refresh.yml`. Commit. That starts the first run.
5. When the run on the Actions tab is green, open https://<your-username>.github.io/penny-scanner/ on your phone
   and add it to your home screen. The list refreshes and republishes itself every morning after that.

Static PWA: scan a barcode (or take a photo, or type a UPC / SKU / Lowe's item # / Walmart item ID) and check it
against crowdsourced penny lists (Home Depot, Lowe's, Dollar General) and Walmart clearance leads.
Every item has a store, a date and its source URL(s). Nothing is invented: codes and prices come from the sources.

Files: index.html, app.js, vendor/zxing.min.js (@zxing/library 0.21.3, vendored), penny-list.json (schema 2, all stores),
manifest.webmanifest, sw.js (offline cache), icons, update_list.py (refresh, Home Depot fetcher + combiner),
store_fetchers.py (Dollar General, Lowe's, Walmart fetchers), deploy.sh, raw/ (cached source pages, not deployed).

Sources
- Home Depot: PennyCentral, Penny Recon (+ weekly receipts report)
- Dollar General: Penny General (pennygeneral.net, this penny week's lists), PennyPinchinMom, GlitchNDealz
- Lowe's: ClearanceFinds monthly Lowe's penny list (item #, observed 1-6 cent prices, dated store rows)
- Walmart: GlitchNDealz dated in-store clearance posts (item ID + clearance and comparison price). No free source
  publishes store-level Walmart hidden clearance for this area; RebelSavings (free, but JS + Turnstile) and the
  Walmart app's "Check a price" scanner are the manual options.

Weekly refresh:  ./deploy.sh [--report-week <latest Monday with a Penny Recon report>]
Local test:      python3 -m http.server 8000   (camera works on http://localhost only; iPhone needs HTTPS)
Tests:           /home/box/pwvenv/bin/python /workspace/penny-test/test.py   (URL=... to test the live site)

Bump CACHE in sw.js whenever app files (index.html, app.js, sw.js, manifest) change; penny-list.json is network-first.
