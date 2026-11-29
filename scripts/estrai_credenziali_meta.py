#!/usr/bin/env python3
"""
Script di supporto (eseguibile sul tuo PC o in locale):
Dato il tuo System User Token di Meta Business Suite, trova in automatico tutte le tue Pagine Facebook
e i rispettivi Account Instagram collegati, stampando i 12 valori pronti da copiare nei Secrets di GitHub!
"""

import json
import sys
import urllib.parse
import urllib.request


def main():
    print("=== ESTRAZIONE AUTOMATICA ID E TOKEN META (FB + IG) ===")
    user_token = input("Incolla qui il tuo System User Token generato su Meta Business: ").strip()
    if not user_token:
        sys.exit("Nessun token inserito.")

    params = urllib.parse.urlencode(
        {
            "fields": "id,name,access_token,instagram_business_account{id,username}",
            "limit": "50",
            "access_token": user_token,
        }
    )
    url = f"https://graph.facebook.com/v21.0/me/accounts?{params}"
    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        sys.exit(f"Errore chiamata Meta API: {e}")

    pages = data.get("data", [])
    if not pages:
        sys.exit("Nessuna pagina trovata! Verifica di aver assegnato le 4 Pagine al System User su business.facebook.com.")

    print(f"\nTrovate {len(pages)} pagine collegate:\n" + "=" * 60)
    for p in pages:
        ig = p.get("instagram_business_account") or {}
        print(f"PAGINA: {p.get('name')}")
        print(f"  FB_PAGE_ID      = {p.get('id')}")
        print(f"  IG_USER_ID      = {ig.get('id', 'NON COLLEGATO! Controlla che IG sia account Business/Creator')}")
        if ig.get("username"):
            print(f"  IG Username     = @{ig.get('username')}")
        print(f"  META_PAGE_TOKEN = {p.get('access_token')}")
        print("-" * 60)


if __name__ == "__main__":
    main()
