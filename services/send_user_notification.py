import httpx
import os
import json
from dotenv import load_dotenv
from datetime import date, time

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
async def send_to_user(
        telegram_id: int,
        service_name: str,
        app_date: date,
        app_time: time
):
    url = (
        f"https://api.telegram.org/"
        f"bot{BOT_TOKEN}/sendMessage"
    )
    data = {
        "chat_id": telegram_id,
        "text":(
            f"Услуга: {service_name}\n\n"
            f"Дата: {app_date}\n"
            f"Время: {app_time}"
        )
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(url, json=data)

    if not response.json().get("ok"):
        raise Exception ("Не удалось отправить уведомление!")
    return True