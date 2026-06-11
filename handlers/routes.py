from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

@router.message(Command("start"))
async def start(message: Message):
  await message.answer("Привет, я бот для планирования твоего дня.\nПросто напиши /help")

@router.message(Command("help"))
async def help(message: Message):
  await message.answer("Команды:\n/start - запустить бота\n/help - список команд\n/about - про нас")