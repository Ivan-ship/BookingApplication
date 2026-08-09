import httpx
import os
import json
from dotenv import load_dotenv
from datetime import date, time

load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")

async def send_notificztion_by_24(
        telegram_id: int,
        app_date: int,
        app_time: time
):
    url = (
        f"https://api.telegram.org/"
        f"bot{BOT_TOKEN}/sendMessage"
    )

    data = {
        "chat_id": telegram_id,
        "text":(
            f"🔔 Напоминаем о записи завтра {app_time}"
        ),
        "parse_mode": "HTML"
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(url, json = data)

    if not response.json().get("ok"):
        raise Exception("Не удалось отправить уведомление!")
    return True


async def send_notificztion_by_hour(
        telegram_id: int,
        app_time: time
):
    url = (
        f"https://api.telegram.org/"
        f"bot{BOT_TOKEN}/sendMessage"
    )

    data = {
        "chat_id": telegram_id,
        "text":(
            f"🔔 Напоминаем о записи сегодня через час {app_time}"
        ),
        "parse_mode": "HTML"
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(url, json = data)

    if not response.json().get("ok"):
        raise Exception("Не удалось отправить уведомление!")
    return True