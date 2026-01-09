import asyncio
import os
from datetime import datetime, timedelta

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

TOKEN = os.environ.get("TOKEN")
CHANNEL_ID = os.environ.get("CHANNEL_ID")

bot = Bot(TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Я не бот 🤖", callback_data="check")]
        ]
    )
    await message.answer("Нажми кнопку ниже, чтобы подтвердить, что ты не бот:", reply_markup=kb)

@dp.callback_query(lambda c: c.data == "check")
async def check(callback: types.CallbackQuery):
    expire = datetime.now() + timedelta(minutes=1)

    link = await bot.create_chat_invite_link(
        chat_id=int(CHANNEL_ID),
        expire_date=expire,
        member_limit=1
    )

    await callback.message.answer(
        f"✅ Проверка пройдена!\n\n"
        f"Вот твоя личная ссылка (1 минут):\n{link.invite_link}"
    )
    await callback.answer()

async def main():
    await dp.start_polling(bot)

asyncio.run(main())
