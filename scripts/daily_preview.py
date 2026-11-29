#!/usr/bin/env python3
"""
RistHub Social Engine — Invio Anteprima Giornaliera su Smartphone (Telegram Bot).
Eseguito gratis da GitHub Actions ogni mattina (a PC spento):
invia foto/carosello/video Reel + testo + pulsanti interattivi [✅ Pubblica FB+IG] [📸 Solo IG] [📘 Solo FB] [⏭️ Salta].
"""

import argparse
import datetime
import html
import json
import os
import sys
from pathlib import Path
from zoneinfo import ZoneInfo
import urllib.request
import urllib.parse

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CALENDAR = BASE_DIR / "calendar" / "week_01.json"

FORMAT_LABELS = {
    "post": "🖼️ POST SINGOLO (4:5)",
    "carousel": "📑 CAROSELLO MULTI-SLIDE",
    "reel": "🎬 VIDEO REEL (9:16)",
    "story": "📲 STORIA (24h)",
}


def tg_post_json(token: str, method: str, payload: dict) -> dict:
    url = f"https://api.telegram.org/bot{token}/{method}"
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def tg_upload_file(token: str, method: str, chat_id: str, field_name: str, file_path: Path, caption: str = "") -> dict:
    """Carica un file locale (PNG o MP4) direttamente su Telegram senza dipendenze esterne."""
    boundary = "----RistHubTelegramBoundary987654"
    body = bytearray()

    def add_field(name: str, value: str):
        body.extend(f"--{boundary}\r\n".encode())
        body.extend(f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode())
        body.extend(f"{value}\r\n".encode())

    add_field("chat_id", str(chat_id))
    if caption:
        add_field("caption", caption[:1024])

    mime = "video/mp4" if file_path.suffix.lower() == ".mp4" else "image/png"
    body.extend(f"--{boundary}\r\n".encode())
    body.extend(
        f'Content-Disposition: form-data; name="{field_name}"; filename="{file_path.name}"\r\n'
        f"Content-Type: {mime}\r\n\r\n".encode()
    )
    body.extend(file_path.read_bytes())
    body.extend(b"\r\n")
    body.extend(f"--{boundary}--\r\n".encode())

    url = f"https://api.telegram.org/bot{token}/{method}"
    req = urllib.request.Request(
        url,
        data=bytes(body),
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        return json.loads(resp.read().decode("utf-8"))


def send_item_preview(token: str, chat_id: str, item: dict, brand_cfg: dict, dry_run: bool = False):
    item_id = item["id"]
    fmt = item["format"]
    fmt_label = FORMAT_LABELS.get(fmt, fmt.upper())
    media_paths = [BASE_DIR / rel for rel in item["media_files"]]

    # Nota: callback_data Telegram max 64 byte -> usiamo formato compatto: p|<target>|<item_id>
    keyboard = {
        "inline_keyboard": [
            [{"text": "✅ Pubblica FB + IG", "callback_data": f"p|b|{item_id}"}],
            [
                {"text": "📸 Solo IG", "callback_data": f"p|i|{item_id}"},
                {"text": "📘 Solo FB", "callback_data": f"p|f|{item_id}"},
            ],
            [{"text": "⏭️ Salta questo contenuto", "callback_data": f"p|s|{item_id}"}],
        ]
    }

    summary_text = (
        f"📌 <b>{html.escape(brand_cfg['name'])}</b> ({html.escape(brand_cfg['handle'])})\n"
        f"🗓️ <b>{html.escape(item['day_name'])}</b> · Ore consigliate <b>{html.escape(item['time'])}</b>\n"
        f"🏷️ Formato: <b>{html.escape(fmt_label)}</b>\n"
        f"📝 <b>Titolo:</b> {html.escape(item['title'])}\n\n"
        f"━━━ <b>TESTO INSTAGRAM</b> ━━━\n"
        f"{html.escape(item['caption_ig'][:1400])}\n\n"
        f"━━━ <b>TESTO FACEBOOK</b> ━━━\n"
        f"{html.escape(item['caption_fb'][:900])}\n\n"
        f"👇 <b>Tocca un pulsante per pubblicare subito dallo smartphone:</b>"
    )

    if dry_run:
        print(f"[DRY-RUN] Invio anteprima su Telegram -> {item_id} ({brand_cfg['name']} | {fmt_label})")
        for mp in media_paths:
            exists_str = "OK" if mp.exists() else "MANCANTE!"
            print(f"          File media: {mp.relative_to(BASE_DIR)} [{exists_str}]")
        cb_len = len(f"p|b|{item_id}".encode("utf-8"))
        assert cb_len <= 64, f"callback_data supera 64 byte ({cb_len})!"
        return

    # 1. Invio media reale in chat (così vedi subito foto/slide/video sullo smartphone)
    if fmt == "reel" and media_paths[0].exists():
        tg_upload_file(token, "sendVideo", chat_id, "video", media_paths[0], caption=f"🎬 Anteprima Reel: {brand_cfg['name']}")
    elif fmt == "carousel":
        for idx, mp in enumerate(media_paths, start=1):
            if mp.exists():
                tg_upload_file(
                    token,
                    "sendPhoto",
                    chat_id,
                    "photo",
                    mp,
                    caption=f"📑 {brand_cfg['name']} — Slide {idx}/{len(media_paths)}",
                )
    elif media_paths and media_paths[0].exists():
        tg_upload_file(token, "sendPhoto", chat_id, "photo", media_paths[0], caption=f"🖼️ Anteprima: {brand_cfg['name']}")

    # 2. Invio scheda testo + pulsanti di approvazione 1-clic
    tg_post_json(
        token,
        "sendMessage",
        {
            "chat_id": chat_id,
            "text": summary_text,
            "parse_mode": "HTML",
            "reply_markup": keyboard,
        },
    )
    print(f"[INVIATO SU TELEGRAM] {item_id}")


def main():
    parser = argparse.ArgumentParser(description="Invia su Telegram le anteprime del giorno dal calendario JSON.")
    parser.add_argument("--calendar", default=os.getenv("CALENDAR_FILE", str(DEFAULT_CALENDAR)))
    parser.add_argument("--day", type=int, default=None, help="Indice giorno (0=Lun .. 6=Dom). Default: oggi (Europe/Rome)")
    parser.add_argument("--item-id", default=None, help="Invia solo uno specifico item_id")
    parser.add_argument("--dry-run", action="store_true", help="Simula l'invio senza chiamare Telegram")
    args = parser.parse_args()

    cal_data = json.loads(Path(args.calendar).read_text(encoding="utf-8"))
    brands = cal_data["brands"]
    items = cal_data["items"]

    if args.item_id:
        selected = [i for i in items if i["id"] == args.item_id]
    else:
        now_rome = datetime.datetime.now(ZoneInfo("Europe/Rome"))
        day_idx = args.day if args.day is not None else now_rome.weekday()
        selected = [i for i in items if i["day_index"] == day_idx]
        print(f"Giorno selezionato: {day_idx} ({selected[0]['day_name'] if selected else 'Nessun contenuto'}) — {len(selected)} contenuti trovati.")

    token = os.getenv("TELEGRAM_BOT_TOKEN", "")
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "")

    if not args.dry_run and (not token or not chat_id):
        print("ERRORE: Imposta TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID nei Secrets di GitHub.", file=sys.stderr)
        sys.exit(1)

    for item in selected:
        send_item_preview(token, chat_id, item, brands[item["brand"]], dry_run=args.dry_run)


if __name__ == "__main__":
    main()
