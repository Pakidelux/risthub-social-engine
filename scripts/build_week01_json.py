import json
from pathlib import Path

calendar_data = {
    "calendar_id": "week_01",
    "calendar_name": "Settimana Pilota 1 — Lancio Coordinato Ecosistema RistHub",
    "start_monday": "2026-11-30",
    "brands": {
        "risthub": {
            "name": "RistHub Network",
            "handle": "@risthub",
            "url": "https://risthub.com",
            "tagline": "Strumenti, formazione e contatti per la ristorazione",
            "primary_color": "#251911",
            "accent_color": "#AA5525",
            "bg_color": "#F8F3E9",
            "text_dark": "#251911"
        },
        "academy": {
            "name": "RistHub Academy",
            "handle": "@risthubacademy",
            "url": "https://risthubacademy.com",
            "tagline": "Marketing Digitale & AI per Ristoratori",
            "primary_color": "#123329",
            "accent_color": "#FB7510",
            "bg_color": "#FFFAF2",
            "text_dark": "#0F172A"
        },
        "ristoturni": {
            "name": "RistoTurni",
            "handle": "@ristoturni",
            "url": "https://app.risthub.com",
            "tagline": "Turni e compensi del locale in un unico posto",
            "primary_color": "#0F172A",
            "accent_color": "#FBBF24",
            "bg_color": "#FFFBEB",
            "text_dark": "#0F172A"
        },
        "ristoinfluencer": {
            "name": "Ristoinfluencer",
            "handle": "@ristoinfluencer",
            "url": "https://ristoinfluencer.risthub.com",
            "tagline": "Da cliente affezionato a creator del tuo quartiere",
            "primary_color": "#231815",
            "accent_color": "#B52720",
            "bg_color": "#FFF4E2",
            "text_dark": "#231815"
        }
    },
    "items": [
        # ==================== LUNEDÌ (Day 0) ====================
        {
            "id": "w1_lun_ristoturni_post",
            "day_index": 0,
            "day_name": "Lunedì",
            "time": "09:30",
            "brand": "ristoturni",
            "format": "post",
            "title": "Stop ai turni su fogli volanti e chat notturne",
            "photo_asset": "photo_turni.webp",
            "slides": [
                {
                    "badge": "GESTIONE LOCALE",
                    "headline": "Ancora turni su fogli volanti e WhatsApp alle 23:30?",
                    "subheadline": "Prepara la settimana di Sala, Cucina, Bar e Pizzeria in pochi minuti e controlla subito i compensi stimati.",
                    "cta": "14 giorni gratis · Senza carta → app.risthub.com"
                }
            ],
            "caption_ig": "Il lunedì mattina (o la domenica notte) non dovrebbe iniziare con dieci messaggi vocali per incastrare la settimana di sala e cucina. 📋⏱️\n\nCon RistoTurni organizzi i turni di tutto il locale in un'unica vista chiara:\n✅ Pianifichi Sala, Cucina, Pizzeria e Bar\n✅ Gestisci i cambi turno dell'ultimo minuto senza caos\n✅ Visualizzi in automatico le ore e il compenso lordo stimato per ogni collaboratore\n\nPuoi provarlo subito per 14 giorni gratis (nessuna carta richiesta) e continuare anche dopo col piano Demo gratuito fino a 3 dipendenti.\n\n🔗 Trovi il link diretto in bio per preparare la tua prima settimana!\n\n#RistoTurni #RistHub #GestioneRistorante #TurniRistorante #RistorazioneItaliana #TitolareDiRistorante #PizzeriaItaliana #BarItaliano #BrigataDiCucina #SalaECucina",
            "caption_fb": "Il lunedì non dovrebbe iniziare con fogli cancellati a penna e dieci messaggi per incastrare i turni di sala e cucina. 📋⏱️\n\nCon RistoTurni prepari la settimana del locale, aggiorni i cambi turno dell'ultimo minuto e consulti le stime dei compensi in un unico posto.\n\n👉 Inizia la prova gratuita di 14 giorni (nessuna carta di credito richiesta): https://app.risthub.com\n\n(Dal 15° giorno puoi restare gratis fino a 3 dipendenti col piano Demo, oppure passare a Pro con dipendenti illimitati a 12,99 €/mese).",
            "media_files": ["media/week_01/w1_lun_ristoturni_post_01.png"]
        },
        {
            "id": "w1_lun_ristoturni_story",
            "day_index": 0,
            "day_name": "Lunedì",
            "time": "11:30",
            "brand": "ristoturni",
            "format": "story",
            "title": "Storia Sondaggio: Come fai i turni oggi?",
            "photo_asset": "ristoturni_cucina.webp",
            "slides": [
                {
                    "badge": "SONDAGGIO RAPIDO 📊",
                    "headline": "Oggi come organizzi i turni del tuo locale?",
                    "subheadline": "A) Foglio di carta in bacheca\nB) Excel + screenshot su WhatsApp\nC) Un gestionale dedicato\n\nScopri come risparmiare ore ogni settimana!",
                    "cta": "PROVA GRATIS 14 GG → app.risthub.com"
                }
            ],
            "caption_ig": "Storia interattiva: aggiungi lo sticker Sondaggio di Instagram se desideri raccogliere voti diretti!",
            "caption_fb": "Come organizzi i turni oggi? Provalo gratis su https://app.risthub.com",
            "media_files": ["media/week_01/w1_lun_ristoturni_story_01.png"]
        },
        {
            "id": "w1_lun_academy_carousel",
            "day_index": 0,
            "day_name": "Lunedì",
            "time": "14:30",
            "brand": "academy",
            "format": "carousel",
            "title": "Carosello: Il post del Piatto del Giorno con l'AI",
            "photo_asset": "photo_academy.webp",
            "slides": [
                {
                    "badge": "TOOLKIT PRATICO AI · 1/4",
                    "headline": "Come scrivere il post del Piatto del Giorno in 3 minuti",
                    "subheadline": "Senza frasi finte da robot e senza fissare lo schermo vuoto prima del servizio.",
                    "cta": "Scorri l'esempio pratico →"
                },
                {
                    "badge": "IL PUNTO DI PARTENZA · 2/4",
                    "headline": "Parti solo dai fatti reali della tua cucina",
                    "subheadline": "Esempio dati grezzi:\n• Piatto: Paccheri con pomodoro, melanzane rosolate e basilico\n• Quando: Disponibili martedì sera\n• Tono: Accogliente, semplice, concreto.",
                    "cta": "Guarda la bozza ottenuta →"
                },
                {
                    "badge": "LA TRACCIA PRONTA · 3/4",
                    "headline": "«Martedì sera i paccheri incontrano pomodoro e melanzane rosolate...»",
                    "subheadline": "«...con basilico aggiunto alla fine. Un piatto semplice da raccontare e da gustare con calma, condividendo la serata con chi hai voglia di vedere.»",
                    "cta": "Tu controlli, adatti e pubblichi →"
                },
                {
                    "badge": "RISTORAZIONE DIGITALE · 4/4",
                    "headline": "Guida 47 pagine + Toolkit AI + Video + 4 Ebook inclusi",
                    "subheadline": "Prompt pronti da copiare per post, recensioni, menu e promozioni. Pagamento unico di lancio: 29 € (zero abbonamenti).",
                    "cta": "Scopri il Bundle → risthubacademy.com"
                }
            ],
            "caption_ig": "Pubblicare sui social del locale quando hai la linea da preparare è difficile. Il segreto non è delegare tutto alla cieca all'AI, ma avere una traccia chiara da cui partire. 🍝✍️\n\nScorri le slide per vedere un estratto reale del nostro Toolkit AI: da 3 dati veloci sul piatto del giorno a una bozza pulita, credibile e pronta da rivedere prima del servizio.\n\nDentro RistHub Academy trovi il percorso «Ristorazione Digitale»:\n📘 Guida PDF di 47 pagine (11 moduli, 33 lezioni)\n🤖 Toolkit operativo AI di 13 pagine con prompt da copiare\n🎬 Video introduttivo + contenuto online\n🎁 4 Ebook in omaggio (7 Leve Marketing, Cucina, Pizzeria e Sala d'Eccellenza)\n\nTutto a 29 € con pagamento unico (nessun abbonamento).\n🔗 Link in bio per sfogliare l'anteprima del modulo!\n\n#RistHubAcademy #MarketingRistorazione #RistorazioneDigitale #RistoratoriItaliani #PizzeriaItaliana #SocialMediaRistoranti #AIRistorazione #FoodMarketingItalia",
            "caption_fb": "Scrivere i post del locale a ridosso del servizio non deve portarti via mezz'ora ogni volta. 🍝✍️\n\nSfoglia questo estratto pratico dal Toolkit AI di RistHub Academy: parti dagli ingredienti reali del tuo piatto, ottieni una prima bozza sobria e concreta, la controlli e pubblichi.\n\nScopri il bundle completo «Ristorazione Digitale» (Guida 47 pag + Toolkit AI + Video + 4 Ebook inclusi su Marketing, Cucina, Pizzeria e Sala) a 29 € pagamento unico:\n👉 https://risthubacademy.com",
            "media_files": [
                "media/week_01/w1_lun_academy_carousel_01.png",
                "media/week_01/w1_lun_academy_carousel_02.png",
                "media/week_01/w1_lun_academy_carousel_03.png",
                "media/week_01/w1_lun_academy_carousel_04.png"
            ]
        },
        {
            "id": "w1_lun_academy_story",
            "day_index": 0,
            "day_name": "Lunedì",
            "time": "18:00",
            "brand": "academy",
            "format": "story",
            "title": "Storia: 4 Ebook inclusi nel Bundle 29€",
            "photo_asset": "photo_academy.webp",
            "slides": [
                {
                    "badge": "4 BONUS INCLUSI 🎁",
                    "headline": "Il marketing fuori.\nL'esperienza dentro il locale.",
                    "subheadline": "Nel bundle da 29 € ricevi subito anche:\n1️⃣ Le 7 Leve del Marketing\n2️⃣ Cucina d'Eccellenza\n3️⃣ Pizzeria d'Eccellenza\n4️⃣ Sala d'Eccellenza",
                    "cta": "SCOPRI TUTTO → risthubacademy.com"
                }
            ],
            "caption_ig": "4 ebook già inclusi nei 29 € del bundle Ristorazione Digitale.",
            "caption_fb": "Scopri tutti i materiali inclusi su https://risthubacademy.com",
            "media_files": ["media/week_01/w1_lun_academy_story_01.png"]
        },

        # ==================== MARTEDÌ (Day 1) ====================
        {
            "id": "w1_mar_risthub_post",
            "day_index": 1,
            "day_name": "Martedì",
            "time": "10:00",
            "brand": "risthub",
            "format": "post",
            "title": "Benvenuti su RistHub: il Network B2B della ristorazione",
            "photo_asset": "photo_network.webp",
            "slides": [
                {
                    "badge": "ECOSISTEMA RISTORAZIONE",
                    "headline": "Ristoratori, Professionisti e Fornitori in un unico Network.",
                    "subheadline": "Strumenti operativi, formazione pratica e contatti qualificati per far crescere chi lavora ogni giorno nell'Ho.Re.Ca.",
                    "cta": "Scegli il tuo profilo → risthub.com"
                }
            ],
            "caption_ig": "Chi lavora nella ristorazione sa quanto sia dispersivo cercare collaboratori affidabili, fornitori giusti e strumenti semplici per gestire il locale. 🤝🍽️\n\nRistHub nasce proprio per unire in un unico punto di riferimento:\n🏪 Ristoratori e aziende Ho.Re.Ca.\n👨‍🍳 Professionisti di cucina, sala, pizzeria e bar\n🚚 Fornitori selezionati del settore\n\nOltre al Network professionale, trovi soluzioni verticali pronte all'uso: gestione turni (RistoTurni), formazione digitale con AI (RistHub Academy) e promozione territoriale (Ristoinfluencer).\n\n🔗 Entra nel Network scegliendo il tuo profilo dal link in bio!\n\n#RistHub #HoReCaItalia #RistorazioneItaliana #NetworkRistorazione #Ristoratori #ChefItaliani #SalaECucina #FornitoriRistorazione #FoodBusinessItalia",
            "caption_fb": "Strumenti, formazione e contatti qualificati per chi lavora ogni giorno nella ristorazione. 🤝🍽️\n\nChe tu sia un Ristoratore, un Professionista di sala/cucina o un Fornitore Ho.Re.Ca., su RistHub trovi un ecosistema costruito sulle esigenze reali del settore.\n\n👉 Scegli il tuo profilo ed entra nel Network: https://risthub.com",
            "media_files": ["media/week_01/w1_mar_risthub_post_01.png"]
        },
        {
            "id": "w1_mar_risthub_story",
            "day_index": 1,
            "day_name": "Martedì",
            "time": "12:30",
            "brand": "risthub",
            "format": "story",
            "title": "Storia: Qual è il tuo ruolo nell'Ho.Re.Ca.?",
            "photo_asset": "photo_network.webp",
            "slides": [
                {
                    "badge": "ENTRA NEL NETWORK 🤝",
                    "headline": "Qual è il tuo ruolo nella ristorazione?",
                    "subheadline": "• Ristoratore o Titolare\n• Professionista (Cucina, Sala, Bar, Pizzeria)\n• Fornitore Ho.Re.Ca.\n\nIscriviti al profilo dedicato a te!",
                    "cta": "REGISTRATI ORA → risthub.com"
                }
            ],
            "caption_ig": "Scegli il tuo profilo su risthub.com",
            "caption_fb": "Entra nel Network della ristorazione: https://risthub.com",
            "media_files": ["media/week_01/w1_mar_risthub_story_01.png"]
        },
        {
            "id": "w1_mar_ristoinfluencer_post",
            "day_index": 1,
            "day_name": "Martedì",
            "time": "18:30",
            "brand": "ristoinfluencer",
            "format": "post",
            "title": "Da cliente affezionato a Ristoinfluencer di Quartiere",
            "photo_asset": "photo_creator.webp",
            "slides": [
                {
                    "badge": "NUOVE OPPORTUNITÀ LOCALI",
                    "headline": "Vai nello stesso locale da anni e fotografi sempre ogni piatto?",
                    "subheadline": "Non servono 100.000 follower: scopri come trasformare la tua passione in una proposta concreta per i locali del tuo quartiere.",
                    "cta": "Manuale + 5 Bonus (27 €) → ristoinfluencer.risthub.com"
                }
            ],
            "caption_ig": "Conosci il menu a memoria, fotografi ogni piatto ben riuscito e sei la prima persona a cui gli amici chiedono: «Dove andiamo a cena stasera?» 📸🍕\n\nI ristoratori di quartiere non hanno bisogno di influencer lontani centinaia di chilometri: cercano persone reali del territorio che sappiano raccontare piatti, atmosfera e lavoro dietro le quinte con uno smartphone.\n\nCon il manuale «Ristoinfluencer · Edizione Start» impari in 30 giorni (bastano ~3 ore a settimana) come:\n1️⃣ Studiare il locale giusto\n2️⃣ Sistemare bio, foto e rubriche del tuo profilo\n3️⃣ Creare 3 contenuti d'esempio col telefono\n4️⃣ Presentarti al titolare in modo professionale\n5️⃣ Definire accordi chiari e report mensili\n\n🔗 Trovi il percorso completo + 5 bonus operativi (27 € pagamento unico) nel link in bio!\n\n#Ristoinfluencer #FoodCreatorItalia #FoodLoverItalia #ContentCreatorItalia #RistorantiDiQuartiere #LocalFoodItalia #UGCItalia #RistHub #RaccontareIlCibo",
            "caption_fb": "Quando un piatto ti conquista lo fotografi, lo consigli agli amici e magari lasci una recensione curata? 📸🍕\n\nNon ti servono decine di migliaia di follower né attrezzatura costosa: ti basta lo smartphone e un metodo serio per presentare una proposta concreta ai titolari dei locali della tua zona.\n\nScopri «Ristoinfluencer · Edizione Start» (Manuale in 8 capitoli + 5 bonus operativi a 27 € pagamento unico):\n👉 https://ristoinfluencer.risthub.com",
            "media_files": ["media/week_01/w1_mar_ristoinfluencer_post_01.png"]
        },
        {
            "id": "w1_mar_ristoinfluencer_story",
            "day_index": 1,
            "day_name": "Martedì",
            "time": "20:00",
            "brand": "ristoinfluencer",
            "format": "story",
            "title": "Storia Test: Sei già un Ristoinfluencer?",
            "photo_asset": "photo_creator.webp",
            "slides": [
                {
                    "badge": "CHECKLIST VELOCE 📸",
                    "headline": "Fai almeno 2 di queste 3 cose a cena fuori?",
                    "subheadline": "✓ Fotografi il piatto prima di iniziare\n✓ Consigli sempre locali di zona agli amici\n✓ Vorresti collaborare coi ristoranti che ami\n\nBasta lo smartphone e 3 ore a settimana!",
                    "cta": "INIZIA IN 30 GIORNI → ristoinfluencer.risthub.com"
                }
            ],
            "caption_ig": "Trasforma la tua passione in proposte reali per i locali del tuo quartiere.",
            "caption_fb": "Scopri il percorso su https://ristoinfluencer.risthub.com",
            "media_files": ["media/week_01/w1_mar_ristoinfluencer_story_01.png"]
        },

        # ==================== MERCOLEDÌ (Day 2) ====================
        {
            "id": "w1_mer_academy_post",
            "day_index": 2,
            "day_name": "Mercoledì",
            "time": "14:30",
            "brand": "academy",
            "format": "post",
            "title": "Rispondere alle recensioni critiche con l'AI senza errori",
            "photo_asset": "photo_academy.webp",
            "slides": [
                {
                    "badge": "GESTIONE RECENSIONI",
                    "headline": "«Abbiamo aspettato molto e nessuno ci ha aggiornati.»",
                    "subheadline": "Rispondere d'impulso a fine servizio fa danni. Nel Toolkit AI trovi i prompt per rispondere con misura, senza inventare scuse o rimborsi.",
                    "cta": "Guida + Toolkit AI · 29 € → risthubacademy.com"
                }
            ],
            "caption_ig": "Finisci il servizio del sabato sera, sei stanco e leggi una recensione critica sull'attesa ai tavoli. Rispondere a caldo è la trappola numero uno per la reputazione online di un locale. 💬🛑\n\nChi legge la tua risposta non è solo il cliente scontento: sono tutte le persone che stanno decidendo dove prenotare domani sera.\n\nNel Toolkit AI di RistHub Academy trovi prompt già calibrati per la ristorazione che ti aiutano a:\n✔️ Mantenere un tono calmo, professionale e mai difensivo\n✔️ Non inventare ricostruzioni o promesse non verificate\n✔️ Invitare al contatto diretto proteggendo l'immagine del locale\n\nTutto incluso nel bundle «Ristorazione Digitale» (Guida 47 pag + Toolkit AI + Video + 4 Ebook) a 29 € pagamento unico.\n\n🔗 Link in bio per leggere l'estratto gratuito!\n\n#RistHubAcademy #RecensioniRistorante #ReputazioneOnline #GestioneRistorante #PizzeriaItaliana #MarketingRistorazione #TitolareDiLocale #HoReCaItalia",
            "caption_fb": "Rispondere a caldo a una recensione sull'attesa a fine serata rischia di allontanare i nuovi clienti che leggono. 💬\n\nNel Toolkit AI di RistHub Academy trovi prompt pratici per preparare risposte equilibrate, verificare l'accaduto col team e invitare al dialogo senza inventare scuse o rimborsi automatici.\n\nScopri l'esempio completo sul sito (Bundle completo a 29 € una tantum, zero abbonamenti):\n👉 https://risthubacademy.com",
            "media_files": ["media/week_01/w1_mer_academy_post_01.png"]
        },
        {
            "id": "w1_mer_academy_story",
            "day_index": 2,
            "day_name": "Mercoledì",
            "time": "19:00",
            "brand": "academy",
            "format": "story",
            "title": "Storia: Zero abbonamenti, studi al tuo ritmo",
            "photo_asset": "photo_academy.webp",
            "slides": [
                {
                    "badge": "STUDIO AUTONOMO · PRATICO",
                    "headline": "Meno tentativi sparsi.\nPiù chiarezza sui social.",
                    "subheadline": "• 11 moduli e 33 lezioni sintetiche\n• Prompt AI copiabili subito\n• 29 € pagamento unico\n• Nessun rinnovo automatico",
                    "cta": "SFOGLIA IL MODULO 4 → risthubacademy.com"
                }
            ],
            "caption_ig": "Sfoglia 4 pagine reali della guida direttamente sul sito!",
            "caption_fb": "Sfoglia l'anteprima gratuita della guida su https://risthubacademy.com",
            "media_files": ["media/week_01/w1_mer_academy_story_01.png"]
        },

        # ==================== GIOVEDÌ (Day 3) ====================
        {
            "id": "w1_gio_risthub_carousel",
            "day_index": 3,
            "day_name": "Giovedì",
            "time": "10:30",
            "brand": "risthub",
            "format": "carousel",
            "title": "Carosello: Le 4 soluzioni dell'ecosistema RistHub",
            "photo_asset": "risthub_hero.png",
            "slides": [
                {
                    "badge": "L'ECOSISTEMA RISTHUB · 1/4",
                    "headline": "4 sfide quotidiane di un locale. 1 unico punto di riferimento.",
                    "subheadline": "Scopri come i progetti RistHub lavorano insieme per semplificare gestione, squadra e visibilità.",
                    "cta": "Scorri le 4 soluzioni →"
                },
                {
                    "badge": "01 · NETWORK & TURNI · 2/4",
                    "headline": "Persone giuste e turni ordinati in Sala e Cucina",
                    "subheadline": "• RistHub Network: connette ristoratori, professionisti e fornitori.\n• RistoTurni: calendario settimanale, cambi turno e stima compensi.",
                    "cta": "Continua a scorrere →"
                },
                {
                    "badge": "02 · FORMAZIONE & CREATOR · 3/4",
                    "headline": "Comunicare meglio online e farsi conoscere nel quartiere",
                    "subheadline": "• RistHub Academy: guida pratica Marketing & AI con prompt pronti.\n• Ristoinfluencer: connette i locali con creator appassionati del territorio.",
                    "cta": "Da dove iniziare oggi? →"
                },
                {
                    "badge": "INIZIA DA RISTHUB.COM · 4/4",
                    "headline": "Scegli lo strumento più utile alla tua attività adesso.",
                    "subheadline": "Entra nel Network, prova gratuitamente RistoTurni per 14 giorni o esplora i percorsi formativi dedicati.",
                    "cta": "Esplora tutto su risthub.com"
                }
            ],
            "caption_ig": "Gestire un locale oggi significa fare dieci mestieri insieme: coordinare la brigata, trovare fornitori seri, scrivere i post, rispondere alle recensioni e farsi notare nel proprio quartiere. 🔄🍽️\n\nAbbiamo progettato RistHub come un ecosistema modulare in cui scegli solo ciò che ti serve davvero adesso:\n1️⃣ RistHub Network — Contatti tra ristoratori, professionisti e fornitori\n2️⃣ RistoTurni — Organizzazione turni e calcolo compensi stimati\n3️⃣ RistHub Academy — Metodo e prompt AI per il marketing del locale\n4️⃣ Ristoinfluencer — Collaborazioni tra locali e creator di quartiere\n\n🔗 Esplora tutte le soluzioni dal link in bio!\n\n#RistHub #RistorazioneModerna #GestioneLocale #HoReCa #RistoratoriItaliani #InnovazioneRistorazione #PizzerieItaliane #BarERistoranti",
            "caption_fb": "Un unico ecosistema pensato per chi vive la ristorazione ogni giorno. 🔄🍽️\n\nDal Network tra ristoratori, professionisti e fornitori fino alla gestione dei turni (RistoTurni), alla formazione pratica con l'AI (RistHub Academy) e alle collaborazioni locali (Ristoinfluencer).\n\n👉 Esplora tutte le soluzioni su: https://risthub.com",
            "media_files": [
                "media/week_01/w1_gio_risthub_carousel_01.png",
                "media/week_01/w1_gio_risthub_carousel_02.png",
                "media/week_01/w1_gio_risthub_carousel_03.png",
                "media/week_01/w1_gio_risthub_carousel_04.png"
            ]
        },
        {
            "id": "w1_gio_ristoturni_carousel",
            "day_index": 3,
            "day_name": "Giovedì",
            "time": "15:00",
            "brand": "ristoturni",
            "format": "carousel",
            "title": "Carosello: Cambi turno + stima compensi in tempo reale",
            "photo_asset": "ristoturni_sala.webp",
            "slides": [
                {
                    "badge": "ZERO SORPRESE A FINE MESE · 1/3",
                    "headline": "Assegni un turno in più al sabato? Vedi subito il compenso stimato.",
                    "subheadline": "Niente calcoli a mano all'ultimo secondo: ogni modifica aggiorna ore e stima lorda in tempo reale.",
                    "cta": "Guarda come funziona →"
                },
                {
                    "badge": "SALA, CUCINA, BAR, PIZZERIA · 2/3",
                    "headline": "Tutta la squadra in una tabella limpida da PC o smartphone",
                    "subheadline": "Gestisci Pranzo, Cena e riposi per ogni reparto. Aggiorna i cambi dell'ultimo minuto senza riscrivere tutto daccapo.",
                    "cta": "Quanto costa RistoTurni? →"
                },
                {
                    "badge": "PREZZO TRASPARENTE · 3/3",
                    "headline": "14 giorni gratis. Poi resti gratis fino a 3 dipendenti!",
                    "subheadline": "E se hai una squadra più grande, RistoTurni Pro con dipendenti illimitati costa solo 12,99 €/mese. Nessuna carta per iniziare.",
                    "cta": "Provalo ora → app.risthub.com"
                }
            ],
            "caption_ig": "Quando cambi un turno del venerdì o aggiungi un extra il sabato sera, sai già come impatta sulle ore settimanali e sui compensi stimati della squadra? 📊👨‍🍳\n\nSu RistoTurni assegni Pranzo o Cena con un clic e vedi subito ore accumulate e compenso lordo stimato per ciascun collaboratore di sala, cucina, bar o pizzeria.\n\n💡 La parte più comoda?\n• Inizi con 14 giorni di prova gratuita senza inserire alcuna carta\n• Dal 15° giorno puoi continuare GRATIS col piano Demo (fino a 3 dipendenti)\n• Passi a Pro (dipendenti illimitati a 12,99 €/mese) solo se e quando decidi tu\n\n🔗 Prova l'anteprima interattiva dal link in bio!\n\n#RistoTurni #TurniDiLavoro #GestionePersonale #RistoranteItaliano #Pizzeria #BaristaItaliano #BrigataDiSala #RistHub",
            "caption_fb": "Assegni un turno per sabato sera e vedi all'istante ore totali e compenso lordo stimato. 📊👨‍🍳\n\nRistoTurni semplifica la settimana di ristoranti, bar e pizzerie:\n✅ 14 giorni di prova gratuita senza carta di credito\n✅ Piano Demo gratuito anche dopo i 14 giorni (fino a 3 dipendenti)\n✅ Piano Pro facoltativo con dipendenti illimitati a soli 12,99 €/mese\n\n👉 Prova subito il calendario interattivo su: https://app.risthub.com",
            "media_files": [
                "media/week_01/w1_gio_ristoturni_carousel_01.png",
                "media/week_01/w1_gio_ristoturni_carousel_02.png",
                "media/week_01/w1_gio_ristoturni_carousel_03.png"
            ]
        },
        {
            "id": "w1_gio_ristoturni_story",
            "day_index": 3,
            "day_name": "Giovedì",
            "time": "18:30",
            "brand": "ristoturni",
            "format": "story",
            "title": "Storia: Fino a 3 dipendenti è Gratis anche dopo la prova!",
            "photo_asset": "photo_pizzeria.webp",
            "slides": [
                {
                    "badge": "LO SAPEVI? 💡",
                    "headline": "Hai un piccolo locale fino a 3 dipendenti?",
                    "subheadline": "Dopo i 14 giorni di prova gratuita puoi continuare a usare RistoTurni GRATIS col piano Demo.\n\nZero carta di credito richiesta.",
                    "cta": "INIZIA SUBITO → app.risthub.com"
                }
            ],
            "caption_ig": "Ideale per bar, piccole pizzerie e bistrot!",
            "caption_fb": "Inizia senza carta di credito su https://app.risthub.com",
            "media_files": ["media/week_01/w1_gio_ristoturni_story_01.png"]
        },

        # ==================== VENERDÌ (Day 4) ====================
        {
            "id": "w1_ven_academy_reel",
            "day_index": 4,
            "day_name": "Venerdì",
            "time": "14:00",
            "brand": "academy",
            "format": "reel",
            "title": "Reel: Ristorazione Digitale — Cosa trovi nei 29€ di lancio",
            "photo_asset": "photo_academy.webp",
            "scenes": [
                {
                    "badge": "RISTHUB ACADEMY",
                    "headline": "Sai cosa servi a tavola.\nOra scegli come raccontarlo online.",
                    "subtext": "Senza pubblicare a caso tra un servizio e l'altro."
                },
                {
                    "badge": "01 · GUIDA + TOOLKIT AI",
                    "headline": "47 pagine di metodo +\n13 pagine di Prompt AI pronti",
                    "subtext": "Post del giorno, descrizioni menu, recensioni e proposte settimanali."
                },
                {
                    "badge": "02 · 4 EBOOK IN OMAGGIO",
                    "headline": "7 Leve Marketing + Cucina,\nPizzeria e Sala d'Eccellenza",
                    "subtext": "Checklist pratiche anche per il rendimento della squadra."
                },
                {
                    "badge": "OFFERTA DI LANCIO · 29 €",
                    "headline": "Pagamento unico.\nZero abbonamenti.",
                    "subtext": "Vai su risthubacademy.com · Link in bio"
                }
            ],
            "caption_ig": "Pubblicare senza una direzione rende impossibile capire cosa funziona per il tuo locale. 🎯📲\n\nIn 15 secondi ti mostriamo cosa contiene il bundle «Ristorazione Digitale» di RistHub Academy:\n📘 Guida operativa di 47 pagine (11 moduli, 33 lezioni)\n🤖 Toolkit AI di 13 pagine con prompt da copiare e adattare\n🎥 Video introduttivo + contenuto online\n🎁 4 Ebook inclusi su Marketing, Cucina, Pizzeria e Sala\n\n29 € pagamento unico di lancio, nessun rinnovo automatico.\n🔗 Link in bio → risthubacademy.com\n\n#RistHubAcademy #ReelRistorazione #MarketingPerRistoranti #IntelligenzaArtificialeItalia #TitolareDiPizzeria #Ristoratori #ComunicazioneFood",
            "caption_fb": "Sai cosa servi ogni sera. Ora scegli come raccontarlo online con metodo e con l'aiuto pratico dell'AI. 🎯📲\n\nScopri tutto quello che ricevi subito nel bundle «Ristorazione Digitale» (29 € pagamento unico, zero abbonamenti):\n👉 https://risthubacademy.com",
            "media_files": ["media/week_01/w1_ven_academy_reel.mp4"]
        },
        {
            "id": "w1_ven_ristoinfluencer_carousel",
            "day_index": 4,
            "day_name": "Venerdì",
            "time": "18:30",
            "brand": "ristoinfluencer",
            "format": "carousel",
            "title": "Carosello: I 5 passi in 30 giorni per proporti a un locale",
            "photo_asset": "photo_creator.webp",
            "slides": [
                {
                    "badge": "IL METODO IN 30 GIORNI · 1/4",
                    "headline": "Come proporti al tuo ristorante preferito in 5 passi",
                    "subheadline": "Anche se parti da un profilo piccolo e hai solo lo smartphone.",
                    "cta": "Scorri la roadmap →"
                },
                {
                    "badge": "PASSI 1 & 2 · PREPARAZIONE · 2/4",
                    "headline": "1. Studia il locale\n2. Sistema il tuo profilo",
                    "subheadline": "Individua piatti forti, persone e momenti giusti da raccontare. Cura bio, foto e rubriche prima di farti avanti.",
                    "cta": "Poi passa all'azione →"
                },
                {
                    "badge": "PASSI 3, 4 & 5 · PROPOSTA · 3/4",
                    "headline": "3. Crea 3 esempi reali\n4. Presentati al titolare\n5. Definisci accordo e report",
                    "subheadline": "Non chiedere «collaboriamo?»: mostra tre contenuti già pronti e una traccia chiara di lavoro mensile.",
                    "cta": "Cosa include il Kit Start? →"
                },
                {
                    "badge": "EDIZIONE START · 27 € · 4/4",
                    "headline": "Manuale in 8 capitoli +\n5 Bonus operativi pronti",
                    "subheadline": "Include Quaderno 22 schede, 30 giorni di idee, Messaggi primo contatto, 6 Modelli grafici e Report mensile.",
                    "cta": "Inizia ora → ristoinfluencer.risthub.com"
                }
            ],
            "caption_ig": "L'errore che fanno quasi tutti gli aspiranti food creator? Scrivere in DM a un ristorante «Ciao, facciamo una collaborazione?» senza mostrare nulla di concreto. 🙅‍♂️📱\n\nUn titolare ha poco tempo e vuole capire subito che valore porti al suo locale. Scorri i 5 passi in 30 giorni del metodo Ristoinfluencer!\n\nNell'Edizione Start (27 € pagamento unico) trovi il Manuale in 8 capitoli più 5 bonus pratici:\n📓 Quaderno operativo (22 schede)\n💡 30 giorni di idee con formato e didascalia\n💬 Kit del primo contatto (WhatsApp, IG, Email)\n🎨 Libreria grafica (6 modelli)\n📈 Traccia Report mensile per il titolare\n\n🔗 Trovi tutto nel link in bio!\n\n#Ristoinfluencer #FoodBloggerItalia #DiventareCreator #UGCCreatorItalia #SocialMediaFood #LocaliDiQuartiere #RistHub",
            "caption_fb": "Come presentarsi al titolare di un locale senza farsi ignorare? Mostrando metodo, rispetto del lavoro in sala/cucina e tre esempi concreti realizzati col tuo smartphone. 📱🍽️\n\nSfoglia i 5 passi del percorso «Ristoinfluencer · Edizione Start» (Manuale 8 capitoli + 5 bonus operativi a 27 € pagamento unico):\n👉 https://ristoinfluencer.risthub.com",
            "media_files": [
                "media/week_01/w1_ven_ristoinfluencer_carousel_01.png",
                "media/week_01/w1_ven_ristoinfluencer_carousel_02.png",
                "media/week_01/w1_ven_ristoinfluencer_carousel_03.png",
                "media/week_01/w1_ven_ristoinfluencer_carousel_04.png"
            ]
        },
        {
            "id": "w1_ven_ristoinfluencer_story",
            "day_index": 4,
            "day_name": "Venerdì",
            "time": "20:30",
            "brand": "ristoinfluencer",
            "format": "story",
            "title": "Storia: Cosa scrivere al titolare al primo contatto?",
            "photo_asset": "photo_creator.webp",
            "slides": [
                {
                    "badge": "BONUS INCLUSO 💬",
                    "headline": "Non sai cosa scrivere al titolare del locale?",
                    "subheadline": "Nell'Edizione Start trovi il «Kit del Primo Contatto» con tracce pronte per:\n• WhatsApp\n• Direct Instagram\n• Email e incontro dal vivo",
                    "cta": "SCARICA IL KIT (27 €) → ristoinfluencer.risthub.com"
                }
            ],
            "caption_ig": "Il Kit del primo contatto è incluso tra i 5 bonus!",
            "caption_fb": "Scopri tutti i 5 bonus inclusi su https://ristoinfluencer.risthub.com",
            "media_files": ["media/week_01/w1_ven_ristoinfluencer_story_01.png"]
        },

        # ==================== SABATO (Day 5) ====================
        {
            "id": "w1_sab_risthub_reel",
            "day_index": 5,
            "day_name": "Sabato",
            "time": "11:00",
            "brand": "risthub",
            "format": "reel",
            "title": "Reel: Lavori nella ristorazione? Entra in RistHub",
            "photo_asset": "photo_network.webp",
            "scenes": [
                {
                    "badge": "RISTHUB.COM",
                    "headline": "Lavori nel mondo\ndella ristorazione?",
                    "subtext": "Ristoratori, Professionisti e Fornitori finalmente connessi."
                },
                {
                    "badge": "STRUMENTI OPERATIVI",
                    "headline": "Organizza i turni del locale\nsenza stress con RistoTurni",
                    "subtext": "Sala, cucina, bar e pizzeria con 14 giorni di prova gratuita."
                },
                {
                    "badge": "CRESCITA & VISIBILITÀ",
                    "headline": "Formazione AI pratica e\nCreator del tuo quartiere",
                    "subtext": "RistHub Academy + Ristoinfluencer per far crescere il locale."
                },
                {
                    "badge": "ISCRIVITI AL NETWORK",
                    "headline": "Scegli il tuo profilo\noggi stesso.",
                    "subtext": "Vai su risthub.com · Link in bio"
                }
            ],
            "caption_ig": "Un punto d'incontro concreto per chi manda avanti la ristorazione ogni giorno: titolari, brigate di cucina e sala, baristi, pizzaioli e fornitori. 🍽️🚀\n\nSu RistHub trovi contatti professionali, strumenti per organizzare i turni, formazione digitale sull'AI e nuove sinergie con i creator locali.\n\n🔗 Scegli il tuo profilo su risthub.com (link in bio)!\n\n#RistHub #Ristorazione #HoReCa #VitaDaRistoratore #ChefLifeItalia #SalaECucina #PizzaioliItaliani #BaristiItaliani #NetworkProfessionale",
            "caption_fb": "Ristoratori, Professionisti e Fornitori: entra nell'ecosistema pensato per semplificare il lavoro e creare nuove opportunità nella ristorazione. 🍽️🚀\n\n👉 Registrati scegliendo il tuo profilo su: https://risthub.com",
            "media_files": ["media/week_01/w1_sab_risthub_reel.mp4"]
        },
        {
            "id": "w1_sab_risthub_story",
            "day_index": 5,
            "day_name": "Sabato",
            "time": "16:00",
            "brand": "risthub",
            "format": "story",
            "title": "Storia: Buon servizio del sabato sera a tutte le brigate!",
            "photo_asset": "ristoturni_cucina.webp",
            "slides": [
                {
                    "badge": "SABATO SERA IN LINEA 🔥",
                    "headline": "Buon servizio a tutte le brigate di Sala, Cucina, Bar e Pizzeria!",
                    "subheadline": "Costruiamo ogni giorno strumenti e contatti per rendere il vostro lavoro più semplice e organizzato.",
                    "cta": "SCOPRI IL NETWORK → risthub.com"
                }
            ],
            "caption_ig": "Buon servizio del sabato sera da tutto il team RistHub!",
            "caption_fb": "Buon servizio del sabato sera! Scopri la community su https://risthub.com",
            "media_files": ["media/week_01/w1_sab_risthub_story_01.png"]
        },

        # ==================== DOMENICA (Day 6) ====================
        {
            "id": "w1_dom_ristoturni_reel",
            "day_index": 6,
            "day_name": "Domenica",
            "time": "16:30",
            "brand": "ristoturni",
            "format": "reel",
            "title": "Reel Domenica: Prepara i turni di domani in 5 minuti",
            "photo_asset": "photo_bar.webp",
            "scenes": [
                {
                    "badge": "DOMENICA POMERIGGIO",
                    "headline": "Devi ancora preparare i turni\nper domani mattina?",
                    "subtext": "Basta tabelle illeggibili e calcoli delle ore a mente."
                },
                {
                    "badge": "CALENDARIO SETTIMANALE",
                    "headline": "Pianifica Sala, Cucina,\nBar e Pizzeria in un clic",
                    "subtext": "Assegna Pranzo, Cena o riposo con vista chiara per tutti."
                },
                {
                    "badge": "COMPENSI STIMATI",
                    "headline": "Controlla ore e compenso\nlordo stimato in tempo reale",
                    "subtext": "Aggiorna i cambi dell'ultimo minuto in pochi secondi."
                },
                {
                    "badge": "PROVA GRATUITA 14 GIORNI",
                    "headline": "Inizia ora senza\ncarta di credito.",
                    "subtext": "Vai su app.risthub.com · Link in bio"
                }
            ],
            "caption_ig": "È domenica pomeriggio e devi ancora incastrare i turni della nuova settimana? 🗓️⚡\n\nFai un test oggi stesso con RistoTurni: imposti la squadra di sala, cucina, bar o pizzeria in pochi minuti, gestisci eventuali cambi al volo e hai sempre sotto controllo ore e compensi stimati.\n\n✅ 14 giorni gratis (nessuna carta richiesta)\n✅ Gratis anche dopo fino a 3 dipendenti col piano Demo\n\n🔗 Clicca il link in bio → app.risthub.com\n\n#RistoTurni #TurniSettimanali #GestioneBar #GestionePizzeria #GestioneRistorante #DomenicaAlRistorante #RistHub #OrganizzazioneLavoro",
            "caption_fb": "Devi preparare i turni della nuova settimana? Fallo in 5 minuti senza fogli sparsi e con il calcolo automatico dei compensi stimati. 🗓️⚡\n\nProva RistoTurni gratis per 14 giorni (nessuna carta richiesta):\n👉 https://app.risthub.com",
            "media_files": ["media/week_01/w1_dom_ristoturni_reel.mp4"]
        },
        {
            "id": "w1_dom_ristoinfluencer_reel",
            "day_index": 6,
            "day_name": "Domenica",
            "time": "19:00",
            "brand": "ristoinfluencer",
            "format": "reel",
            "title": "Reel: Cosa mostrare a un ristoratore per farti dire di sì",
            "photo_asset": "photo_creator.webp",
            "scenes": [
                {
                    "badge": "RISTOINFLUENCER",
                    "headline": "Vuoi collaborare coi locali\ndel tuo quartiere?",
                    "subtext": "Non servono grandi numeri: serve una proposta concreta."
                },
                {
                    "badge": "LO SMARTPHONE BASTA",
                    "headline": "Prepara 3 esempi reali:\nFoto, Storie e un Reel",
                    "subtext": "Mostra al titolare come sai valorizzare piatti e atmosfera."
                },
                {
                    "badge": "METODO IN 8 CAPITOLI",
                    "headline": "Dal primo contatto WhatsApp\nal report di fine mese",
                    "subtext": "Con 22 schede operative, 30 idee pronte e 6 modelli grafici."
                },
                {
                    "badge": "EDIZIONE START · 27 €",
                    "headline": "Trasforma la tua passione\nin 30 giorni.",
                    "subtext": "Vai su ristoinfluencer.risthub.com · Link in bio"
                }
            ],
            "caption_ig": "Vuoi proporre una collaborazione al tuo locale di fiducia ma temi di non avere abbastanza follower? 📸🍽️\n\nAi ristoratori di quartiere interessano clienti reali della zona, non numeri vuoti. Presentarti con 3 contenuti d'esempio ben girati col tuo smartphone e un piano chiaro fa tutta la differenza.\n\nNel percorso «Ristoinfluencer · Edizione Start» trovi il manuale passo-passo + 5 bonus operativi a 27 € (pagamento unico).\n\n🔗 Scopri il programma completo dal link in bio!\n\n#Ristoinfluencer #FoodReelItalia #ContentCreatorFood #LocaliItaliani #PizzerieDiQuartiere #LavorareConISocial #RistHub",
            "caption_fb": "Cosa convince davvero il titolare di un locale a collaborare con te? Tre esempi concreti girati con lo smartphone e una proposta ordinata. 📸🍽️\n\nScopri il manuale «Ristoinfluencer · Edizione Start» + i 5 bonus inclusi (27 € pagamento unico):\n👉 https://ristoinfluencer.risthub.com",
            "media_files": ["media/week_01/w1_dom_ristoinfluencer_reel.mp4"]
        },
        {
            "id": "w1_dom_risthub_story",
            "day_index": 6,
            "day_name": "Domenica",
            "time": "20:30",
            "brand": "risthub",
            "format": "story",
            "title": "Storia: Pronti per una nuova settimana insieme",
            "photo_asset": "risthub_hero.png",
            "slides": [
                {
                    "badge": "NUOVA SETTIMANA IN ARRIVO 🚀",
                    "headline": "Prepara al meglio la settimana del tuo locale!",
                    "subheadline": "• Turni pronti su app.risthub.com\n• Post pronti con risthubacademy.com\n• Nuovi contatti su risthub.com",
                    "cta": "ESPLORA RISTHUB → risthub.com"
                }
            ],
            "caption_ig": "Tutto pronto per ripartire alla grande domani!",
            "caption_fb": "Prepara la nuova settimana con gli strumenti di https://risthub.com",
            "media_files": ["media/week_01/w1_dom_risthub_story_01.png"]
        },
        {
            "id": "w1_dom_academy_story",
            "day_index": 6,
            "day_name": "Domenica",
            "time": "21:00",
            "brand": "academy",
            "format": "story",
            "title": "Storia: Pianifica i post della settimana in 15 minuti",
            "photo_asset": "photo_academy.webp",
            "slides": [
                {
                    "badge": "PIANO SETTIMANALE ✍️",
                    "headline": "Ancora zero idee per i post della prossima settimana?",
                    "subheadline": "Apri il Toolkit AI, scegli la traccia del martedì o del piatto del giorno e prepara le bozze in 15 minuti.",
                    "cta": "SCARICA IL BUNDLE (29 €) → risthubacademy.com"
                }
            ],
            "caption_ig": "Prepara i post della settimana con una traccia pronta!",
            "caption_fb": "Scopri il Toolkit AI su https://risthubacademy.com",
            "media_files": ["media/week_01/w1_dom_academy_story_01.png"]
        },
        {
            "id": "w1_dom_ristoturni_story",
            "day_index": 6,
            "day_name": "Domenica",
            "time": "17:30",
            "brand": "ristoturni",
            "format": "story",
            "title": "Storia: Tabella turni pronta per lunedì?",
            "photo_asset": "ristoturni_sala.webp",
            "slides": [
                {
                    "badge": "CHECK DOMENICALE ✅",
                    "headline": "Tabella turni di domani già inviata alla squadra?",
                    "subheadline": "Con RistoTurni organizzi Sala e Cucina da telefono o PC in pochi tocchi.",
                    "cta": "PROVA 14 GG GRATIS → app.risthub.com"
                }
            ],
            "caption_ig": "Inizia la settimana senza imprevisti!",
            "caption_fb": "Organizza i turni gratis per 14 giorni su https://app.risthub.com",
            "media_files": ["media/week_01/w1_dom_ristoturni_story_01.png"]
        },
        {
            "id": "w1_dom_ristoinfluencer_story",
            "day_index": 6,
            "day_name": "Domenica",
            "time": "20:00",
            "brand": "ristoinfluencer",
            "format": "story",
            "title": "Storia: 30 giorni di idee già pronte",
            "photo_asset": "photo_creator.webp",
            "slides": [
                {
                    "badge": "ZERO BLOCCO CREATIVO 💡",
                    "headline": "30 giorni di idee già pronte con formato e didascalia",
                    "subheadline": "Uno dei 5 bonus inclusi nell'Edizione Start per sapere sempre cosa filmare o fotografare nel locale.",
                    "cta": "VAI AL PERCORSO → ristoinfluencer.risthub.com"
                }
            ],
            "caption_ig": "30 idee pronte all'uso incluse nei bonus!",
            "caption_fb": "Scopri il manuale e i 5 bonus su https://ristoinfluencer.risthub.com",
            "media_files": ["media/week_01/w1_dom_ristoinfluencer_story_01.png"]
        }
    ]
}

out_path = Path("/home/user/risthub-social-engine/calendar/week_01.json")
out_path.write_text(json.dumps(calendar_data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Saved {len(calendar_data['items'])} items to {out_path}")
for b in calendar_data["brands"]:
    items_b = [i for i in calendar_data["items"] if i["brand"] == b]
    formats = {}
    for x in items_b:
        formats[x["format"]] = formats.get(x["format"], 0) + 1
    print(f"  {b}: {len(items_b)} total -> {formats}")
