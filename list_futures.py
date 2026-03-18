"""列出 JQData 支持的期货品种"""

from jqdatasdk import *
import pandas as pd

print("正在登录 JQData...")
auth('17717302029', 'Zhuzicheng24')
print("登录成功！\n")

# 获取所有期货品种
print("获取所有期货品种...")
futures = get_all_securities(types=['futures'], date=None)
print(f"总共找到 {len(futures)} 个期货品种\n")

# 过滤包含 "原油"、"黄金"、"白银" 等关键词的品种
keywords = ['原油', '黄金', '白银', 'oil', 'gold', 'silver', 'crude']
print("包含【原油、黄金、白银】等关键词的品种：")
print("-" * 100)

for kw in keywords:
    matching = futures[futures['display_name'].str.contains(kw, case=False, na=False)]
    if len(matching) > 0:
        print(f"\n关键词: {kw}")
        for code in matching.index:
            print(f"  代码: {code:12} | 名称: {matching.loc[code, 'display_name']:20}")

# 只显示最近 5 年（包含 start_date 在 2020 年之后的品种）
print("\n\n最近 5 年的原油、黄金、白银品种（仅显示活跃品种）：")
print("-" * 100)
recent = futures[futures['start_date'] > '2020-01-01']
for kw in ['原油', '黄金', '白银']:
    matching = recent[recent['display_name'].str.contains(kw, case=False, na=False)]
    if len(matching) > 0:
        print(f"\n{kw}品种：")
        for code in matching.index[:10]:  # 最多显示 10 个
            row = matching.loc[code]
            print(f"  代码: {code:12} | 名称: {row['display_name']:30} | 上市: {row['start_date']}")
