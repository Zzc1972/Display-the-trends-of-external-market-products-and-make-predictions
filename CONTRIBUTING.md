# 贡献指南

感谢您对 Commodity Futures Analyzer 的关注！我们欢迎所有形式的贡献。

## 🎯 如何贡献

### 报告 Bug（问题）

1. 检查 [Issue](../../issues) 列表，确保问题尚未被报告
2. 创建新 Issue，包含：
   - 问题的明确描述
   - 复现步骤
   - 预期行为
   - 实际行为
   - Python 版本和操作系统

### 提议新功能

1. 创建 Issue 讨论新功能想法
2. 获得维护者反馈后再开始实现
3. 功能应符合项目的总体目标

### 提交代码

1. **Fork** 此仓库
2. 创建特性分支：`git checkout -b feature/my-feature`
3. 进行更改并提交：`git commit -am 'Add my feature'`
4. 推送到分支：`git push origin feature/my-feature`
5. 提交 **Pull Request**

## 📝 提交规范

### Commit Message 格式

```
<type>: <subject>

<body>

<footer>
```

**Type** 包括：
- `feat`: 新功能
- `fix`: 修复 bug
- `docs`: 文档更新
- `style`: 代码风格改变
- `refactor`: 代码重构
- `test`: 添加或改进测试
- `chore`: 构建、依赖管理等

**示例**：
```
feat: Add support for more commodity types

- Support silver futures (AG)
- Support copper futures (CU)
- Update documentation

Closes #123
```

## 🔒 安全提示

### 敏感信息

- **永远不要** 提交包含凭证的文件
- 检查 `.gitignore` 已包含 `src/config.py`
- 使用 `config.template.py` 作为配置模板

## 📋 开发规范

### 代码风格
- 遵循 [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- 使用有意义的变量名
- 添加必要的注释和文档字符串

### 测试
- 为新功能添加测试（如适用）
- 确保所有现有测试通过

### 文档
- 更新 README 或相关文档
- 为新功能添加使用示例

## 🚀 开发环境设置

```bash
# 克隆您 Fork 的仓库
git clone https://github.com/YOUR_USERNAME/commodity-futures-analyzer.git
cd commodity-futures-analyzer

# 创建虚拟环境
python -m venv .venv
source .venv/bin/activate  # 在 Windows 上使用: .venv\Scripts\activate

# 安装开发依赖
pip install -r requirements.txt

# 复制配置模板
cp src/config.template.py src/config.py

# 编辑 src/config.py，填入您的凭证
# ACCOUNT = "your_phone"
# PASSWORD = "your_password"

# 运行项目
python src/main.py
```

## 📚 项目结构

```
commodity-futures-analyzer/
├── src/                    # 核心代码
├── output/                 # 输出文件
├── tests/                  # 测试文件（未来添加）
├── docs/                   # 详细文档
├── README.md               # 项目说明
├── USAGE.md                # 使用指南
└── requirements.txt        # 依赖清单
```

## ✅ Pull Request 清单

提交 PR 前，请确保：

- [ ] 代码遵循项目风格指南
- [ ] 已添加必要的文档和注释
- [ ] 没有引入敏感信息
- [ ] `.gitignore` 配置正确
- [ ] Commit message 清晰明了
- [ ] PR 描述包含了做了什么和为什么

## 🔄 代码审查流程

1. 维护者会审查您的 PR
2. 可能会要求修改或提出建议
3. 通过所有检查后，PR 会被合并

## ❓ 常见问题

### Q: 我应该从哪个分支创建我的分支？
A: 从 `main` 分支创建。

### Q: 需要遵循哪些测试标准？
A: 目前项目正在建设测试框架。欢迎帮助完善！

### Q: 如何请求功能？
A: 在 Issues 中创建"Feature Request"讨论

## 📞 联系方式

- GitHub Issues：用于报告 bug 和建议功能
- Discussions（如启用）：用于一般讨论

---

感谢您的贡献！🎉

