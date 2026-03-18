# Commodity Futures Analyzer

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> 展示外盘期货品种（原油、黄金等）走势、期限结构、增减仓信息，并进行价格预测的完整系统

## 🎯 项目特性

- ✅ **实时数据获取**：通过聚宽（JoinQuant）数据接口获取期货行情
- ✅ **完整的品种信息**：展示最新价、增减仓、合约乘数、期限结构
- ✅ **走势可视化**：生成高质量的价格走势图表  
- ✅ **智能预测**：使用机器学习模型进行价格预测
- ✅ **多品种支持**：支持原油、黄金等多种期货品种
- ✅ **灵活配置**：易于扩展和自定义

## 📊 功能演示

### 获取的数据示例

```
Commodity: SC2505.XINE (Crude Oil Futures - May 2025)
================================================================================

[Latest Price]
  Date: 2025-03-18 00:00:00
  Open: 525.00
  High: 526.70
  Low: 520.30
  Close: 526.20
  Volume: 80382

[Volume Change - Proxy for Position Change]
  Change: +6726 (+9.13%)

[Term Structure (Near-term Contract Prices)]
  SC2504.XINE: 524.60
  SC2505.XINE: 526.20
  SC2506.XINE: 522.00
  SC2507.XINE: 518.60

[Contract Info]
  Exchange: Shanghai International Energy Exchange
  Commodity: Domestic Crude Oil Futures
  Multiplier: 1000 barrels/lot
  Min. Price Movement: 0.1 yuan/barrel
```

## 🚀 快速开始

### 1️⃣ 环境配置

```bash
# 克隆项目
git clone https://github.com/your-username/commodity-futures-analyzer.git
cd commodity-futures-analyzer

# 安装依赖
pip install -r requirements.txt
```

### 2️⃣ 配置账户

编辑 `src/config.py`，填入您的聚宽账户信息：

```python
ACCOUNT = "YOUR_PHONE_NUMBER"    # 用您的手机号替换
PASSWORD = "YOUR_PASSWORD"       # 用您的登录密码替换
```

### 3️⃣ 运行程序

```bash
python src/main.py
```

程序将自动：
- 登录聚宽平台  
- 获取指定品种的历史行情
- 生成走势图表
- 输出品种信息汇总
- 保存原始数据和预测结果

## 📁 项目结构

```
commodity-futures-analyzer/
├── .github/
│   └── copilot-instructions.md     # Copilot 配置文件
├── src/
│   ├── main.py                     # 主程序
│   ├── config.py                   # 配置文件
│   └── joinquant_client.py         # JoinQuant API 客户端（备用）
├── output/                         # 输出目录
│   ├── *.csv                       # 行情数据和预测结果
│   └── *.png                       # 走势图
├── README.md                       # 项目说明
├── USAGE.md                        # 详细使用指南
├── requirements.txt                # Python 依赖
├── setup_check.py                  # 环境检查脚本
├── .gitignore                      # Git 忽略配置
└── LICENSE                         # MIT 许可证
```

## 🔧 配置选项

### 修改品种代码

在 `src/config.py` 中更改 `DEFAULT_SYMBOLS`：

```python
DEFAULT_SYMBOLS = [
    "SC2505.XINE",  # 原油期货 2025年5月合约
    "AU2506.XSGE",  # 黄金期货 2025年6月合约
]
```

### 修改日期范围

```python
START_DATE = "2024-12-08"
END_DATE = "2025-03-18"
```

## 📈 支持的品种

### 原油期货（XINE - Shanghai International Energy Exchange）

```
代码格式：SC[年月].XINE
例如：SC2505.XINE (May 2025)

关键参数：
- 交易单位：1000 桶/手
- 最小变动价位：0.1 元/桶
```

### 黄金期货（XSGE - Shanghai Futures Exchange）

```
代码格式：AU[年月].XSGE
例如：AU2506.XSGE (June 2025)

关键参数：
- 交易单位：1000 克/手
- 最小变动价位：0.05 元/克
```

## 📚 技术栈

| 组件 | 版本 | 用途 |
|------|------|------|
| Python | 3.8+ | 编程语言 |
| jqdatasdk | 1.8.0+ | 数据接口 |
| pandas | 2.0+ | 数据处理 |
| matplotlib | 3.8+ | 数据可视化 |
| scikit-learn | 1.3+ | 机器学习 |
| numpy | 1.24+ | 数值计算 |

## 🔐 数据来源

数据完全来自 [聚宽（JoinQuant）](https://www.joinquant.com/) 平台的官方 API。

- [API 文档](https://www.joinquant.com/help/api/doc?name=JQDatadoc&id=9903)
- [官方网站](https://www.joinquant.com/)

## ⚠️ 重要说明

1. **账户配置**：需要聚宽账户，可在官网免费注册
2. **权限限制**：不同账户类型有不同的数据权限范围  
3. **预测准确性**：使用简单线性回归，仅供参考
4. **投资免责**：本项目不提供投资建议，请谨慎投资

## ❓ 常见问题

### Q: 如何获取聚宽账户？
A: 访问 https://www.joinquant.com/，输入手机号注册即可。

### Q: 登录失败怎么办？
A: 检查以下几点：
- 账户信息是否正确（手机号和密码）
- 网络连接是否正常
- 在聚宽官网能否成功登录

### Q: 如何更新数据？
A: 简单地重新运行 `python src/main.py` 即可，新数据会覆盖旧数据。

### Q: 支持其他品种吗？
A: 支持！在 `config.py` 中添加其他期货代码即可，只要聚宽平台有该品种的数据。

## 🤝 贡献指南

欢迎提交 Issue 或 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 联系方式

- GitHub Issues：https://github.com/your-username/commodity-futures-analyzer/issues
- 邮箱：your.email@example.com

---

## 🌟 项目演进路线

**已完成**：
- [x] 基础数据获取
- [x] 走势图绘制
- [x] 期限结构展示
- [x] 增减仓追踪
- [x] 基础价格预测

**计划中**：
- [ ] 多时间周期支持（1h, 4h 等）
- [ ] 技术指标计算（MA, RSI, MACD 等）
- [ ] 高级预测模型（ARIMA, Prophet, LSTM）
- [ ] 交互式 Web 界面
- [ ] 定时自动更新数据
- [ ] 告警功能

---

**⭐ 如果这个项目对您有帮助，请 Star 支持！**
