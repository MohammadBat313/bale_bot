import requests
import time

# =========================
# تنظیمات
# =========================

TOKEN = "350731283:NbaJRwIKC5fDwrh4j5rBPkcuR5X8XH4ODTc"

# بعداً آیدی عددی خودت را اینجا بگذار
ADMIN_CHAT_ID = "0"

BASE_URL = f"https://tapi.bale.ai/bot{TOKEN}"

users = {}
offset = 0


# =========================
# ارسال پیام
# =========================

def send_message(chat_id, text, reply_markup=None):

    data = {
        "chat_id": chat_id,
        "text": text
    }

    if reply_markup:
        data["reply_markup"] = reply_markup

    requests.post(
        f"{BASE_URL}/sendMessage",
        json=data
    )


# =========================
# دکمه شهرهای لرستان
# =========================

city_keyboard = {
    "keyboard": [
        [{"text": "خرم‌آباد"}],
        [{"text": "بروجرد"}],
        [{"text": "دورود"}],
        [{"text": "الیگودرز"}],
        [{"text": "کوهدشت"}],
        [{"text": "نورآباد"}],
        [{"text": "ازنا"}],
        [{"text": "الشتر"}],
        [{"text": "پلدختر"}],
        [{"text": "چگنی"}],
        [{"text": "سپیددشت"}],
        [{"text": "سراب‌دوره"}],
        [{"text": "ویسیان"}],
        [{"text": "زاغه"}],
        [{"text": "اشترینان"}],
        [{"text": "فیروزآباد"}]
    ],
    "resize_keyboard": True
}


print("Bot Started ...")

# =========================
# حلقه اصلی
# =========================

while True:

    try:

        response = requests.get(
            f"{BASE_URL}/getUpdates?offset={offset}"
        ).json()

        for update in response["result"]:

            offset = update["update_id"] + 1

            if "message" not in update:
                continue

            message = update["message"]

            chat_id = message["chat"]["id"]

            print("USER CHAT ID:", chat_id)

            text = message.get("text", "")

            # =========================
            # شروع
            # =========================

            if text == "/start":

                users[chat_id] = {
                    "step": "city"
                }

                send_message(
                    chat_id,
                    "سلام، به ربات ارسال مستندات خوش آمدید\n\nلطفاً شهر خود را انتخاب کنید",
                    city_keyboard
                )

                continue

            # =========================
            # انتخاب شهر
            # =========================

            if (
                chat_id in users
                and users[chat_id]["step"] == "city"
            ):

                users[chat_id]["city"] = text
                users[chat_id]["step"] = "done"

                send_message(
                    chat_id,
                    "✅ شهر شما ثبت شد\n\nحالا می‌توانید:\n- متن\n- عکس\n- فیلم\n- ویس\n- فایل\n- لینک\n\nارسال کنید"
                )

                continue

            # =========================
            # اطلاعات کاربر
            # =========================

            city = users.get(
                chat_id,
                {}
            ).get(
                "city",
                "نامشخص"
            )

            caption = (
                f"شهر: {city}\n"
                f"کاربر: {chat_id}"
            )

            # =========================
            # متن و لینک
            # =========================

            if text:

                send_message(
                    ADMIN_CHAT_ID,
                    f"{caption}\n\nپیام:\n{text}"
                )

            # =========================
            # عکس
            # =========================

            if "photo" in message:

                file_id = message["photo"][-1]["file_id"]

                requests.post(
                    f"{BASE_URL}/sendPhoto",
                    json={
                        "chat_id": ADMIN_CHAT_ID,
                        "photo": file_id,
                        "caption": caption
                    }
                )

            # =========================
            # فیلم
            # =========================

            if "video" in message:

                file_id = message["video"]["file_id"]
