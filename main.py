import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = "8302551473:AAF33Me7Ha5ryid0fVoCkz6h-FqP2-_0LHA"

dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Salom {message.from_user.full_name} men Mardiyevni Totisiman nima desang shuni qaytaraman.")

@dp.message(Command("help"))
async def command_help_handlar(msg:Message):
    await msg.answer("Nima yordam kerak nomer tashlab qoy admin boglanadi.")



@dp.message(Command("info"))
async def command_help_handlar(msg:Message):
    await msg.answer(f"{msg}")


# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
