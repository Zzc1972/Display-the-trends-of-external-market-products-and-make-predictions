"""
配置文件模板 - 复制此文件为 config.py 并填入您的信息

DO NOT commit config.py to GitHub - it contains sensitive credentials!
复制此文件为 config.py 并填入您的聚宽账户信息，但不要提交到 GitHub！
"""

# JoinQuant 账户信息
ACCOUNT = "YOUR_PHONE_NUMBER"    # 用您的手机号替换
PASSWORD = "YOUR_PASSWORD"       # 用您的登录密码替换

# 默认获取的品种代码
# - 原油（SC 合约，使用活跃合约）："SC2505.XINE" 等
# - 黄金（AU 合约，使用活跃合约）："AU2506.XSGE" 等
# 注：可根据最新的主力合约月份调整
DEFAULT_SYMBOLS = ["SC2505.XINE", "AU2506.XSGE"]

# 获取数据的起止日期 (账户权限: 2024-12-08 至 2025-12-15)
START_DATE = "2024-12-08"
END_DATE = "2025-03-18"
