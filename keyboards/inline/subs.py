from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

check_button = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🔄 Obunani tekshirish",
                callback_data="check_subs"
            )
        ]
    ]
)

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

button = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Kanal",
            callback_data="check"
            )

        ]
    ]
)

