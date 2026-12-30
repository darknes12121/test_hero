import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

TOKEN ="9014052376:AAEC1GMTC7xr8P7od5IzG9grQJn_GAnhvrk"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: Message):
    name = message.from_user.username
    await message.answer(f"Привіт, {name}! Я твій новий бот.")

import random
@dp.message(Command("dice"))
async def cmd_dice(message: Message):
    dice = random.randint(1, 6)
    await message.answer(f"У вас випало: {dice}")

@dp.message()
async def echo(message: Message):
    await message.answer(f"Ти написав: {message.text}")

async def main():
    print("Бот запущений і чекає на повідомлення...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())

if __name__ == '__main__':
    asyncio.run(main())