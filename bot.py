import requests
from bs4 import BeautifulSoup
import time

PAGE_ACCESS_TOKEN = "EAAtjHuIK2E0BRubhcWn0uWq5B8ZAsj8CPRWtmjlLvD6ptpM90FZC1Hxi4ddkujIxXYaY6TqeVjr1vD1PQfXRvrPC5EaMCnljCBdsmwV89dTZBiS4TjdAeIZCcDviIvASwZADNdZBUVPOsxc6WnMRhgENXuvAG5eo8yrtx0ZBeRVpCOqA2IuX7LrsS9ljZBDPqITS9k28xqGhkgZDZD"
PSID = "27290904067211938"

last_data = ""

def get_gold():
    url = "https://classic.goldtraders.or.th/"

    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    text = soup.get_text("\n")

    lines = [x.strip() for x in text.splitlines() if x.strip()]

    return "\n".join(lines[:30])


def send_message(msg):
    url = f"https://graph.facebook.com/v18.0/me/messages?access_token={PAGE_ACCESS_TOKEN}"

    data = {
        "recipient": {"id": PSID},
        "message": {"text": msg}
    }

    r = requests.post(url, json=data)

    print(r.text)


while True:
    try:
        data = get_gold()

        if data != last_data:
            send_message("📢 ราคาทองมีการเปลี่ยน")

            print("sent")

            last_data = data

        else:
            print("no change")

    except Exception as e:
        print(e)

    time.sleep(1800)