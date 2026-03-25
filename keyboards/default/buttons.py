from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram import types

main_menu = types.ReplyKeyboardMarkup(
    keyboard=[
        [
        types.KeyboardButton(text="Inline"),
        ],
        [
        types.KeyboardButton(text="Royxatdan otish"),
        ]
    ],
    resize_keyboard=True
)


phone = ReplyKeyboardMarkup(resize_keyboard=True)
phone.add(KeyboardButton("📞 Telefon yuborish", request_contact=True))
