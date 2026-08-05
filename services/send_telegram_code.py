import httpx
import os
from dotenv import load_dotenv

load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")


async def send_telegram_code(
    telegram_id: int,
    code: str
):

    url = (
        f"https://api.telegram.org/"
        f"bot{BOT_TOKEN}/sendMessage"
    )


    data = {
        "chat_id": telegram_id,
        "text": (
            "🔐 Код входа в Dashboard:\n\n"
            f"<b>{code}</b>\n\n"
            "Код действителен 5 минут."
        ),
        "parse_mode": "HTML"
    }


    async with httpx.AsyncClient() as client:

        response = await client.post(
            url,
            json=data
        )


    if not response.json().get("ok"):

        print(response.json())

        raise Exception(
            "Не удалось отправить сообщение Telegram"
        )


    return True