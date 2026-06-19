from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = "TON_TOKEN_ICI"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = """
Bienvenue !

Choisissez une option :

1 - Informations
2 - Horaires
3 - Contact

Envoyez simplement 1, 2 ou 3.
"""
    await update.message.reply_text(message)


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    choix = update.message.text.strip()

    if choix == "1":
        await update.message.reply_text(
            "Vous avez choisi : Informations"
        )

    elif choix == "2":
        await update.message.reply_text(
            "Vous avez choisi : Horaires\nLundi à Vendredi : 08h00 - 17h00"
        )

    elif choix == "3":
        await update.message.reply_text(
            "Vous avez choisi : Contact\nEmail : contact@example.com"
        )

    else:
        await update.message.reply_text(
            "Option invalide.\nVeuillez envoyer 1, 2 ou 3."
        )


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, menu))

print("Bot démarré...")
app.run_polling()