# Guida Passo-Passo: Sistema Social RistHub a Costo Zero (0,00 €/mese)

Questa architettura ti permette di gestire **tutte e 4 le coppie di pagine Facebook + Instagram** (`RistHub Network`, `RistHub Academy`, `RistoTurni`, `Ristoinfluencer`) **a PC completamente spento**, ricevendo ogni mattina sul tuo smartphone Telegram l'anteprima pronta (foto, carosello o video Reel + testi) e pubblicando con **un solo tocco**.

---

## Perché resta 100% Gratuito per sempre?

| Componente | Servizio usato | Piano / Limite Gratuito | Costo |
| :--- | :--- | :--- | :--- |
| **Invio mattutino + Pubblicazione** | **GitHub Actions** | Illimitato su repo pubblici (o 2.000 min/mese su repo privati; usiamo ~10 min/mese) | **0,00 €** |
| **Hosting temporaneo foto e video** | **GitHub Raw CDN** | Incluso nel repository pubblico (nessun segreto è mai nel codice!) | **0,00 €** |
| **Notifiche e anteprime su Smartphone** | **Telegram Bot API** | Gratuito e illimitato tramite `@BotFather` | **0,00 €** |
| **Pulsante interattivo "1-Clic" 24/7** | **Cloudflare Workers** | 100.000 richieste/giorno gratuite, nessuna carta richiesta | **0,00 €** |
| **Pubblicazione su 4 FB + 4 IG** | **Meta Graph API v21.0** | API ufficiali Meta Business Suite | **0,00 €** |

> **Nota sulla sicurezza del repository pubblico:** Le chiavi e i token NON vanno mai scritti nei file, ma nella sezione criptata **Settings → Secrets and variables → Actions** di GitHub, invisibile a chiunque tranne che al tuo account.

---

## Passo 1 · Crea il tuo Bot Telegram personale (3 minuti)

1. Apri **Telegram** sullo smartphone, cerca **`@BotFather`** (spunta blu verificata) e premi **Avvia**.
2. Invia il comando `/newbot`.
3. Scegli un nome (es. `Regia Social RistHub`) e uno username che finisca per `bot` (es. `risthub_regia_bot`).
4. Copia il **`TELEGRAM_BOT_TOKEN`** che ti restituisce (es. `7123456789:AAH...`).
5. Apri la chat del tuo nuovo bot appena creato e premi **Avvia** (scrivigli `ciao`).
6. Per conoscere il tuo **`TELEGRAM_CHAT_ID`** numerico, cerca su Telegram `@userinfobot`, premi **Avvia** e copia il numero alla voce `Id` (es. `123456789`). *(Serve a garantire che solo il tuo telefono possa premere "Pubblica"!)*.

---

## Passo 2 · Carica questa cartella su GitHub (4 minuti)

1. Crea un account gratuito su [github.com](https://github.com) (se non ne hai già uno).
2. Clicca su **New repository**, chiamalo `risthub-social-engine`, imposta **Public** (così Meta può scaricare gratuitamente foto e video da `raw.githubusercontent.com` e hai minuti illimitati!) e clicca **Create repository**.
3. Carica tutti i file di questa cartella (`assets/`, `calendar/`, `cloudflare_worker/`, `media/`, `scripts/`, `.github/workflows/`, `requirements.txt`).
4. Crea un **Personal Access Token** su GitHub (servirà a Cloudflare per far partire la pubblicazione quando tocchi il pulsante su Telegram):
   - Vai su GitHub → clicca la tua icona in alto a destra → **Settings** → **Developer settings** → **Personal access tokens** → **Fine-grained tokens** → **Generate new token**.
   - Nome: `Cloudflare-Telegram-Trigger`, Scadenza: `1 year`.
   - Sotto *Repository access* scegli **Only select repositories** → seleziona `risthub-social-engine`.
   - Sotto *Repository permissions* imposta **Actions** su **Read and write**.
   - Clicca **Generate token** e copia il valore (`GITHUB_PAT`).

---

## Passo 3 · Attiva il pulsante "1-Clic" su Cloudflare Workers (5 minuti)

1. Registrati gratis su [dash.cloudflare.com](https://dash.cloudflare.com) (nessuna carta richiesta).
2. Nel menu a sinistra vai su **Compute (Workers) → Workers & Pages** → **Create** → **Create Worker**.
3. Chiamalo `risthub-telegram-webhook` e clicca **Deploy**.
4. Clicca **Edit code**, cancella il codice di esempio, incolla l'intero contenuto del file `cloudflare_worker/telegram_webhook.js` e clicca **Deploy** in alto a destra.
5. Vai nella scheda **Settings → Variables and Secrets** del Worker e aggiungi queste 4 variabili:
   - `TELEGRAM_BOT_TOKEN` = il token di `@BotFather`
   - `TELEGRAM_CHAT_ID` = il tuo ID numerico Telegram
   - `GITHUB_PAT` = il token GitHub creato al Passo 2
   - `GITHUB_REPO` = `tuo-username-github/risthub-social-engine`
6. Copia l'URL del tuo Worker (es. `https://risthub-telegram-webhook.tuonome.workers.dev`) e apri una sola volta nel browser questo indirizzo (sostituendo `<TOKEN_BOT>` e `<URL_WORKER>`):
   ```
   https://api.telegram.org/bot<TOKEN_BOT>/setWebhook?url=<URL_WORKER>
   ```
   Apparirà `{"ok":true,"result":true,"description":"Webhook was set"}`. Fatto!

---

## Passo 4 · Ottieni i Token Permanenti di Facebook + Instagram (10 minuti, una tantum)

Dato che le tue 4 pagine Facebook sono già collegate ai rispettivi profili Instagram Business/Creator nella **Meta Business Suite**:

1. Vai su [developers.facebook.com/apps](https://developers.facebook.com/apps) → **Crea App** → tipo **Altro → Aziendale (Business)** → chiamala `RistHub Social Publisher` e collegala al tuo Business Portfolio.
2. Nella dashboard dell'app aggiungi il prodotto **Instagram Graph API** (o *Facebook Login for Business*).
3. **Per avere un Token che NON SCADE MAI (System User Token):**
   - Apri [business.facebook.com/settings](https://business.facebook.com/settings) → **Utenti → Utenti di sistema (System Users)**.
   - Clicca **Aggiungi**, chiamalo `Bot RistHub` con ruolo **Admin**.
   - Clicca **Aggiungi risorse (Assign Assets)**:
     - Seleziona **Pagine** → spunta tutte e 4 le pagine (`RistHub`, `RistHub Academy`, `RistoTurni`, `Ristoinfluencer`) con controllo completo / pubblicazione contenuti.
     - Seleziona **Account Instagram** → spunta tutti e 4 gli account Instagram.
     - Seleziona **App** → spunta `RistHub Social Publisher`.
   - Clicca **Genera nuovo token**, seleziona l'app, imposta scadenza **Mai (Never)** e spunta questi permessi:
     - `pages_show_list`
     - `pages_read_engagement`
     - `pages_manage_posts`
     - `instagram_basic`
     - `instagram_content_publish`
4. Con quel Token di Sistema chiama nel [Graph API Explorer](https://developers.facebook.com/tools/explorer/):
   ```
   me/accounts?fields=id,name,access_token,instagram_business_account
   ```
   Otterrai in una sola schermata, per ciascuna delle 4 pagine:
   - `id` → è il tuo **`FB_PAGE_ID_...`**
   - `instagram_business_account.id` → è il tuo **`IG_USER_ID_...`**
   - `access_token` → è il tuo **`META_PAGE_TOKEN_...`** permanente!

---

## Passo 5 · Inserisci i Secrets su GitHub (3 minuti)

Nel tuo repository GitHub vai su **Settings → Secrets and variables → Actions → New repository secret** e inserisci:

- `TELEGRAM_BOT_TOKEN` e `TELEGRAM_CHAT_ID`
- Per **RistHub Network**: `FB_PAGE_ID_RISTHUB`, `IG_USER_ID_RISTHUB`, `META_PAGE_TOKEN_RISTHUB`
- Per **RistHub Academy**: `FB_PAGE_ID_ACADEMY`, `IG_USER_ID_ACADEMY`, `META_PAGE_TOKEN_ACADEMY`
- Per **RistoTurni**: `FB_PAGE_ID_RISTOTURNI`, `IG_USER_ID_RISTOTURNI`, `META_PAGE_TOKEN_RISTOTURNI`
- Per **Ristoinfluencer**: `FB_PAGE_ID_RISTOINFLUENCER`, `IG_USER_ID_RISTOINFLUENCER`, `META_PAGE_TOKEN_RISTOINFLUENCER`

Per fare subito una prova: vai nella scheda **Actions** di GitHub → **01 · Anteprima Mattutina su Telegram** → **Run workflow** (scrivi `0` in `day_override` per testare il Lunedì). Dopo 10 secondi il tuo telefono vibrerà con tutte le anteprime e i pulsanti `[✅ Pubblica FB + IG]`!

---

## Come lavoreremo insieme per le prossime settimane?

Una volta fatto questo setup iniziale, **non dovrai più toccare nulla di tecnico**:
1. Ogni 2 o 4 settimane mi scrivi qui su Arena: *"Prepariamo il pacchetto per le prossime 2 settimane (magari spingendo una promo su Academy o una novità di RistoTurni)"*.
2. Io ti genero subito il nuovo file JSON + tutte le immagini, caroselli, storie e video Reel `.mp4` pronti.
3. Tu trascini la cartella aggiornata su GitHub in 30 secondi e torni al tuo lavoro: ogni mattina alle 8:30 il tuo smartphone ti mostrerà i post del giorno pronti da approvare con un dito!
