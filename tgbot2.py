import asyncio
import random
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from openai import AsyncOpenAI

token = "ВСТАВ_СЮДИ_ТОКЕН"
openai_key = "ВСТАВ_СЮДИ_OPENAI_KEY"

bot = Bot(token=token)
dp = Dispatcher()
ai = AsyncOpenAI(api_key=openai_key)

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Кинути кубик"), KeyboardButton(text="Підкинути монетку")],
        [KeyboardButton(text="Жарт"), KeyboardButton(text="Передбачення")],
        [KeyboardButton(text="Допомога")]
    ],
    resize_keyboard=True
)

jokes = [
    "Програміст пішов у магазин: купи хліба, якщо будуть яйця — візьми десять. Він приніс десять хлібин.",
    "Чому код не працює? Вчора ж працював. А чому сьогодні працює? Нічого не чіпай.",
    "Найстрашніше повідомлення в житті: «у мене на компі все запускається».",
    "Дві крапки з комою рятують не речення, а нерви в інших мовах програмування."
]

predictions = [
    "Сьогодні код запуститься з першого разу.",
    "На тебе чекає нормальна оцінка або халявна перерва.",
    "Не забудь зберегти файл через Ctrl + S перед запуском.",
    "Сьогодні краще не сперечатися з терміналом, просто перезапусти його."
]

async def ask_gpt(text: str):
    try:
        res = await ai.responses.create(
            model="gpt-4o-mini",
            instructions="Відповідай коротко і по-дружньому українською.",
            input=text
        )
        return res.output_text
    except Exception as e:
        return "помилка з ШІ: " + str(e)

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "привіт! я вже прокачаний бот із ChatGPT.\nтицяй кнопки внизу або пиши будь-яке питання",
        reply_markup=menu
    )

@dp.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer(
        "шо я вмію:\n"
        "/start - відкрити меню з кнопками\n"
        "/kubyk - число від 1 до 6\n"
        "/monetka - орел чи решка\n"
        "/zart - випадковий жарт\n"
        "/prognoz - передбачення на день\n"
        "будь-яке інше питання - відповість ChatGPT",
        reply_markup=menu
    )

@dp.message(Command("kubyk"))
async def kubyk(message: Message):
    num = random.randint(1, 6)
    await message.answer("на кубику випало: " + str(num))

@dp.message(Command("monetka"))
async def monetka(message: Message):
    side = random.choice(["Орел", "Решка"])
    await message.answer("випало: " + side)

@dp.message(Command("zart"))
async def zart(message: Message):
    await message.answer(random.choice(jokes))

@dp.message(Command("prognoz"))
async def prognoz(message: Message):
    await message.answer(random.choice(predictions))

@dp.message()
async def all_text(message: Message):
    if not message.text:
        await message.answer("скинь краще текст або натисни кнопку")
        return

    text = message.text.strip()

    if text == "Кинути кубик":
        num = random.randint(1, 6)
        await message.answer("на кубику випало: " + str(num))
    elif text == "Підкинути монетку":
        side = random.choice(["Орел", "Решка"])
        await message.answer("випало: " + side)
    elif text == "Жарт":
        await message.answer(random.choice(jokes))
    elif text == "Передбачення":
        await message.answer(random.choice(predictions))
    elif text == "Допомога":
        await help_cmd(message)
    else:
        reply = await ask_gpt(text)
        await message.answer(reply)

async def main():
    print("бот запустився")
    await dp.start_polling(bot)

asyncio.run(main())