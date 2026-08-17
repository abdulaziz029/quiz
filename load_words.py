import json
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")  # config o'rniga project nomini yozing
django.setup()

from main.models import Word  # app nomini yozing

with open("words.json", "r", encoding="utf-8") as f:
    data = json.load(f)

count = 0

for item in data:
    Word.objects.get_or_create(
        word=item["word"],
        defaults={
            "translation": item["translation"],
            "definition": item["definition"],
        }
    )
    count += 1

print(f"{count} ta so'z qo'shildi.")