import random

DRINKS = [
    ("50嵐", "波霸奶茶"),
    ("龜記", "紅柚翡翠"),
    ("可不可", "熟成紅茶"),
    ("迷客夏", "芋頭鮮奶"),
]

def pick_drink():
    return random.choice(DRINKS)

if __name__ == "__main__":
    print("=== 手搖飲選擇困難救星 ===")
    shop, item = pick_drink()
    print(f"今天推薦你喝：{shop} 的 {item}！")
    