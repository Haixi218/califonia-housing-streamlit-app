import requests
import time
import json

ACCESS_KEY = "jJ12VQE32mNGbi0OiQcxU8anNDYff6nQztyFETXrgl8"
BASE_URL = "https://api.unsplash.com"

photo_ids = []
page = 1
while len(photo_ids) < 30:
    response = requests.get(
        f"{BASE_URL}/photos?page={page}&per_page=10&order_by=latest&client_id={ACCESS_KEY}"
    )
    data = response.json()
    if not data:
        break
    new_ids = [photo["id"] for photo in data]
    photo_ids.extend(new_ids)
    photo_ids = list(set(photo_ids))
    page += 1
    time.sleep(1)

unique_ids = photo_ids[:25]

photos_data = []
for photo_id in unique_ids:
    response = requests.get(
        f"{BASE_URL}/photos/{photo_id}?client_id={ACCESS_KEY}"
    )
    photo_info = response.json()
    photos_data.append(photo_info)
    time.sleep(1)

filename = "photos-Haixi Lv.json"
with open(filename, "w", encoding="utf-8") as f:
    json.dump(photos_data, f, indent=2)

print(f"数据已保存至 {filename}")