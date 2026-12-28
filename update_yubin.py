import json
import os
import random
import urllib.request

DB_FILE = "yubin_db.json"
MAX_ITEMS = 10000
BATCH_SIZE = 40  # Số lượng mã quét ngẫu nhiên mỗi lần chạy

ZIP_BASES = [
    "06000", "06408", "03008", "02000", "98000", "01000", "99000", "96080",
    "31000", "30500", "30000", "32008", "37100", "33008", "35011", "33200",
    "26000", "27300", "27100", "12000", "12108", "16000", "15000", "17000",
    "11000", "10400", "10661", "15400", "14000", "22000", "21000", "25100",
    "95000", "93000", "92008", "91000", "40000", "38008", "50088", "42008",
    "43009", "46000", "45000", "51400", "52000", "60082", "60480", "53000",
    "54200", "54560", "57700", "65000", "63082", "64083", "68008", "69000",
    "70000", "73000", "75000", "77008", "76000", "79000", "78000", "81000",
    "81200", "84008", "85000", "86008", "87000", "88008", "89000", "90000"
]

def load_db():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        except Exception:
            return []
    return []

def fetch_zip(zipcode):
    url = f"https://zipcloud.ibsnet.co.jp/api/search?zipcode={zipcode}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if data and data.get("results"):
                r = data["results"][0]
                fmt = f"{r['zipcode'][:3]}-{r['zipcode'][3:]}"
                return [fmt, r["address1"], r["address2"] + r["address3"]]
    except Exception:
        return None
    return None

def main():
    db = load_db()
    if len(db) >= MAX_ITEMS:
        print(f"DB đã đạt tối đa {MAX_ITEMS} mã.")
        return

    seen = {item[0] for item in db if isinstance(item, list) and len(item) == 3}
    added = 0

    for _ in range(BATCH_SIZE):
        base = random.choice(ZIP_BASES)
        suffix = f"{random.randint(1, 99):02d}"
        item = fetch_zip(base + suffix)
        if item and item[0] not in seen:
            seen.add(item[0])
            db.append(item)
            added += 1

    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)

    print(f"Đã thêm {added} mã Yubin thật mới. Tổng cộng: {len(db)} mã.")

if __name__ == "__main__":
    main()
