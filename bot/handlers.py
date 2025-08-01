# bot/handlers.py
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import CommandHandler, MessageHandler, filters, ConversationHandler, CallbackContext
from . import database as db
from . import google_api
from config import GOOGLE_SHEET_ID, GOOGLE_DRIVE_FOLDER_ID, GOOGLE_SHEET_WORKSHEET_NAME
import os

# States for conversation
REGISTRATION, DIVISION, REKAP, REKAP_IMAGE = range(4)

async def start(update: Update, context: CallbackContext):
    keyboard = [['/registrasi', '/divisi'], ['/rekap']]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True)
    await update.message.reply_text('Selamat datang! Silakan pilih menu:', reply_markup=reply_markup)

async def registration_start(update: Update, context: CallbackContext):
    await update.message.reply_text('Masukkan NIK atau ID Telegram Anda:')
    return REGISTRATION

async def registration_save(update: Update, context: CallbackContext):
    nik = update.message.text
    telegram_id = update.message.from_user.id
    if db.register_user(telegram_id, nik):
        await update.message.reply_text('Registrasi berhasil!')
    else:
        await update.message.reply_text('Anda sudah terdaftar.')
    return ConversationHandler.END

async def division_start(update: Update, context: CallbackContext):
    # In a real scenario, you might fetch divisions from a database
    keyboard = [['Divisi A', 'Divisi B'], ['Divisi C']]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True)
    await update.message.reply_text('Pilih divisi Anda:', reply_markup=reply_markup)
    return DIVISION

async def division_save(update: Update, context: CallbackContext):
    division = update.message.text
    telegram_id = update.message.from_user.id
    db.set_user_division(telegram_id, division)
    await update.message.reply_text(f'Anda telah memilih divisi: {division}')
    return ConversationHandler.END

async def rekap_start(update: Update, context: CallbackContext):
    await update.message.reply_text('Masukkan data rekap (teks):')
    return REKAP

async def rekap_save_text(update: Update, context: CallbackContext):
    text_data = update.message.text
    user_id = update.message.from_user.id
    
    conn = db.sqlite3.connect('user_data.db')
    c = conn.cursor()
    c.execute("SELECT id FROM users WHERE telegram_id = ?", (user_id,))
    user_record = c.fetchone()
    
    # Check if user is registered
    if user_record is None:
        await update.message.reply_text('Anda harus terdaftar untuk menggunakan fitur ini. Silakan gunakan /registrasi terlebih dahulu.')
        conn.close()
        return ConversationHandler.END

    db_user_id = user_record[0]
    conn.close() # Close the connection after retrieving the ID

    if db.check_double_input(db_user_id, text_data):
        await update.message.reply_text('Data ini sudah pernah Anda masukkan sebelumnya.')
        return ConversationHandler.END

    context.user_data['rekap_text'] = text_data
    await update.message.reply_text('Sekarang, kirimkan gambar untuk rekap ini.')
    return REKAP_IMAGE

async def rekap_save_image(update: Update, context: CallbackContext):
    photo_file = await context.bot.get_file(update.message.photo[-1].file_id)
    file_path = os.path.join('downloads', f'{photo_file.file_id}.jpg')
    os.makedirs('downloads', exist_ok=True)
    await photo_file.download_to_drive(file_path)

    image_link = google_api.upload_image_to_drive(file_path, GOOGLE_DRIVE_FOLDER_ID)
    
    # Simplified user retrieval and data saving
    telegram_id = update.message.from_user.id
    conn = db.sqlite3.connect('user_data.db')
    c = conn.cursor()
    c.execute("SELECT id, nik, division FROM users WHERE telegram_id = ?", (telegram_id,))
    user_info = c.fetchone()
    db_user_id, nik, division = user_info

    rekap_text = context.user_data['rekap_text']
    
    # Save to local DB
    c.execute("INSERT INTO rekap (user_id, data, image_link) VALUES (?, ?, ?)", (db_user_id, rekap_text, image_link))
    conn.commit()
    conn.close()

    # Append to Google Sheet
    sheet_data = [nik, division, rekap_text, image_link]
    google_api.append_to_sheet(GOOGLE_SHEET_ID, GOOGLE_SHEET_WORKSHEET_NAME, sheet_data)

    await update.message.reply_text('Rekap berhasil disimpan!')
    os.remove(file_path) # Clean up
    return ConversationHandler.END

async def cancel(update: Update, context: CallbackContext):
    await update.message.reply_text('Proses dibatalkan.')
    return ConversationHandler.END