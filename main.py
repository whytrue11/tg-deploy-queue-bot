import os

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

ADMIN_ID = 204926724
TOKEN = os.getenv('BOT_TOKEN')


# Команда /request_access
async def request_access(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    keyboard = [
        [
            InlineKeyboardButton("✅ Разрешить", callback_data=f"allow_{user.id}"),
            InlineKeyboardButton("❌ Запретить", callback_data=f"deny_{user.id}")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"<b>Запрос доступа</b>\nUsername: @{user.username}\nID: {user.id}",
        reply_markup=reply_markup,
        parse_mode='HTML'
    )

    await update.message.reply_text("Ваш запрос отправлен администратору")


# Обработка нажатий на кнопки
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data
    action, user_id_str = data.split("_")
    user_id = int(user_id_str)

    if action == "allow":
        await context.bot.send_message(chat_id=user_id, text="✅ Вам предоставлен доступ")
        await query.edit_message_text(text=f"Доступ пользователю разрешен (ID: {user_id})")
    elif action == "deny":
        await context.bot.send_message(chat_id=user_id, text="❌ В доступе отказано")
        await query.edit_message_text(text=f"Доступ пользователю запрещён (ID: {user_id})")


if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("request_access", request_access))
    app.add_handler(CallbackQueryHandler(button_handler))

    app.run_polling()
