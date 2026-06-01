requests.post(
                    f"{BASE_URL}/sendVideo",
                    json={
                        "chat_id": ADMIN_CHAT_ID,
                        "video": file_id,
                        "caption": caption
                    }
                )

            # =========================
            # ویس
            # =========================

            if "voice" in message:

                file_id = message["voice"]["file_id"]

                requests.post(
                    f"{BASE_URL}/sendVoice",
                    json={
                        "chat_id": ADMIN_CHAT_ID,
                        "voice": file_id,
                        "caption": caption
                    }
                )

            # =========================
            # فایل
            # =========================

            if "document" in message:

                file_id = message["document"]["file_id"]

                requests.post(
                    f"{BASE_URL}/sendDocument",
                    json={
                        "chat_id": ADMIN_CHAT_ID,
                        "document": file_id,
                        "caption": caption
                    }
                )

    except Exception as e:

        print("ERROR:", e)

    time.sleep(1)
