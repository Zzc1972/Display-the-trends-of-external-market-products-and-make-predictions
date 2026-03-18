"""探索 JQData API 获取主力合约信息、增减仓、乘数等数据"""

from jqdatasdk import *
import pandas as pd

print("登录 JQData...\n")
auth('17717302029', 'Zhuzicheng24')

# 1. 主力合约信息
print("=" * 80)
print("1. 获取主力合约的最新价格和基本信息")
print("=" * 80)

symbols = ['SC9999.XINE', 'AU9999.XSGE']  # 9999 是主力合约代码

for symbol in symbols:
    try:
        df = get_price(symbol, count=5, frequency='1d')
        print(f"\n【{symbol}】最新行情：")
        print(df.tail(1).to_string())
    except Exception as e:
        print(f"获取 {symbol} 失败：{e}")

# 2. 探索查询函数
print("\n\n" + "=" * 80)
print("2. 查询合约信息（包括乘数等）")
print("=" * 80)

for symbol in symbols:
    try:
        # 使用 query 函数尝试获取合约的详细信息
        # 注意：不同函数可能需要不同的参数
        info = get_security_info(symbol)
        print(f"\n【{symbol}】合约信息：")
        print(f"类型：{info}")
    except Exception as e:
        print(f"错误：{e}")

# 3. 尝试获取持仓量信息
print("\n\n" + "=" * 80)
print("3. 获取期货合约的持仓量信息")
print("=" * 80)

try:
    # 尝试使用 get_fundamentals 来获取期货数据
    df = get_fundamentals(
        query(
            stockCodeInfo.name,
            stockCodeInfo.code
        ).filter(
            stockCodeInfo.code == 'SC2503.XINE'
        )
    )
    print(df)
except Exception as e:
    print(f"错误：{e}")

# 4. 期限结构（不同月份合约价格对比）
print("\n\n" + "=" * 80)
print("4. 期限结构 - 对比不同合约月份的价格")
print("=" * 80)

# 原油的不同月份合约
crude_contracts = ['SC2503.XINE', 'SC2504.XINE', 'SC2505.XINE', 'SC2506.XINE']
print("\n原油期限结构（近月合约价格）：")
for contract in crude_contracts:
    try:
        df = get_price(contract, count=1, frequency='1d')
        close = df['close'].iloc[-1]
        print(f"  {contract}: ¥{close:.2f}")
    except Exception as e:
        print(f"  {contract}: 错误 - {e}")
