from instagrapi import Client
from instagrapi.exceptions import LoginRequired, UserNotFound, DirectError
import json, os

# ─────────────────────────────────────────
#  EDIT THESE ONCE — then just run the script
# ─────────────────────────────────────────
YOUR_USERNAME   = "your_instagram_username"
YOUR_PASSWORD   = "your_instagram_password"
TARGET_USERNAME = "target_instagram_username"
MESSAGE         = "Hey! This is my automated message."
# ─────────────────────────────────────────

SESSION_FILE = "session.json"

def login(cl):
    if os.path.exists(SESSION_FILE):
        try:
            cl.load_settings(SESSION_FILE)
            cl.login(YOUR_USERNAME, YOUR_PASSWORD)
            cl.get_timeline_feed()   # verify session is still valid
            print("✓ Logged in via saved session")
            return
        except LoginRequired:
            print("Session expired, logging in fresh...")

    cl.login(YOUR_USERNAME, YOUR_PASSWORD)
    cl.dump_settings(SESSION_FILE)
    print("✓ Logged in and session saved")

def send_message():
    cl = Client()

    try:
        login(cl)
    except Exception as e:
        print(f"✗ Login failed: {e}")
        return

    try:
        user = cl.user_info_by_username(TARGET_USERNAME)
    except UserNotFound:
        print(f"✗ User '{TARGET_USERNAME}' not found")
        return

    try:
        cl.direct_send(MESSAGE, [user.pk])
        print(f"✓ Message sent to @{TARGET_USERNAME}")
        print(f"  → \"{MESSAGE}\"")
    except DirectError as e:
        print(f"✗ Could not send message: {e}")

if __name__ == "__main__":
    send_message()
