import os

from aiogram import Bot, Dispatcher, executor, types

from database.qst_database import qst_inv200, qst500, qst_couple
from markups import markups

API_TOKEN = os.getenv("BOT_TOKEN")
if not API_TOKEN:
    raise RuntimeError("Set the BOT_TOKEN environment variable")

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)


@dp.message_handler(commands=['start'])
async def commad_start(message: types.Message):
    await bot.send_message(message.from_user.id, '✅ Бот підключений!👋', reply_markup=markups.mainMenu)


@dp.message_handler()
async def bot_message(message: types.Message):
    if message.text == '❕Я ніколи не...❕':
        await bot.send_message(message.from_user.id, f'{qst_inv200()}.', reply_markup=markups.mainMenu)

    elif message.text == '❗️Випадкове питання❗️':
        await bot.send_message(message.chat.id, f"{qst500()[:-1]}❓", reply_markup=markups.mainMenu)

    elif message.text == '👫Для двох👫':
        await bot.send_message(message.chat.id, f"{qst_couple()[:-1]}❓", reply_markup=markups.mainMenu)


if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
