from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import json, os, random, string, datetime

BOT_TOKEN = os.getenv("8241138979:AAGq84TCnFjbgOktNAcbHJIyjOeKleSVJYQ")
OWNER_ID = int(os.getenv("6198703244"))
DB_FILE = "db.json"

def load_db():
    if not os.path.exists(DB_FILE):
        return {"users": {}, "codes": {}, "admins": []}
    return json.load(open(DB_FILE))

def save_db(db):
    json.dump(db, open(DB_FILE,"w"), indent=2)

def gen_code(role):
    mid = ''.join(random.choices(string.ascii_uppercase+string.digits, k=14))
    return f"MINATO-{mid}-{role.upper()}"

async def gen_code_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID: return
    try:
        role = context.args[0].lower()
        credit = int(context.args[1])
        days = int(context.args[2].replace("days",""))
        assert role in ("premium","admin","owner")
    except:
        await update.message.reply_text("Use: /gen_code ROLE CREDIT DAYS")
        return

    db = load_db()
    code = gen_code(role)
    db["codes"][code] = {
        "role": role,
        "credit": credit,
        "until": (datetime.datetime.utcnow()+datetime.timedelta(days=days)).isoformat()
    }
    save_db(db)
    await update.message.reply_text(f"Code: {code}")

async def add_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID: return
    uid = context.args[0]
    db = load_db()
    if uid not in db["admins"]:
        db["admins"].append(uid)
        save_db(db)
    await update.message.reply_text("Admin added")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("gen_code", gen_code_cmd))
app.add_handler(CommandHandler("add_admin", add_admin))
app.run_polling()
