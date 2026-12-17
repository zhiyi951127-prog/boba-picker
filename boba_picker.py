import random

DRINKS = [
    {"shop": "50嵐", "name": "波霸奶茶", "type": "奶類"},
    {"shop": "迷客夏", "name": "芋頭鮮奶", "type": "奶類"},
    {"shop": "可不可", "name": "熟成紅茶", "type": "茶類"},
    {"shop": "得正", "name": "春烏龍", "type": "茶類"},
    {"shop": "龜記", "name": "紅柚翡翠", "type": "果茶"},
    {"shop": "麻古茶坊", "name": "楊枝甘露", "type": "果茶"},
]

def pick_drink(category=None):
    if category:
        pool = [d for d in DRINKS if d["type"] == category]
        if pool:
            return random.choice(pool)
    return random.choice(DRINKS)

def recommend_sugar_ice(pref_sugar=None):
    sugar = pref_sugar if pref_sugar else random.choice(["無糖", "微糖", "半糖"])
    ice = random.choice(["去冰", "微冰", "少冰"])
    return sugar, ice

if __name__ == "__main__":
    print("=== 手搖飲選擇困難救星 ===")
    cat = input("想喝哪一類？(奶類/茶類/果茶，直接 Enter 隨機)：").strip()
    pref = input("有偏好甜度嗎？(無糖/微糖/半糖，直接 Enter 隨機)：").strip()
    drink = pick_drink(cat if cat else None)
    sugar, ice = recommend_sugar_ice(pref if pref else None)
    print(f"今天推薦你喝：{drink['shop']} 的 {drink['name']} ({sugar} / {ice})！")