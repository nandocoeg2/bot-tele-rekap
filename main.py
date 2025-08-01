# main.py
import logging
from telegram import BotCommand
from telegram.ext import Application, CommandHandler, ConversationHandler, MessageHandler, filters
from bot import handlers
from bot.database import init_db
from config import TELEGRAM_TOKEN

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

logger = logging.getLogger(__name__)


async def post_init(application: Application):
    """Post-initialization function to set bot commands."""
    commands = [
        BotCommand("start", "Mulai interaksi dengan bot"),
        BotCommand("registrasi", "Mendaftarkan pengguna baru"),
        BotCommand("divisi", "Memilih atau mengubah divisi"),
        BotCommand("rekap", "Memulai proses rekap data"),
        BotCommand("cancel", "Membatalkan proses saat ini"),
    ]
    await application.bot.set_my_commands(commands)


def main():
    # Initialize the database
    init_db()

    application = Application.builder().token(TELEGRAM_TOKEN).post_init(post_init).build()

    conv_handler_registration = ConversationHandler(
        entry_points=[CommandHandler('registrasi', handlers.registration_start)],
        states={
            handlers.REGISTRATION: [MessageHandler(filters.TEXT & ~filters.COMMAND, handlers.registration_save)]
        },
        fallbacks=[CommandHandler('cancel', handlers.cancel)]
    )

    conv_handler_division = ConversationHandler(
        entry_points=[CommandHandler('divisi', handlers.division_start)],
        states={
            handlers.DIVISION: [MessageHandler(filters.TEXT & ~filters.COMMAND, handlers.division_save)]
        },
        fallbacks=[CommandHandler('cancel', handlers.cancel)]
    )

    conv_handler_rekap = ConversationHandler(
        entry_points=[CommandHandler('rekap', handlers.rekap_start)],
        states={
            handlers.REKAP: [MessageHandler(filters.TEXT & ~filters.COMMAND, handlers.rekap_save_text)],
            handlers.REKAP_IMAGE: [MessageHandler(filters.PHOTO, handlers.rekap_save_image)]
        },
        fallbacks=[CommandHandler('cancel', handlers.cancel)]
    )

    application.add_handler(CommandHandler("start", handlers.start))
    application.add_handler(conv_handler_registration)
    application.add_handler(conv_handler_division)
    application.add_handler(conv_handler_rekap)

    logger.info("Starting bot...")
    application.run_polling()

if __name__ == '__main__':
    main()