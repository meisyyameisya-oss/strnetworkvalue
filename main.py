OWNER_ID = 1807935444
OWNER_WALLET = 10000000000
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
users = {}
def is_owner(uid):
    return uid == OWNER_ID
def get_user(uid):
    if uid not in users:
        users[uid] = {"balance": OWNER_WALLET if is_owner(uid) else 0}
    if is_owner(uid):
        users[uid]["balance"] = OWNER_WALLET
    return users[uid]
def rp(n):
    return f"Rp {n:,}".replace(",", ".")
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    u = update.effective_user
    d = get_user(u.id)
    if is_owner(u.id):
        t = f"👑 SELAMAT DATANG OWNER\nLiu Rui Vin\nID: {u.id}\nSaldo: {rp(d['balance'])}"
        kb = [[InlineKeyboardButton("👑 Owner Panel", callback_data="owner")],[InlineKeyboardButton("👤 Client", callback_data="client")],[InlineKeyboardButton("💼 Worker", callback_data="worker")]]
    else:
        t = f"👋 STnetwork&Value\nSaldo: {rp(d['balance'])}"
        kb = [[InlineKeyboardButton("👤 Client", callback_data="client")],[InlineKeyboardButton("💼 Worker", callback_data="worker")]]
    await update.message.reply_text(t, reply_markup=InlineKeyboardMarkup(kb))
async def btn(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    d = get_user(q.from_user.id)
    if q.data == "owner":
        if not is_owner(q.from_user.id):
            await q.edit_message_text("❌ Bukan Owner!")
            return
        await q.edit_message_text(f"👑 OWNER PANEL\nSaldo: {rp(d['balance'])}\nPromo 10rb Bonus 5% | Promo 100rb Bonus 100%")
    elif q.data == "client":
        await q.edit_message_text(f"👤 CLIENT\nSaldo: {rp(d['balance'])}\nPromo: Depo 10rb Bonus 500 | Depo 100rb Bonus 100rb\nBayar: QRIS BCA DANA GOPAY SEABANK BINANCE BEP20")
    elif q.data == "worker":
        await q.edit_message_text(f"💼 WORKER\nSaldo: {rp(d['balance'])}\nWD wajib verif Email 10 menit")
def main():
    token = os.getenv("BOT_TOKEN")
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(btn))
    print("Bot jalan Owner 1807935444 Wallet 10M")
    app.run_polling()
if __name__ == "__main__":
    main()
