import json
import requests
import random

URL = "http://127.0.0.1:8188"


def generate_image(text):
    with open("image_sdxl_simple.json", "r", encoding="utf-8") as f:
        workflow = json.load(f)

    workflow["12"]["positive"] = text
    workflow["10"]['inputs']["text"] = text
    workflow["12"]['inputs']["seed"] = random.randint(1000000000000000,9999999999999999)



    response = requests.post(
        f"{URL}/prompt",
        json={"prompt": workflow},
        timeout=30
    )

    response.raise_for_status()
