from aiogram import types


inline_menu = types.InlineKeyboardMarkup(
    inline_keyboard=[
        [
        types.InlineKeyboardButton("Rasm", callback_data="photo")
        ],
        [
        types.InlineKeyboardButton("Video", callback_data="video")
        ],
        [
         types.InlineKeyboardButton("Audio", callback_data="audio")
        ],
        [
        types.InlineKeyboardButton("Document", callback_data="doc")
        ]
    ]
)