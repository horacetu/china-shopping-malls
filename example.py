"""比较各城市商场的平均规模，以及各省商场里的餐饮占比。只用 Python 标准库。"""
import csv

def load(name):
    with open(f"data/{name}", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

cities = [r for r in load("cities.csv") if int(r["商场数"]) >= 100]
cities.sort(key=lambda r: int(r["场内门店"]) / int(r["商场数"]), reverse=True)
print("商场超过 100 家的城市里，平均每家商场门店数最多的 5 个")
for r in cities[:5]:
    print(f'{r["城市"]}  平均 {int(r["场内门店"]) / int(r["商场数"]):.0f} 家  商场 {r["商场数"]} 家')

provinces = load("provinces.csv")
provinces.sort(key=lambda r: int(r["美食"]) / int(r["场内门店"]), reverse=True)
print("\n商场里餐饮门店占比最高的 5 个省份")
for r in provinces[:5]:
    print(f'{r["省份"]}  {int(r["美食"]) / int(r["场内门店"]):.1%}')
