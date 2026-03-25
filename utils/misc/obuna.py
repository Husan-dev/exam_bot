from loader import bot

async def check(user_id: int, channel):
    try:
        member = await bot.get_chat_member(chat_id=channel, user_id=user_id)

        # A'zo, admin yoki egasi bo'lsa
        return member.status in ["member", "administrator", "creator"]

    except Exception as e:
        print(f"[Subscription Check Error] Channel: {channel} | Error: {e}")
        return False
