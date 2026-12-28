import json
import os
import random
import urllib.request

DB_FILE = "yubin_db.json"
MAX_ITEMS = 10000
BATCH_SIZE = 250  # Tăng lên 250 mã/lần chạy để gom nhanh hơn

ZIP_BASES = [
    # Hokkaido & Tohoku
    "06000", "06408", "06200", "06500", "00100", "04000", "07000", "08500",
    "03008", "03100", "03680", "02000", "02008", "98000", "98308", "98109",
    "01000", "01008", "99000", "99008", "96080", "96380", "97080",
    # Kanto
    "31000", "30500", "30000", "31200", "32008", "32109", "37100", "37008",
    "33008", "33600", "35011", "33200", "34308", "34000", "26000", "26100",
    "27300", "27100", "27200", "27700", "10000", "10100", "10200", "10300",
    "10400", "10500", "10661", "10700", "10800", "11000", "11100", "11200",
    "11300", "11400", "11500", "11600", "12000", "12108", "12308", "12400",
    "12500", "13000", "13100", "13200", "13300", "13400", "13500", "13600",
    "14000", "14100", "14200", "14300", "14400", "15000", "15100", "15200",
    "15300", "15400", "15500", "15600", "15700", "15800", "16000", "16100",
    "16200", "16400", "16500", "16600", "16700", "16800", "16900", "17000",
    "17100", "17300", "17400", "17500", "17600", "17700", "17800", "17900",
    "18000", "18100", "18200", "18300", "18400", "18500", "18600", "18700",
    "18800", "19000", "19100", "19200", "19308", "19400", "19500", "19600",
    "22000", "22100", "22200", "23100", "21000", "21100", "21200", "21300",
    "25100", "25202", "24300", "23800",
    # Chubu
    "95000", "95180", "94000", "93000", "92008", "92009", "91000", "40000",
    "38008", "39008", "50088", "50081", "42008", "42280", "43009", "41008",
    "46000", "45000", "45100", "46100", "46400", "44008", "44400", "47100",
    # Kansai
    "51400", "51000", "52000", "52500", "60082", "60480", "60280", "60682",
    "61200", "53000", "53100", "53200", "53300", "53400", "53500", "53600",
    "54000", "54100", "54200", "54300", "54560", "54600", "55000", "55300",
    "55600", "56000", "56400", "57000", "57700", "59000", "65000", "65100",
    "65200", "65300", "65400", "65500", "66008", "66208", "67009", "63082",
    "63100", "64083",
    # Chugoku & Shikoku
    "68008", "69000", "70000", "71000", "73000", "73200", "73300", "72000",
    "75000", "75300", "77008", "76000", "79000", "78000",
    # Kyushu & Okinawa
    "81000", "81200", "81400", "81500", "81600", "80200", "80308", "83000",
    "84008", "85000", "85280", "86008", "86209", "87000", "88008", "89000",
    "89208", "90000", "90121", "90400"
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
