# 使用指南

## 1. 初始化项目

### 安装 Python 3.8+

确保您已安装 Python 3.8 或更新版本。

### 克隆项目并安装依赖

```bash
git clone https://github.com/username/commodity-futures-analyzer.git
cd commodity-futures-analyzer
pip install -r requirements.txt
```

## 2. 配置账户

### ⚠️ 重要：保护您的凭证

**DO NOT commit `src/config.py` to GitHub!** 它包含您的真实账户信息。

### 创建本地配置文件

1. **复制模板文件**：
   ```bash
   cp src/config.template.py src/config.py
   ```

2. **编辑 `src/config.py`**，填入您的聚宽账户信息：
   ```python
   ACCOUNT = "YOUR_PHONE_NUMBER"    # 替换为您的手机号
   PASSWORD = "YOUR_PASSWORD"       # 替换为您的登录密码
   ```

3. **验证文件不会被提交**：
   ```bash
   # 检查 src/config.py 是否在 .gitignore 中
   cat .gitignore | grep "config.py"
   ```

### 获取聚宽账户

1. 访问 [聚宽官网](https://www.joinquant.com/)
2. 注册账户（使用手机号）
3. 设置登录密码

### 推荐做法（适用于 CI/CD）

根据环境变量配置（可选）：

```python
import os

ACCOUNT = os.environ.get('JQDATA_ACCOUNT', 'YOUR_PHONE_NUMBER')
PASSWORD = os.environ.get('JQDATA_PASSWORD', 'YOUR_PASSWORD')
```

## 3. 运行程序

### 基本用法

```bash
python src/main.py
```

### 自定义品种和日期

编辑 `src/config.py`：

```python
# 修改这些变量
DEFAULT_SYMBOLS = ["SC2505.XINE", "AU2506.XSGE"]
START_DATE = "2024-12-08"
END_DATE = "2025-03-18"
```

## 4. 输出文件

程序执行后，`output/` 目录会生成以下文件：

| 文件名 | 说明 | 例子 |
|-------|------|------|
| `{symbol}_raw.csv` | 原始行情数据 | `SC2505.XINE_raw.csv` |
| `{symbol}_close.png` | 收盘价走势图 | `SC2505.XINE_close.png` |
| `{symbol}_forecast.csv` | 价格预测结果 | `SC2505.XINE_forecast.csv` |

### 数据示例

**原始行情 CSV 格式**：
```
,open,close,high,low,volume,money
2024-12-09,517.0,520.5,520.8,515.0,3808.0,1971970100.0
2024-12-10,522.9,521.8,526.8,520.3,4273.0,2236867300.0
```

**预测结果 CSV 格式**：
```
date,predicted_close
2025-03-01,613.88
2025-03-02,614.72
```

## 5. 品种代码参考

### 国内期货

#### 原油期货（上海国际能源交易中心）

```
SC2503.XINE  - 2025年3月合约
SC2504.XINE  - 2025年4月合约
SC2505.XINE  - 2025年5月合约
SC2506.XINE  - 2025年6月合约
SC2507.XINE  - 2025年7月合约
```

参数说明：
- 交易所：XINE（上海国际能源交易中心）
- 合约乘数：1000 桶/手
- 最小变动价位：0.1 元/桶

#### 黄金期货（上海期货交易所）

```
AU2503.XSGE  - 2025年3月合约
AU2504.XSGE  - 2025年4月合约
AU2505.XSGE  - 2025年5月合约
AU2506.XSGE  - 2025年6月合约
AU2507.XSGE  - 2025年7月合约
```

参数说明：
- 交易所：XSGE（上海期货交易所）
- 合约乘数：1000 克/手
- 最小变动价位：0.05 元/克

## 6. 常见问题

### Q: 登录失败怎么办？

**A**: 
1. 确认账户信息正确（手机号和密码）
2. 检查网络连接
3. 尝试在聚宽官网直接登录，确认账户有效

### Q: 获取数据时报错"权限不足"

**A**:
1. 您的账户可能未购买数据套餐
2. 请登录聚宽平台，在"我的 API"中查看权限范围
3. 确保 `START_DATE` 和 `END_DATE` 在许可范围内

### Q: 如何添加新的品种？

**A**: 在 `src/config.py` 中的 `DEFAULT_SYMBOLS` 列表添加品种代码：

```python
DEFAULT_SYMBOLS = ["SC2505.XINE", "AU2506.XSGE", "AG2505.XSGE"]  # 添加白银
```

### Q: 图表显示中文乱码

**A**: 这是 matplotlib 在 Windows 上的常见问题。已在代码中使用英文标题，乱码信息可以忽略。

### Q: 预测结果不准确

**A**: 当前使用简单的线性回归模型。建议：
1. 使用更多历史数据（增加 `count` 参数）
2. 尝试更复杂的模型（ARIMA、LSTM）
3. 考虑多因素特征工程

## 7. 开发建议

### 扩展功能

- [ ] 支持多时间周期（1小时、4小时、日线等）
- [ ] 添加技术指标计算（MA、RSI、MACD 等）
- [ ] 实现更复杂的预测模型（ARIMA、Prophet 等）
- [ ] 生成交互式图表（Plotly）
- [ ] 定时自动更新数据

### 改进性能

- 缓存已获取的数据
- 并行获取多个品种的数据
- 优化大数据量的处理

## 8. 支持与联系

如有问题，欢迎：
- 提交 GitHub Issue
- 发送邮件至项目维护者
- 提交 Pull Request 贡献代码

---

祝您使用愉快！
