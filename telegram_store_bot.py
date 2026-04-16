import asyncio
import logging
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.constants import ParseMode
from telegram.ext import Application, ChatMemberHandler, CommandHandler, ContextTypes, MessageHandler, filters

# =====================================
# إعدادات البوت
# =====================================
TOKEN = "7294381808:AAEqynpYsYJ2iAJtwd9sDHRNj4OHtzMq_oI"
STORE_NAME_AR = "الغلابة STORE"
STORE_NAME_EN = "El Ghalaba Store"
OWNER_USERNAME = "@Yasserahmed_sultan"
CHANNEL_USERNAME = "@ghalaba_store"
GROUP_LINK = "https://t.me/+tgK-ik5-2aM2MjRk"
STORE_IMAGE = ""
IGNORE_BOTS = True

# =====================================
# اللوجات
# =====================================
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# =====================================
# بيانات ثابتة
# =====================================
DUAS = [
    "اللهم اجعلها بداية خير وبركة 🤍",
    "اللهم ارزقنا وإياكم الخير والتوفيق 🌷",
    "اللهم صلي وسلم وبارك علي سيدنا محمد 🤲",
]

RULES_TEXT = (
    "⚠️ <b>قوانين الجروب:</b>\n"
    "• الجروب للعرض والطلب فقط.\n"
    "• الهزار ممنوع.\n"
    "• يمنع الخاص لأي عضو بدون إذن.\n"
    "• الاحترام واجب."
)

# =====================================
# وظائف مساعدة
# =====================================
def get_dua():
    return random.choice(DUAS)

def tg_url(username):
    return f"https://t.me/{username.replace('@','')}"

def mention_html(user):
    return f'<a href="tg://user?id={user.id}">{user.full_name}</a>'

def user_info(user):
    return f"{mention_html(user)}\nID: <code>{user.id}</code>"

def welcome_text(user):
    return f"""
<b>✨ أهلاً بيك في {STORE_NAME_AR}</b>

{user_info(user)}

🤍 نورتنا ❤️

🕊️ {get_dua()}

{RULES_TEXT}
"""

def build_buttons():
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("📢 القناة", url=tg_url(CHANNEL_USERNAME)),
            InlineKeyboardButton("👑 المالك", url=tg_url(OWNER_USERNAME)),
        ],
        [
            InlineKeyboardButton("💬 الجروب", url=GROUP_LINK)
        ]
    ])

# =====================================
# أوامر
# =====================================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 أهلاً بيك في بوت الغلابة")

async def testwelcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        welcome_text(update.effective_user),
        parse_mode=ParseMode.HTML,
        reply_markup=build_buttons()
    )

async def dua(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(get_dua())

# =====================================
# رد تلقائي
# =====================================
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if "بوت" in update.message.text.lower():
        await update.message.reply_text("😏 ما تهزرش معايا يا سطا")

# =====================================
# دخول أعضاء
# =====================================
async def handle_member(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cm = update.chat_member
    user = cm.new_chat_member.user

    if IGNORE_BOTS and user.is_bot:
        return

    if cm.new_chat_member.status == "member":
        await context.bot.send_message(
            chat_id=cm.chat.id,
            text=welcome_text(user),
            parse_mode=ParseMode.HTML,
            reply_markup=build_buttons()
        )

# =====================================
# تشغيل
# =====================================
def main():
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("testwelcome", testwelcome))
    app.add_handler(CommandHandler("dua", dua))
    app.add_handler(ChatMemberHandler(handle_member, ChatMemberHandler.CHAT_MEMBER))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
