# AI Lektor & BLAZE HARMONY (Antigravity Edition)

Samostatná jednostránková webová aplikace (Single-File SPA) pro topenáře a servisní techniky kotlů **BLAZE HARMONY** bez nutnosti vlastního aplikačního backendu.

## Struktura projektu

- `index.html` — kompletní klientská aplikace (HTML5 + Tailwind CSS CDN + JavaScript).
- `build_bundle.py` — Python skript pro vytěžení textů z PDF manuálů ve složce `pdfs/` a vygenerování `blaze-harmony-bundle.json`.
- `rules.json` — centrálně spravovaná servisní pravidla začleňovaná do JSON balíčku.
- `blaze-harmony-bundle.json` — výchozí vzdálený balíček připravený k hostování a okamžitému testování.
- `pdfs/` — složka pro vložení oficiálních PDF manuálů (COMFORT, GREEN, GREEN COMBI, LAMBDA atd.).

## Jak vygenerovat aktualizovaný JSON balíček z PDF

1. Vložte oficiální PDF soubory do složky `pdfs/`.
2. Nainstalujte knihovnu pro čtení PDF:
   ```bash
   pip install -r requirements.txt
   ```
3. Spusťte generátor:
   ```bash
   python build_bundle.py
   ```
   Skript vytěží text ze všech PDF souborů v `pdfs/`, spojí je s pravidly v `rules.json` a vytvoří `blaze-harmony-bundle.json`.

## Nasazení a konfigurace výchozí URL

1. Nahrajte `index.html` a `blaze-harmony-bundle.json` (případně samotný JSON balíček) na **GitHub Pages**, **Firebase Hosting** nebo firemní web s povoleným CORS (`Access-Control-Allow-Origin`).
2. Pokud je JSON balíček hostovaný na jiné adrese než `index.html`, upravte v `index.html`:
   - konstantní hodnotu `DEFAULT_SYNC_URL`
   - a výchozí atribut `value="..."` u prvku `#remoteSyncUrl`.
3. V aplikaci pak stačí vložit vlastní Google AI Studio API klíč (tlačítko **⚙️ API & Model**) a kliknout na **Synchronizovat**.
