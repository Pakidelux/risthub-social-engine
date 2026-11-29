#!/usr/bin/env python3
"""
RistHub Social Engine — Pubblicatore Ufficiale Meta Graph API (v21.0) per 4 coppie di Pagine FB + IG.
Supporta:
  • Post Singolo Immagine (FB Page + IG Feed)
  • Carosello Multi-Slide (FB Multi-Photo Post + IG Carousel)
  • Video Reel .mp4 (FB Reels/Video + IG Reels con attesa automatica processing)
  • Storia 24h 9:16 (FB Page Photo Story + IG Story)
Costo API: 0,00 € (Meta Graph API ufficiale + GitHub Actions Free).
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CALENDAR = BASE_DIR / "calendar" / "week_01.json"
GRAPH_VERSION = "v21.0"
GRAPH_BASE = f"https://graph.facebook.com/{GRAPH_VERSION}"


def graph_request(method: str, endpoint: str, params: dict) -> dict:
    url = f"{GRAPH_BASE}/{endpoint.lstrip('/')}"
    encoded = urllib.parse.urlencode(params).encode("utf-8")
    if method.upper() == "GET":
        req = urllib.request.Request(f"{url}?{encoded.decode('utf-8')}", method="GET")
    else:
        req = urllib.request.Request(url, data=encoded, method=method.upper())
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="ignore")
        raise RuntimeError(f"Meta Graph API Error ({e.code}) su {endpoint}: {err_body}") from e


def notify_telegram(message: str):
    token = os.getenv("TELEGRAM_BOT_TOKEN", "")
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "")
    if not token or not chat_id:
        return
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = json.dumps({"chat_id": chat_id, "text": message}).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=20)
    except Exception as e:
        print(f"Avviso: impossibile inviare conferma Telegram: {e}")


def resolve_public_urls(media_files: list[str]) -> list[str]:
    """
    Costruisce gli URL pubblici temporanei/statici richiesti dalle API di Instagram/Facebook per prelevare foto e video.
    Su GitHub pubblico usa gratuitamente https://raw.githubusercontent.com/<user>/<repo>/main/<path>.
    """
    base_url = os.getenv("PUBLIC_MEDIA_BASE_URL", "").rstrip("/")
    if not base_url:
        repo = os.getenv("GITHUB_REPOSITORY", "tuo-utente/risthub-social-engine")
        branch = os.getenv("GITHUB_REF_NAME", "main")
        base_url = f"https://raw.githubusercontent.com/{repo}/{branch}"
    return [f"{base_url}/{rel.lstrip('/')}" for rel in media_files]


def get_brand_credentials(brand_key: str) -> dict:
    """
    Legge i Secret GitHub dedicati a ciascuna delle 4 coppie di pagine:
      - RISTHUB:        FB_PAGE_ID_RISTHUB,        IG_USER_ID_RISTHUB,        META_PAGE_TOKEN_RISTHUB
      - ACADEMY:        FB_PAGE_ID_ACADEMY,        IG_USER_ID_ACADEMY,        META_PAGE_TOKEN_ACADEMY
      - RISTOTURNI:     FB_PAGE_ID_RISTOTURNI,     IG_USER_ID_RISTOTURNI,     META_PAGE_TOKEN_RISTOTURNI
      - RISTOINFLUENCER:FB_PAGE_ID_RISTOINFLUENCER,IG_USER_ID_RISTOINFLUENCER,META_PAGE_TOKEN_RISTOINFLUENCER
    """
    suffix = brand_key.upper()
    return {
        "fb_page_id": os.getenv(f"FB_PAGE_ID_{suffix}", ""),
        "ig_user_id": os.getenv(f"IG_USER_ID_{suffix}", ""),
        "page_token": os.getenv(f"META_PAGE_TOKEN_{suffix}", ""),
    }


def wait_ig_container_ready(creation_id: str, page_token: str, max_wait_sec: int = 180):
    """Attende che Instagram finisca di elaborare l'immagine o il video Reel prima di chiamare media_publish."""
    elapsed = 0
    while elapsed < max_wait_sec:
        status_res = graph_request(
            "GET",
            creation_id,
            {"fields": "status_code,status", "access_token": page_token},
        )
        code = status_res.get("status_code", "FINISHED")
        if code == "FINISHED":
            return
        if code in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Elaborazione media Instagram fallita: {status_res}")
        time.sleep(6)
        elapsed += 6
    raise TimeoutError(f"Timeout elaborazione container Instagram {creation_id}")


# ==================== PUBBLICAZIONE INSTAGRAM ====================

def publish_instagram(item: dict, creds: dict, media_urls: list[str]) -> str:
    ig_id = creds["ig_user_id"]
    token = creds["page_token"]
    fmt = item["format"]
    caption = item["caption_ig"]

    if fmt == "post":
        c = graph_request("POST", f"{ig_id}/media", {"image_url": media_urls[0], "caption": caption, "access_token": token})
        wait_ig_container_ready(c["id"], token)
        pub = graph_request("POST", f"{ig_id}/media_publish", {"creation_id": c["id"], "access_token": token})
        return pub["id"]

    if fmt == "carousel":
        child_ids = []
        for u in media_urls:
            ch = graph_request(
                "POST",
                f"{ig_id}/media",
                {"image_url": u, "is_carousel_item": "true", "access_token": token},
            )
            wait_ig_container_ready(ch["id"], token)
            child_ids.append(ch["id"])
        parent = graph_request(
            "POST",
            f"{ig_id}/media",
            {
                "media_type": "CAROUSEL",
                "children": ",".join(child_ids),
                "caption": caption,
                "access_token": token,
            },
        )
        wait_ig_container_ready(parent["id"], token)
        pub = graph_request("POST", f"{ig_id}/media_publish", {"creation_id": parent["id"], "access_token": token})
        return pub["id"]

    if fmt == "reel":
        c = graph_request(
            "POST",
            f"{ig_id}/media",
            {
                "media_type": "REELS",
                "video_url": media_urls[0],
                "caption": caption,
                "share_to_feed": "true",
                "access_token": token,
            },
        )
        wait_ig_container_ready(c["id"], token, max_wait_sec=240)
        pub = graph_request("POST", f"{ig_id}/media_publish", {"creation_id": c["id"], "access_token": token})
        return pub["id"]

    if fmt == "story":
        params = {"media_type": "STORIES", "access_token": token}
        if media_urls[0].lower().endswith(".mp4"):
            params["video_url"] = media_urls[0]
        else:
            params["image_url"] = media_urls[0]
        c = graph_request("POST", f"{ig_id}/media", params)
        wait_ig_container_ready(c["id"], token)
        pub = graph_request("POST", f"{ig_id}/media_publish", {"creation_id": c["id"], "access_token": token})
        return pub["id"]

    raise ValueError(f"Formato non riconosciuto: {fmt}")


# ==================== PUBBLICAZIONE FACEBOOK PAGE ====================

def publish_facebook(item: dict, creds: dict, media_urls: list[str]) -> str:
    fb_id = creds["fb_page_id"]
    token = creds["page_token"]
    fmt = item["format"]
    caption = item["caption_fb"]

    if fmt == "post":
        res = graph_request(
            "POST",
            f"{fb_id}/photos",
            {"url": media_urls[0], "message": caption, "access_token": token},
        )
        return res.get("post_id") or res.get("id")

    if fmt == "carousel":
        # Carica le foto come non pubblicate e crea un unico post multi-immagine
        photo_ids = []
        for u in media_urls:
            up = graph_request(
                "POST",
                f"{fb_id}/photos",
                {"url": u, "published": "false", "access_token": token},
            )
            photo_ids.append(up["id"])
        feed_params = {"message": caption, "access_token": token}
        for idx, pid in enumerate(photo_ids):
            feed_params[f"attached_media[{idx}]"] = json.dumps({"media_fbid": pid})
        res = graph_request("POST", f"{fb_id}/feed", feed_params)
        return res["id"]

    if fmt == "reel":
        res = graph_request(
            "POST",
            f"{fb_id}/videos",
            {"file_url": media_urls[0], "description": caption, "access_token": token},
        )
        return res["id"]

    if fmt == "story":
        up = graph_request(
            "POST",
            f"{fb_id}/photos",
            {"url": media_urls[0], "published": "false", "access_token": token},
        )
        res = graph_request(
            "POST",
            f"{fb_id}/photo_stories",
            {"photo_id": up["id"], "access_token": token},
        )
        return res.get("post_id") or res.get("id", "ok")

    raise ValueError(f"Formato non riconosciuto: {fmt}")


def main():
    parser = argparse.ArgumentParser(description="Pubblica un contenuto approvato su Facebook e/o Instagram.")
    parser.add_argument("--item-id", required=True, help="ID del contenuto nel calendario JSON")
    parser.add_argument("--target", choices=["both", "ig", "fb"], default="both", help="Canali di destinazione")
    parser.add_argument("--calendar", default=os.getenv("CALENDAR_FILE", str(DEFAULT_CALENDAR)))
    parser.add_argument("--dry-run", action="store_true", help="Verifica URL e parametri senza pubblicare realmente")
    args = parser.parse_args()

    cal_data = json.loads(Path(args.calendar).read_text(encoding="utf-8"))
    matches = [i for i in cal_data["items"] if i["id"] == args.item_id]
    if not matches:
        raise SystemExit(f"ERRORE: item_id '{args.item_id}' non trovato in {args.calendar}")

    item = matches[0]
    brand_key = item["brand"]
    brand_cfg = cal_data["brands"][brand_key]
    creds = get_brand_credentials(brand_key)
    media_urls = resolve_public_urls(item["media_files"])

    if args.dry_run:
        print(f"[DRY-RUN] Pronto a pubblicare '{item['id']}' per {brand_cfg['name']} su target='{args.target}'")
        print(f"          Formato: {item['format']} | URL Media risolti: {media_urls}")
        print(f"          Secret attesi: FB_PAGE_ID_{brand_key.upper()}, IG_USER_ID_{brand_key.upper()}, META_PAGE_TOKEN_{brand_key.upper()}")
        return

    results = []
    errors = []

    if args.target in ("both", "fb"):
        if not creds["fb_page_id"] or not creds["page_token"]:
            errors.append(f"Mancano FB_PAGE_ID_{brand_key.upper()} o META_PAGE_TOKEN_{brand_key.upper()}")
        else:
            try:
                fb_post_id = publish_facebook(item, creds, media_urls)
                results.append(f"📘 Facebook OK (ID: {fb_post_id})")
            except Exception as exc:
                errors.append(f"📘 Errore Facebook: {exc}")

    if args.target in ("both", "ig"):
        if not creds["ig_user_id"] or not creds["page_token"]:
            errors.append(f"Mancano IG_USER_ID_{brand_key.upper()} o META_PAGE_TOKEN_{brand_key.upper()}")
        else:
            try:
                ig_post_id = publish_instagram(item, creds, media_urls)
                results.append(f"📸 Instagram OK (ID: {ig_post_id})")
            except Exception as exc:
                errors.append(f"📸 Errore Instagram: {exc}")

    report_lines = [f"📣 Esito pubblicazione — {brand_cfg['name']}", f"Contenuto: {item['title']} ({item['format'].upper()})", ""]
    report_lines.extend(results)
    report_lines.extend(errors)
    final_msg = "\n".join(report_lines)
    print(final_msg)
    notify_telegram(final_msg)

    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
