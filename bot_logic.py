import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton

# --- НАСТРОЙКИ ---
BOT_TOKEN = "9275136682:AAE74ypZfMbXEaWZEhB4yvTUkb3KQ2zUll8"
ADMIN_ID = 7841131518
SITE_URL = "https://fizshop.ki11ov.workers.dev/" 
# ----------------

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

CATALOG = {
    "otl": {
        "title": "🕰 **Отлега** (до 30 дней):\n",
        "items": [
            "🇺🇸 США — 100 ⭐", "🇨🇦 Канада — 90 ⭐", "🇬🇧 Великобритания — 90 ⭐",
            "🇵🇭 Филиппины — 90 ⭐", "🇪🇬 Египет — 90 ⭐", "🇻🇪 Венесуэла — 100 ⭐",
            "🇮🇳 Индия — 100 ⭐", "🇨🇴 Колумбия — 100 ⭐", "🇧🇷 Бразилия — 100 ⭐",
            "🇳🇬 Нигерия — 100 ⭐", "🇲🇽 Мексика — 100 ⭐", "🇦🇷 Аргентина — 100 ⭐",
            "🇵🇪 Перу — 100 ⭐", "🇲🇾 Малайзия — 100 ⭐", "🇿🇦 ЮАР — 200 ⭐",
            "🇪🇸 Испания — 150 ⭐", "🇺🇦 Украина — 300 ⭐", "🇵🇱 Польша — 300 ⭐",
            "🇰🇿 Казахстан — 200 ⭐", "🇾🇪 Йемен — 50 ⭐", "🇮🇷 Иран — 50 ⭐",
            "🇰🇪 Кения — 50 ⭐", "🇫🇷 Франция — 200 ⭐",
        ]
    },
    "avto": {
        "title": "📱 **Автореги** (виртуальный номер):\n",
        "items": [
            "🇺🇸 США — 70 ⭐", "🇨🇦 Канада — 90 ⭐", "🇨🇱 Чили — 100 ⭐", "🇬🇧 Великобритания — 115 ⭐",
        ]
    },
    "sim": {
        "title": "💳 **Физ. SIM** (на физическую симку):\n",
        "items": [
            "🇺🇸 США — 100 ⭐", "🇨🇦 Канада — 130 ⭐", "🇨🇱 Чили — 145 ⭐", "🇬🇧 Великобритания — 180 ⭐",
        ]
    }
}

def get_main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🕰 Отлега")],
            [KeyboardButton(text="📱 Автореги")],
            [KeyboardButton(text="💳 Физ. SIM")],
            [KeyboardButton(text="🛒 Перейти на сайт")]
        ],
        resize_keyboard=True
    )

def get_inline_site():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Перейти на сайт для заказа", url=SITE_URL)]
    ])

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        f"👋 Привет, {message.from_user.first_name}!\n\n"
        "Это FIZSHOP. У нас ты найдешь качественные аккаунты и номера для Telegram.\n\n"
        "Выбери категорию в меню ниже, чтобы посмотреть цены:",
        reply_markup=get_main_menu()
    )
    await bot.send_message(ADMIN_ID, f"👤 Новый заход в бота: @{message.from_user.username} (ID: {message.from_user.id})")

@dp.message(F.text == "🕰 Отлега")
async def show_otl(message: types.Message):
    data = CATALOG["otl"]
    text = data["title"] + "\n".join(data["items"]) + "\n\n*Выбери нужную страну на сайте:*"
    await message.answer(text, parse_mode="Markdown", reply_markup=get_inline_site())

@dp.message(F.text == "📱 Автореги")
async def show_avto(message: types.Message):
    data = CATALOG["avto"]
    text = data["title"] + "\n".join(data["items"]) + "\n\n*Выбери нужную страну на сайте:*"
    await message.answer(text, parse_mode="Markdown", reply_markup=get_inline_site())

@dp.message(F.text == "💳 Физ. SIM")
async def show_sim(message: types.Message):
    data = CATALOG["sim"]
    text = data["title"] + "\n".join(data["items"]) + "\n\n*Выбери нужную страну на сайте:*"
    await message.answer(text, parse_mode="Markdown", reply_markup=get_inline_site())

@dp.message(F.text == "🛒 Перейти на сайт")
async def show_site(message: types.Message):
    await message.answer(
        "Нажми на кнопку ниже, чтобы открыть витрину, собрать корзину и оформить заказ:",
        reply_markup=get_inline_site()
    )

@dp.message()
async def unknown(message: types.Message):
    await message.answer("Я тебя не понял. Пожалуйста, пользуйся кнопками меню ниже 👇", reply_markup=get_main_menu())

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

# Эту функцию будет вызывать app.py
def start_bot():
    asyncio.run(main())