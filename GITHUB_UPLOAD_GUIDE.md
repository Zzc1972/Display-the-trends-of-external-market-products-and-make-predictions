# GitHub 上传指南

本文档说明如何安全地将此项目上传到 GitHub。

## ⚠️ 安全检查清单

在上传到 GitHub **之前**，请完成以下检查：

### 1️⃣ 验证敏感文件配置

```bash
# 确认 src/config.py 在 .gitignore 中
grep "src/config.py" .gitignore

# 输出应该显示
# src/config.py          # DO NOT COMMIT - contains credentials
```

### 2️⃣ 清理本地仓库

```bash
# 确保 src/config.py 不会被提交
git rm --cached src/config.py  # 如果已经被追踪，移除追踪
```

### 3️⃣ 检查即将上传的文件

```bash
# 查看将要提交的文件
git status

# 查看详细信息
git diff --cached

# 重要：确保 src/config.py 不在列表中
```

## 📝 上传步骤

### 方法 1：使用 GitHub 网页界面

1. 访问 [GitHub](https://github.com/new) 创建新仓库
2. 仓库名称：`commodity-futures-analyzer`（或其他名称）
3. 描述：`Commodity futures data visualization and forecasting system`
4. 选择 Public 或 Private
5. **不要** 初始化 README（我们已有）
6. 点击 "Create repository"

### 方法 2：本地初始化并推送（推荐）

```bash
# 进入项目目录
cd c:\Users\13765\Desktop\新建文件夹\ \(2\)

# 初始化 Git 仓库
git init

# 添加所有文件（.gitignore 会自动排除敏感文件）
git add .

# 验证 src/config.py 是否被排除
git status  # src/config.py 不应该出现在这里

# 创建首次提交
git commit -m "Initial commit: Commodity futures analyzer"

# 添加远程仓库
git remote add origin https://github.com/YOUR_USERNAME/commodity-futures-analyzer.git

# 推送到 GitHub
git branch -M main
git push -u origin main
```

## 🔐 安全最佳实践

### ✅ 应该上传的文件
- ✅ 所有 `.py` 代码文件（除了 `config.py`）
- ✅ 所有文档 (`.md` 文件)
- ✅ `requirements.txt`（依赖列表）
- ✅ `.gitignore`（Git 配置）
- ✅ `config.template.py`（配置模板）

### ❌ 不应该上传的文件
- ❌ `src/config.py`（真实账户信息）
- ❌ `.venv/` 或其他虚拟环境
- ❌ `__pycache__/` 和 `.pyc` 文件
- ❌ `.env` 或其他本地环境文件
- ❌ 个人隐私相关的文件

### 验证敏感信息

上传前，再次检查：

```bash
# 查看所有计划提交的文件内容
git diff --cached | grep -i "password\|token\|api"

# 输出应该为空，否则有泄露风险！
```

## 📋 提交信息建议

### 首次提交
```
Initial commit: Commodity futures analyzer

- Data retrieval from JoinQuant API
- Real-time price and term structure display
- Volume tracking and position analysis
- Trend visualization and forecast
- Complete documentation
```

### 后续提交示例
```
Add feature: Support for more commodity types
```

## 🔄 后续维护

### 定期检查
```bash
# 确保 config.py 不被追踪
git ls-files | grep config.py  # 应该返回空

# 查看 GitHub 上的文件列表
# 确保没有敏感信息被暴露
```

### 如果误提交了敏感信息

**立即采取行动**（即使已推送到 GitHub）：

```bash
# 删除历史记录中的敏感文件
git rm --cached src/config.py
git commit -m "Remove sensitive config file"
git push

# 更改所有凭证（如果已暴露）
# 在聚宽平台更改密码
# 考虑使用 BFG Repo-Cleaner 清理历史记录
```

## 📞 常见问题

### Q: 我能上传 output/ 目录吗？
A: 可以，但不必要。建议：
- 可以上传几个示例输出文件作为 demo
- 但不需要上传所有输出

### Q: 我能上传 .venv/ 目录吗？
A: 不需要。已在 `.gitignore` 中排除。用户需要时会运行 `pip install -r requirements.txt` 创建虚拟环境。

### Q: 如果我将 config.py 上传到 GitHub 怎么办？
A: 
1. 立即更改聚宽账户密码
2. 从 GitHub 历史记录中移除该文件
3. 参考上面的"误提交敏感信息"部分

### Q: 别人 Fork 我的项目时会得到 config.py 吗？
A: 不会，因为它在 `.gitignore` 中。

---

## ✅ 上传前最终检查清单

- [ ] 已创建 `src/config.template.py`（配置模板）
- [ ] 已删除 `src/config.py` 中的真实凭证
- [ ] `.gitignore` 包含 `src/config.py`
- [ ] 运行 `git status` 确保 `config.py` 不在列表中
- [ ] 已更新 README 中的配置说明
- [ ] 已创建 GitHub 仓库
- [ ] 已初始化本地 Git 仓库
- [ ] 已完成首次提交和推送

## 🎉 上传完成后

1. 在 GitHub 仓库中添加描述和标签
2. 可选：启用 GitHub Pages 展示项目
3. 可选：添加 GitHub Actions 进行自动化测试
4. 邀请他人 Star ⭐ 和贡献代码

---

祝您上传顺利！

