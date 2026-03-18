# 外盘品种走势展示与预测系统

展示外盘期货品种（如原油、黄金等）的走势、期限结构、增减仓信息，并进行价格预测。

## 功能特性

✅ **数据获取**：通过聚宽（JoinQuant）数据接口获取期货行情

✅ **价格展示**：显示品种最新的开盘价、最高价、最低价、收盘价等关键指标

✅ **增减仓追踪**：基于成交量变化的增减仓水平监测

✅ **期限结构分析**：对比不同月份合约的价格，展示期货的期限结构特征

✅ **合约信息**：显示交易所、品种类型、合约乘数、最小变动价位等重要合约参数

✅ **走势绘图**：生成收盘价走势图表

✅ **价格预测**：使用线性回归模型进行简单的价格预测

## 项目结构

```
.
├── README.md                 # 项目说明
├── requirements.txt          # Python 依赖清单
├── src/
│   ├── main.py              # 主程序
│   ├── config.py            # 配置文件（账户、品种、日期范围）
│   └── joinquant_client.py  # JoinQuant API 客户端（备用）
├── output/                  # 程序输出目录
│   ├── *_raw.csv            # 原始行情数据
│   ├── *_close.png          # 走势图表
│   └── *_forecast.csv       # 价格预测结果
└── .github/
    └── copilot-instructions.md  # Copilot 配置
```

## 快速开始

### 1. 环境配置

```bash
# 克隆项目
git clone <repo-url>
cd <project-dir>

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置账户

⚠️ **安全提示**：`src/config.py` 包含敏感信息，已添加到 `.gitignore`

```bash
# 从模板创建本地配置
cp src/config.template.py src/config.py

# 编辑 src/config.py，填入您的聚宽账户信息
# ACCOUNT = "YOUR_PHONE_NUMBER"
# PASSWORD = "YOUR_PASSWORD"
```

**重要**：
- ❌ 不要将包含真实凭证的 `src/config.py` 提交到 GitHub
- ✅ 使用 `src/config.template.py` 作为模板分享默认配置
- ✅ `.gitignore` 已自动排除 `src/config.py`

### 3. 运行程序

```bash
python src/main.py
```

程序会：
- 登录聚宽数据平台
- 获取指定品种的历史行情
- 生成走势图表
- 输出完整的品种信息汇总（价格、增减仓、期限结构等）
- 保存原始数据和预测结果到 `output/` 目录

## 示例输出

```
================================================================================
Commodity: SC2505.XINE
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

## API 数据来源

数据通过[聚宽（JoinQuant）](https://www.joinquant.com/) 数据平台获取，文档参考：
- [JQData 数据接口文档](https://www.joinquant.com/help/api/doc?name=JQDatadoc&id=9903)

## 支持的品种

### 原油期货（上海国际能源交易中心）
- 代码：`SC*.XINE`
- 合约乘数：1000 桶/手
- 例如：`SC2505.XINE`（2025年5月合约）

### 黄金期货（上海期货交易所）
- 代码：`AU*.XSGE`
- 合约乘数：1000 克/手
- 例如：`AU2506.XSGE`（2025年6月合约）

## 定制品种

在 `src/config.py` 中修改 `DEFAULT_SYMBOLS` 列表：

```python
DEFAULT_SYMBOLS = ["SC2505.XINE", "AU2506.XSGE"]  # 添加更多品种代码
```

## 限制条件

- 聚宽账户权限限制了可获取的历史数据范围
- 线性回归预测仅用于演示，实际投资决策请参考专业分析
- 此项目仅供学习和研究使用，不提供投资建议

## 技术栈

- **Python 3.13+**
- **jqdatasdk**：聚宽数据接口 Python SDK
- **pandas**：数据处理和分析
- **matplotlib**：数据可视化
- **scikit-learn**：机器学习（线性回归）
- **requests**：HTTP 请求库

## 许可证

MIT License

## 贡献

欢迎提交 Issue 或 Pull Request！

---

## 常见问题

### Q: 如何获取聚宽账户？
A: 访问 [聚宽官网](https://www.joinquant.com/) 注册账户。

### Q: 程序报错"权限不足"是什么意思？
A: 您的聚宽账户权限可能受限，或需要购买数据套餐。请在聚宽平台检查账户设置。

### Q: 如何修改数据获取日期范围？
A: 在 `src/config.py` 中修改 `START_DATE` 和 `END_DATE`。

### Q: 预测结果准确性如何？
A: 当前使用简单线性回归，准确性有限。建议使用更复杂的时间序列模型（如 ARIMA、LSTM）以获得更好的预测效果。
