"""查询 JQData 可用的期货品种代码"""

from jqdatasdk import *

print("正在登录 JQData...")
auth('17717302029', 'Zhuzicheng24')
print("✓ 登录成功！\n")

# 查询期货品种代码
print("查询国际期货品种（外盘）...")
print("常见代码示例，可以用 get_price() 查询：")

# 尝试获取各个可能的品种数据
symbols_to_try = [
    'CR0',      # 原油（可能代码）
    'SC0',      # 原油（国内）
    'AGX',      # 白银
    'AU0',      # 黄金
    'CL',       # 美原油
    'GC',       # COMEX 黄金
    'IF0',      # 沪深 300
]

for symbol in symbols_to_try:
    try:
        data = get_price(symbol, start_date='2024-12-08', end_date='2024-12-15', frequency='1d')
        print(f"✓ {symbol}: 成功获取 {len(data)} 条数据")
        if len(data) > 0:
            print(f"  示例数据:\n{data.head(2)}\n")
    except Exception as e:
        print(f"✗ {symbol}: {str(e)[:80]}")

print("\n提示：如需了解准确的品种代码，请查看 JoinQuant API 文档或官网。")
