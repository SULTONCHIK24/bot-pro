import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.storage.memory import MemoryStorage

TOKEN = "7621192574:AAH_FkWbAToo1Qg2sbwXCKf64iFkKD-e9pQ"

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())

menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Hisob yaratish uchun", callback_data="register")]
    ]
)
class Register(StatesGroup):
    full_name = State()
    birth_date = State()
    phone = State()
    email = State()
    username = State()
    password = State()
    pfp = State()

@dp.message(CommandStart())
async def start(msg: Message):
    await msg.answer("Assalomu alaykum!\nRo'yxatdan otish uchun bosing ", reply_markup=menu)

@dp.callback_query(F.data == "register")
async def begin(call: CallbackQuery, state: FSMContext):
    await call.message.answer("To‘liq ismingizni kiriting:")
    await state.set_state(Register.full_name)
    await call.answer()

@dp.message(Register.full_name)
async def get_name(msg: Message, state: FSMContext):
    await state.update_data(full_name=msg.text)
    await msg.answer("Tug‘ilgan sanangizni kiriting:")
    await state.set_state(Register.birth_date)

@dp.message(Register.birth_date)
async def get_birth(msg: Message, state: FSMContext):
    await state.update_data(birth_date=msg.text)
    await msg.answer("Telefon raqamingizni kiriting:")
    await state.set_state(Register.phone)

@dp.message(Register.phone)
async def get_phone(msg: Message, state: FSMContext):
    await state.update_data(phone=msg.text)
    await msg.answer("Email manzilingizni kiriting:")
    await state.set_state(Register.email)

@dp.message(Register.email)
async def get_email(msg: Message, state: FSMContext):
    await state.update_data(email=msg.text)
    await msg.answer("Username kiriting:")
    await state.set_state(Register.username)

@dp.message(Register.username)
async def get_username(msg: Message, state: FSMContext):
    await state.update_data(username=msg.text)
    await msg.answer("Parol kiriting:")
    await state.set_state(Register.password)

@dp.message(Register.password)
async def get_password(msg: Message, state: FSMContext):
    await state.update_data(password=msg.text)
    await msg.answer("Profil rasmingizni yuboring:")
    await state.set_state(Register.pfp)

@dp.message(Register.pfp, F.photo)
async def get_photo(msg: Message, state: FSMContext):
    await state.update_data(pfp=msg.photo[-1].file_id)

    data = await state.get_data()

    text =(
        f" Ro'yxatdan o'tish tugadi\n\n"
        f" Ism: {data['full_name']}\n"
        f" Tug'ilgan sana: {data['birth_date']}\n"
        f" Telefon: {data['phone']}\n"
        f" Email: {data['email']}\n"
        f" Username: {data['username']}\n"
        f" Parol: {data['password']}"
    )

    await msg.answer_photo(photo=data["pfp"], caption=text)
    await state.clear()

async def main():
    print("Bot ishlamoqda...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
