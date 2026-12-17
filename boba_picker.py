import random

DRINKS = [
    {"shop": "50嵐", "name": "波霸奶茶", "type": "奶類"},
    {"shop": "迷客夏", "name": "芋頭鮮奶", "type": "奶類"},
    {"shop": "可不可", "name": "熟成紅茶", "type": "茶類"},
    {"shop": "得正", "name": "春烏龍", "type": "茶類"},
    {"shop": "龜記", "name": "紅柚翡翠", "type": "果茶"},
    {"shop": "麻古茶坊", "name": "楊枝甘露", "type": "果茶"},
]

VALID_SUGAR = ["無糖", "微糖", "半糖", "少糖", "全糖"]

def pick_drink(category=None):
    if category:
        pool = [d for d in DRINKS if d["type"] == category]
        if pool:
            return random.choice(pool)
    return random.choice(DRINKS)

def recommend_sugar_ice(pref_sugar=None):
    if pref_sugar in VALID_SUGAR:
        sugar = pref_sugar
    else:
        sugar = random.choice(["無糖", "微糖", "半糖"])
    ice = random.choice(["去冰", "微冰", "少冰"])
    return sugar, ice

if __name__ == "__main__":
    print("=== 手搖飲選擇困難救星 ===")
    add_new = input("要新增一筆口袋名單嗎？(y/n)：").strip().lower()
    if add_new == "y":
        shop = input("店家名稱：").strip()
        name = input("飲料名稱：").strip()
        dtype = input("類型(奶類/茶類/果茶)：").strip()
        if shop and name:
            DRINKS.append({"shop": shop, "name": name, "type": dtype or "其他"})
            print(f"已加入：{shop} - {name}")

    cat = input("想喝哪一類？(奶類/茶類/果茶，直接 Enter 隨機)：").strip()
    pref = input("有偏好甜度嗎？(無糖/微糖/半糖/少糖/全糖，直接 Enter 隨機)：").strip()
    drink = pick_drink(cat if cat else None)
    sugar, ice = recommend_sugar_ice(pref if pref else None)
    print("\n" + "=" * 30)
    print(f"  店家：{drink['shop']}")
    print(f"  品項：{drink['name']} ({drink['type']})")
    print(f"  建議：{sugar} / {ice}")
    print("=" * 30 + "\n")