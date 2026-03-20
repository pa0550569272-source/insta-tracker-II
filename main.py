from instagrapi import Client
import time
import datetime

USERNAME = "amin_bntlb"
PASSWORD = "Didoxdz22"
TARGET = "al614_"

cl = Client()

# Load session if exists
try:
    cl.load_settings("session.json")
    cl.login(USERNAME, PASSWORD)
except:
    cl.login(USERNAME, PASSWORD)
    cl.dump_settings("session.json")

while True:
    try:
        user_id = cl.user_id_from_username(TARGET)
        user_info = cl.user_info(user_id)

        followers = user_info.follower_count
        following = user_info.following_count

        now = datetime.datetime.now()

        with open("data.txt", "a") as f:
            f.write(f"{now} - Followers: {followers}, Following: {following}\n")

        print("Saved:", now, followers, following)

    except Exception as e:
        print("Error:", e)

    time.sleep(86400)  # 24h
