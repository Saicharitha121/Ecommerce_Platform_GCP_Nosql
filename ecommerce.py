from google.cloud import firestore
from datetime import datetime, timedelta, timezone
import random

db = firestore.Client(database="ecommerce-db")
collection_ref = db.collection("user_activity")

users = [f"U{1000+i}" for i in range(20)]

activities = [
    "product-click", "view-page", "add-to-cart",
    "remove-from-cart", "wishlist-add", "search", "checkout-start"
]

products = [
    "iphone15", "samsung_s24", "macbook_air", "dell_xps",
    "airpods_pro", "sony_headphones", "ipad_pro", "pixel_8",
    "oneplus_12", "boat_earbuds", "nike_shoes", "adidas_shoes",
    "apple_watch", "fitbit_charge", "canon_dslr"
]

categories = [
    "electronics", "mobiles", "laptops",
    "accessories", "fashion", "fitness", "cameras"
]

devices = ["mobile", "desktop", "tablet", "laptop"]

batch = db.batch()
batch_size = 0


start_time = datetime.now(timezone.utc) - timedelta(days=1)

for i in range(20):
    doc_ref = collection_ref.document()
    product = random.choice(products)

    data = {
        "user-id": random.choice(users),
        "activity": random.choice(activities),
        "category": random.choice(categories),
        "product": product,
        "page": f"/product/{product}",
        "device": random.choice(devices),
        "timestamp": start_time + timedelta(seconds=i * random.randint(1, 5))
    }

    batch.set(doc_ref, data)
    batch_size += 1

    if batch_size == 5:
        batch.commit()
        batch = db.batch()
        batch_size = 0

if batch_size > 0:
    batch.commit()

print("✅ Successfully inserted 20 user activity records")
