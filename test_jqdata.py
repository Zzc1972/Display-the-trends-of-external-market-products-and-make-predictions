"""测试 JQData 登录和基本功能"""

from jqdatasdk import *

# 登录 JQData
print("正在登录 JQData...")
auth('17717302029', 'Zhuzicheng24')
print("✓ 登录成功！")

# 测试获取数据：原油期货和黄金期货（使用权限范围内的日期）
print("\n正在获取原油期货 (CL00) 的日线数据...")
cl_data = get_price('CL00', start_date='2024-12-08', end_date='2025-03-18', frequency='1d')
print(f"✓ 获取了 {len(cl_data)} 条数据")
print(cl_data.tail())

print("\n正在获取黄金期货 (AU) 的日线数据...")
au_data = get_price('AU', start_date='2024-12-08', end_date='2025-03-18', frequency='1d')
print(f"✓ 获取了 {len(au_data)} 条数据")
print(au_data.tail())

print("\n✓ 所有测试通过！可以开始使用 JQData API")
