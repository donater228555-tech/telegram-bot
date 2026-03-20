from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils import executor

TOKEN = "8736564859:AAH9YOhV2Pk_tPk5a59uZ4S6FFY2Eomzhj8"

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

# Кнопка "Каталог"
keyboard = InlineKeyboardMarkup()
keyboard.add(InlineKeyboardButton("📦 Каталог", callback_data="catalog"))

# /start
@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer(
        "Добро пожаловать 💰",
        reply_markup=keyboard
    )

# Нажатие на каталог
@dp.callback_query_handler(lambda c: c.data == "catalog")
async def catalog(call: types.CallbackQuery):

    kb = InlineKeyboardMarkup()
    kb.add(
        InlineKeyboardButton("🔥 Steam", callback_data="steam"),
        InlineKeyboardButton("📱 Telegram", callback_data="tg")
    )

    await call.message.edit_text(
        "Выберите услугу:",
        reply_markup=kb
    )

# Нажатие на услуги
@dp.callback_query_handler(lambda c: c.data in ["steam", "tg"])
async def services(call: types.CallbackQuery):

    if call.data == "steam":
        text = "Steam аккаунты 💻\nЦена: 5$"
    else:
        text = "Telegram аккаунты 📱\nЦена: 3$"

    await call.message.edit_text(text)

# Запуск
if __name__ == "__main__":
    executor.start_polling(dp)
