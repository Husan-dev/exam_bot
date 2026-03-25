from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.middlewares import BaseMiddleware
from aiogram.dispatcher.handler import CancelHandler
from aiogram.types import ChatPermissions, InlineKeyboardMarkup, InlineKeyboardButton
from datetime import datetime, timedelta

from keyboards.inline.INLINE import inline_menu
from keyboards.default.buttons import main_menu, phone
from states.state import AUDIO, VIDEO, PHOTO, DOCUMENT, UserForm
from File_ID import Rasm
from loader import dp, bot
from data.config import CHANNELS
from keyboards.inline.subs import check_button
from utils.misc import obuna


class BigBrother(BaseMiddleware):
    async def on_pre_process_message(self, message: types.Message, data: dict):

        if message.text in ["/start", "/help"]:
            return

        if message.chat.type != "private":
            return  # faqat private chat uchun

        user_id = message.from_user.id
        final_status = True
        text = f"Assalomu alaykum {message.from_user.full_name}\n\n"
        text += "Botdan foydalanish uchun quyidagi kanallarga obuna bo‘ling 👇\n"

        keyboard = InlineKeyboardMarkup(row_width=1)

        for channel in CHANNELS:
            status = await obuna.check(user_id=user_id, channel=channel)
            final_status = final_status and status

            if not status:
                try:
                    chat = await bot.get_chat(channel)
                    try:
                        link = await bot.export_chat_invite_link(chat.id)
                    except:
                        link = f"https://t.me/{chat.username}" if chat.username else None

                    if link:
                        keyboard.add(
                            InlineKeyboardButton(
                                text=f"📢 {chat.title}",
                                url=link
                            )
                        )
                except Exception as i:
                    print(f"[Get Chat Error] Channel: {channel} | Error: {i}")

        if not final_status:
            keyboard.add(
                InlineKeyboardButton(text="🔄 Obunani tekshirish", callback_data="check_subs")
            )
            await message.answer(text, reply_markup=keyboard)
            raise CancelHandler


@dp.callback_query_handler(text="check_subs")
async def checker(call: types.CallbackQuery):
    await call.answer()
    final_status = True
    for channel in CHANNELS:
        status = await obuna.check(call.from_user.id, channel)
        final_status = final_status and status

    await call.message.delete()

    if final_status:
        await call.message.answer(f"Yaxshi, {call.from_user.full_name}! Botdan foydalanishingiz mumkin 👇🏻")
    else:
        await call.message.answer(
            "🚫 Obuna bo‘lmagansiz\n\n♻️ Obuna bo‘lib qayta urinib ko‘ring",
            reply_markup=check_button
        )


@dp.message_handler(commands="start")
async def start(message: types.Message):
    await message.answer("Tanlang:", reply_markup=main_menu)


@dp.message_handler(text="Royxatdan otish")
async def register(message: types.Message):
    await message.answer("Ismingizni kiriting:")
    await UserForm.name.set()

@dp.message_handler(state=UserForm.name)
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Manzil:")
    await UserForm.next()

@dp.message_handler(state=UserForm.location)
async def get_location_fsm(message: types.Message, state: FSMContext):
    await state.update_data(location=message.text)
    await message.answer("Kasbingiz nima:")
    await UserForm.next()

@dp.message_handler(state=UserForm.job)
async def get_job(message: types.Message, state: FSMContext):
    await state.update_data(job=message.text)
    await message.answer("Telefon raqamingizni kiriting:", reply_markup=phone)
    await UserForm.next()

@dp.message_handler(content_types=types.ContentType.CONTACT, state=UserForm.phone)
async def get_phone(message: types.Message, state: FSMContext):
    await state.update_data(phone=message.contact.phone_number)
    data = await state.get_data()

    text = f"""
📋 Yangi foydalanuvchi

👤 Ismi: {data["name"]}
📍 Manzili: {data["location"]}
💼 Kasbi: {data["job"]}
📞 Telefon raqami: +{data["phone"]}
"""

    try:
        await message.bot.send_message(chat_id=-1003785311470, text=text)
    except Exception as i:
        await message.answer(f"Kanalga yuborishda xato bor: {i}")

    await message.answer("Malumotlar yuborildi ✅")
    await message.answer(text, reply_markup=main_menu)

    try:
        await state.finish()
    except KeyError:
        pass

@dp.message_handler(text="Inline")
async def show_inline(message: types.Message):
    await message.answer("Tanlang:", reply_markup=inline_menu)


@dp.message_handler(content_types=types.ContentType.CONTACT)
async def contact(message: types.Message):
    await message.answer(f"+{message.contact.phone_number}")

@dp.message_handler(content_types=types.ContentType.LOCATION)
async def location(message: types.Message):
    await message.answer(f"{message.location.latitude}, {message.location.longitude}")

@dp.message_handler(content_types=types.ContentType.PHOTO)
async def photo_save(message: types.Message):
    PHOTO.append(message.photo[-1].file_id)
    await message.answer("Rasm saqlandi ✅")
    await message.answer(f"File ID: {message.photo[-1].file_id}")

@dp.message_handler(content_types=types.ContentType.VIDEO)
async def video_save(message: types.Message):
    VIDEO.append(message.video.file_id)
    await message.answer("Video saqlandi ✅")
    await message.answer(f"File ID: {message.video.file_id}")

@dp.message_handler(content_types=types.ContentType.AUDIO)
async def audio_save(message: types.Message):
    AUDIO.append(message.audio.file_id)
    await message.answer("Audio saqlandi ✅")
    await message.answer(f"File ID: {message.audio.file_id}")

@dp.message_handler(content_types=types.ContentType.DOCUMENT)
async def doc_save(message: types.Message):
    DOCUMENT.append(message.document.file_id)
    await message.answer("Document saqlandi ✅")
    await message.answer(f"File ID: {message.document.file_id}")


@dp.callback_query_handler(text="photo")
async def send_photo(call: types.CallbackQuery):
    for file_id in PHOTO:
        await call.message.answer_photo(file_id)
    await call.answer()

@dp.callback_query_handler(text="video")
async def send_video(call: types.CallbackQuery):
    for file_id in VIDEO:
        await call.message.answer_video(file_id)
    await call.answer()

@dp.callback_query_handler(text="audio")
async def send_audio(call: types.CallbackQuery):
    for file_id in AUDIO:
        await call.message.answer_audio(file_id)
    await call.answer()

@dp.callback_query_handler(text="doc")
async def send_doc(call: types.CallbackQuery):
    for file_id in DOCUMENT:
        await call.message.answer_document(file_id)
    await call.answer()


@dp.message_handler(text="photo")
async def photo(message: types.Message):
    await message.answer_photo(Rasm["2011"])



async def is_admin(message: types.Message):
    member = await message.chat.get_member(message.from_user.id)
    return member.status in ["creator", "administrator"]

@dp.message_handler(commands="ban")
async def ban_user(message: types.Message):
    if not await is_admin(message):
        return await message.reply("Siz admin emassiz ❌")
    if not message.reply_to_message:
        return await message.reply("Ban qilish uchun ban qiling")
    user_id = message.reply_to_message.from_user.id
    await message.chat.kick(user_id)
    await message.answer("Foydalanuvchi ban qilindi 🚫")

@dp.message_handler(commands="mute")
async def mute_user(message: types.Message):
    if not await is_admin(message):
        return await message.reply("Siz admin emassiz ❌")
    if not message.reply_to_message:
        return await message.reply("Mute qilish uchun userga reply qiling")
    user_id = message.reply_to_message.from_user.id
    until_date = datetime.now() + timedelta(minutes=1)
    await message.chat.restrict(user_id, permissions=ChatPermissions(can_send_messages=False), until_date=until_date)
    await message.answer("Foydalanuvchi 1 minutga mute qilindi 🔇")

@dp.message_handler(commands="unmute")
async def unmute_user(message: types.Message):
    if not await is_admin(message):
        return await message.reply("Siz admin emassiz ❌")
    if not message.reply_to_message:
        return await message.reply("Unmute qilish uchun userga reply qiling")
    user_id = message.reply_to_message.from_user.id
    await message.chat.restrict(user_id, permissions=ChatPermissions(can_send_messages=True))
    await message.answer("Foydalanuvchi unmute qilindi 🔊")

@dp.message_handler(commands="unban")
async def unban_user(message: types.Message):
    if not await is_admin(message):
        return await message.reply("Siz admin emassiz ❌")
    if not message.reply_to_message:
        return await message.reply("Unban qilish uchun userga reply qiling")
    user_id = message.reply_to_message.from_user.id
    await message.chat.unban(user_id)
    await message.answer("Foydalanuvchi unban qilindi ✅")


dp.middleware.setup(BigBrother())



if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)