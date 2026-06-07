# Instagram DM Bot

A simple Python script that sends an Instagram DM to any user with a single terminal command.

## What it does

- Logs into your Instagram account
- Sends a pre-written message to a specified user
- Saves your session so you don't have to log in every time

## Setup

### 1. Install dependencies

```bash
pip3 install instagrapi
```

### 2. Configure the script

Open `send_dm.py` and fill in the 4 lines at the top:

```python
YOUR_USERNAME   = "your_instagram_username"
YOUR_PASSWORD   = "your_instagram_password"
TARGET_USERNAME = "username_you_want_to_message"
MESSAGE         = "whatever you want to say"
```

### 3. Run it

```bash
python3 send_dm.py
```

## Example output

```
✓ Logged in and session saved
✓ Message sent to @username
  → "whatever you want to say"
```

Next time you run it, it reuses the saved session so it's even faster.

## Notes

- `session.json` is auto-generated and saved locally — do not share it
- This uses Instagram's unofficial API via `instagrapi`
- Use responsibly — mass messaging may get your account flagged
