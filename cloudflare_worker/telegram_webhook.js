/**
 * RistHub Social Engine — Webhook Telegram 1-Clic su Cloudflare Workers (100% GRATUITO).
 * Piano Free Cloudflare: 100.000 richieste/giorno gratis, nessuna carta di credito richiesta.
 *
 * Variabili d'ambiente (Settings -> Variables and Secrets su Cloudflare):
 *   - TELEGRAM_BOT_TOKEN  : il token dato da @BotFather
 *   - TELEGRAM_CHAT_ID    : il tuo ID numerico Telegram (sicurezza: solo il tuo telefono può approvare!)
 *   - GITHUB_PAT          : Fine-grained Personal Access Token GitHub (permesso Actions: Read & Write)
 *   - GITHUB_REPO         : es. "tuo-username/risthub-social-engine"
 */

export default {
  async fetch(request, env) {
    if (request.method !== "POST") {
      return new Response("RistHub Telegram Webhook attivo (OK)", { status: 200 });
    }

    const update = await request.json();
    const cb = update.callback_query;
    if (!cb || !cb.data) {
      return new Response("OK", { status: 200 });
    }

    // Controllo di sicurezza: accetta clic SOLO dal tuo smartphone autorizzato
    const callerChatId = String(cb.message?.chat?.id || "");
    if (callerChatId !== String(env.TELEGRAM_CHAT_ID)) {
      await answerCallback(env.TELEGRAM_BOT_TOKEN, cb.id, "⛔ Utente non autorizzato.");
      return new Response("Forbidden", { status: 403 });
    }

    // Formato callback_data: p|<b/i/f/s>|<item_id>
    const parts = cb.data.split("|");
    if (parts[0] !== "p" || parts.length < 3) {
      return new Response("OK", { status: 200 });
    }

    const mode = parts[1]; // b=both, i=ig, f=fb, s=skip
    const itemId = parts[2];

    if (mode === "s") {
      await answerCallback(env.TELEGRAM_BOT_TOKEN, cb.id, "⏭️ Contenuto saltato!");
      await editReplyMarkup(env.TELEGRAM_BOT_TOKEN, callerChatId, cb.message.message_id, "⏭️ Contenuto saltato dall'utente");
      return new Response("OK", { status: 200 });
    }

    const targetMap = { b: "both", i: "ig", f: "fb" };
    const target = targetMap[mode] || "both";
    const labelMap = { both: "Facebook + Instagram", ig: "Solo Instagram", fb: "Solo Facebook" };

    // Avvia il workflow GitHub Actions publish_approved.yml a PC spento
    const ghUrl = `https://api.github.com/repos/${env.GITHUB_REPO}/actions/workflows/publish_approved.yml/dispatches`;
    const ghResp = await fetch(ghUrl, {
      method: "POST",
      headers: {
        Authorization: `Bearer ${env.GITHUB_PAT}`,
        Accept: "application/vnd.github+json",
        "User-Agent": "RistHub-Social-Engine",
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        ref: "main",
        inputs: {
          item_id: itemId,
          target: target,
        },
      }),
    });

    if (ghResp.ok) {
      await answerCallback(env.TELEGRAM_BOT_TOKEN, cb.id, `🚀 Invio avviato su ${labelMap[target]}!`);
      await editReplyMarkup(
        env.TELEGRAM_BOT_TOKEN,
        callerChatId,
        cb.message.message_id,
        `⏳ In pubblicazione su ${labelMap[target]}...`
      );
    } else {
      const errTxt = await ghResp.text();
      await answerCallback(env.TELEGRAM_BOT_TOKEN, cb.id, `❌ Errore GitHub (${ghResp.status})`);
      console.error("GitHub Dispatch Error:", errTxt);
    }

    return new Response("OK", { status: 200 });
  },
};

async function answerCallback(botToken, callbackQueryId, text) {
  await fetch(`https://api.telegram.org/bot${botToken}/answerCallbackQuery`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ callback_query_id: callbackQueryId, text, show_alert: false }),
  });
}

async function editReplyMarkup(botToken, chatId, messageId, statusLabel) {
  await fetch(`https://api.telegram.org/bot${botToken}/editMessageReplyMarkup`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      chat_id: chatId,
      message_id: messageId,
      reply_markup: {
        inline_keyboard: [[{ text: statusLabel, callback_data: "noop" }]],
      },
    }),
  });
}
