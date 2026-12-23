import requests
import time
from datetime import datetime

URL = "https://github.com/"
INTERVAL = 300 # 5 minutes

session = requests.Session()
def ping_github():
    while True:
        try:
            response = session.get(URL, timeout=15)
            print(f"{datetime.now().strftime('%H:%M:%S')} Ping sent - Status: {response.status_code}")
        except requests.RequestException as e:
            print(f"Ping failed: {e}")
        time.sleep(INTERVAL)

if __name__ == "__main__":
    print("Session keep-alive started...")
    ping_github()
