import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, CopyTextButton
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

TOKEN = os.getenv("TOKEN")
OWNER_ID = 9012334669
KODE_SATU = "CGATOR-QHE6wWQy"
REF_SATU = "ref_QHE6wWQy"
PW_OWNER = "CESUS IS RAGEBAIT"
CHANNEL_1 = "@Bokep_kere"
CHANNEL_2 = "@PEMERSATU_BANGSA_277282"
LINK_CHANNEL_1 = "https://t.me/Bokep_kere"
LINK_CHANNEL_2 = "https://t.me/PEMERSATU_BANGSA_277282"
LINK_ZAKA = "https://t.me/zakadeep_bot"
PESAN_KUNCI = "MASIH TERKUNCI!"
CHANNELS = [LINK_CHANNEL_1, LINK_CHANNEL_2]
LINKS = []
videos = {}
VERIFIED = set()
GUEST_MODE = set()

async def cek_join(bot, user_id):
    for ch in [CHANNEL_1, CHANNEL_2]:
        try:
            m = await bot.get_chat_member(ch, user_id)
            if m.status in ["left", "kicked"]:
                return False
        except:
            return False
    return True

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id == OWNER_ID and user_id not in GUEST_MODE:
        await update.message.reply_text("👑 OWNER BYPASS!\n\nMENU EDIT OWNER:\n/list - Liat video\n/addlink - Tambah link\n/edittxt - Edit tulisan kunci\n/editch - Edit link channel\n/editzaka - Edit link Zaka\n/editcode - Edit kode\n/editpw - Edit password\n/cekid - Liat ID\n/test2 - Coba mode tamu")
        return
    if user_id in VERIFIED:
        await update.message.reply_text("✅ Lu udah verifikasi! Ketik /list")
        return
    kb = [
        [InlineKeyboardButton("1. Join Channel 1", url=LINK_CHANNEL_1)],
        [InlineKeyboardButton("2. Join Channel 2", url=LINK_CHANNEL_2)],
        [InlineKeyboardButton("3. 📋 Salin Kode Otomatis", copy_text=CopyTextButton(text=KODE_SATU))],
        [InlineKeyboardButton("4. Buka Bot Zaka", url=f"{LINK_ZAKA}?start={REF_SATU}")],
        [InlineKeyboardButton("✅ Udah di Zaka, Buka Kunci", callback_data="udah_zaka")],
    ]
    await update.message.reply_text(f"🔒 {PESAN_KUNCI}\n\n1. Join 2 channel\n2. Pencet Buka Bot Zaka\n3. Salin kode dari Zaka, balik ke sini, paste di sini!\n\nKODE: {KODE_SATU}", reply_markup=InlineKeyboardMarkup(kb))

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    user_id = update.effective_user.id
    if "waiting" in context.user_data:
        mode = context.user_data.pop("waiting")
        if mode == "edittxt":
            globals()["PESAN_KUNCI"] = text
        elif mode == "editch":
            a, b = text.split("|")
            globals()["LINK_CHANNEL_1"] = a.strip()
            globals()["LINK_CHANNEL_2"] = b.strip()
            globals()["CHANNELS"] = [a.strip(), b.strip()]
        elif mode == "editzaka":
            globals()["LINK_ZAKA"] = text
        elif mode == "editcode":
            globals()["KODE_SATU"] = text
        elif mode == "editpw":
            globals()["PW_OWNER"] = text
        await update.message.reply_text(f"✅ Berhasil di-edit! Yang baru: {text}")
        return
    if text == PW_OWNER:
        VERIFIED.add(user_id)
        await update.message.reply_text("✅ OWNER BENER! KUNCI KEBUKA!\n\nMENU EDIT OWNER:\n/list - Liat video\n/addlink - Tambah link\n/edittxt - Edit tulisan kunci\n/editch - Edit link channel\n/editzaka - Edit link Zaka\n/editcode - Edit kode\n/editpw - Edit password\n/cekid - Liat ID\n/test2 - Coba mode tamu")
        return
    if text == KODE_SATU:
        VERIFIED.add(user_id)
        await update.message.reply_text("✅ KODE BENER! KUNCI KEBUKA! Ketik /list")
        return
    await update.message.reply_text(f"❌ Kode salah! Kode yang bener cuma 1: {KODE_SATU}")

async def cek_join_cb(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    try:
        await q.answer()
    except:
        pass
    uid = q.from_user.id
    if q.data == "udah_zaka":
        VERIFIED.add(uid)
        await q.message.reply_text("✅ KODE BENER! KUNCI KEBUKA! Ketik /list")
        return
    if q.data == "cek_join":
        if await cek_join(context.bot, uid):
            await q.edit_message_text("✅ Udah join semua! Ketik /list")
        else:
            await q.edit_message_text("❌ Belum join semua bre! Join dulu 2-2nya!")

async def add_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    if uid != OWNER_ID or uid in GUEST_MODE:
        await update.message.reply_text("❌ Lu bukan owner!")
        return
    if update.message.reply_to_message and update.message.reply_to_message.video:
        judul = " ".join(context.args) or "Video Baru"
        videos[judul] = update.message.reply_to_message.video.file_id
        await update.message.reply_text(f"✅ Video '{judul}' ditambah!")
    else:
        await update.message.reply_text("Reply ke video, baru /add Judul")

async def list_vid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not videos:
        await update.message.reply_text("Belum ada video bre!")
        return
    await update.message.reply_text("📋 LIST VIDEO:\n" + "\n".join([f"- {k}" for k in videos]))

async def hapus_vid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    if uid != OWNER_ID or uid in GUEST_MODE:
        await update.message.reply_text("❌ Lu bukan owner!")
        return
    judul = " ".join(context.args)
    if judul in videos:
        del videos[judul]
        await update.message.reply_text(f"🗑️ '{judul}' dihapus!")
    else:
        await update.message.reply_text("Judul gak ketemu!")

async def test2_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    if uid in GUEST_MODE:
        GUEST_MODE.remove(uid)
        await update.message.reply_text("🔙 Balik jadi OWNER!")
    else:
        GUEST_MODE.add(uid)
        VERIFIED.discard(uid)
        await update.message.reply_text("👤 MODE TAMU AKTIF!\nKetik /start, rasain jadi tamu!\nKetik /test2 lagi buat balik.")

async def edit_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id != OWNER_ID:
        await update.message.reply_text("Owner doang bre!")
        return
    cmd = update.message.text.split()[0]
    mapping = {"/edittxt": "edittxt", "/editch": "editch", "/editzaka": "editzaka", "/editcode": "editcode", "/editpw": "editpw"}
    context.user_data["waiting"] = mapping[cmd]
    pesan = {"edittxt": "Kirim tulisan kunci yang baru:", "editch": "Kirim link Channel baru, format:\nlink1 | link2", "editzaka": "Kirim link Zaka baru:", "editcode": "Kirim kode paste baru:", "editpw": "Kirim password owner baru:"}
    await update.message.reply_text(pesan[mapping[cmd]])

async def addch(update: Update, context: ContextTypes.DEFAULT_TYPE):
    link = update.message.text.replace("/addch", "").strip()
    if not link:
        await update.message.reply_text("Cara pake: /addch https://t.me/channelbaru")
        return
    CHANNELS.append(link)
    await update.message.reply_text(f"✅ Channel ke-{len(CHANNELS)} ditambah!\n{link}")

async def addlink(update: Update, context: ContextTypes.DEFAULT_TYPE):
    isi = update.message.text.replace("/addlink", "").strip()
    if "|" not in isi:
        await update.message.reply_text("Cara pake: /addlink Judul | https://linknya")
        return
    judul, link = isi.split("|")
    LINKS.append((judul.strip(), link.strip()))
    await update.message.reply_text(f"✅ Link ditambah! {judul.strip()}")

async def cekid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    token_potong = TOKEN[:10] + "..." + TOKEN[-5:] if TOKEN else "KOSONG"
    await update.message.reply_text(f"🆔 INFO ID:\n\nID Lu: {update.effective_user.id}\nOWNER ID: {OWNER_ID}\nBot ID: {OWNER_ID}\nToken: {token_potong}\nTotal Channel: {len(CHANNELS)}\nTotal Link: {len(LINKS)}")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("add", add_video))
app.add_handler(CommandHandler("list", list_vid))
app.add_handler(CommandHandler("hapus", hapus_vid))
app.add_handler(CommandHandler("test2", test2_cmd))
app.add_handler(CommandHandler("edittxt", edit_cmd))
app.add_handler(CommandHandler("editch", edit_cmd))
app.add_handler(CommandHandler("editzaka", edit_cmd))
app.add_handler(CommandHandler("editcode", edit_cmd))
app.add_handler(CommandHandler("editpw", edit_cmd))
app.add_handler(CommandHandler("addch", addch))
app.add_handler(CommandHandler("addlink", addlink))
app.add_handler(CommandHandler("cekid", cekid))
app.add_handler(CallbackQueryHandler(cek_join_cb))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
print("BOT LINK MODE ANTI BYPASS + ANTI BOT + PAKSA JOIN NYALA!")
app.run_polling()