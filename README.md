# 睦康AI应用场景评选 — 部署指南

## 效果预览

扫码或点链接进入 → 看所有场景 → 投票 → 新增场景 → 实时排行

## 部署步骤（10分钟完成，全程不需要安装任何软件）

### 第一步：上传代码到 GitHub（网页操作，3分钟）

1. 打开 https://github.com ，登录（没账号就注册，邮箱注册即可）
2. 点右上角 **+ → New repository**
3. **Repository name** 填 `mukang-ai-vote`，下方选 **Public**，点 **Create repository**（不用勾选任何其他选项）
4. 新页面点 **uploading an existing file**，把本文件夹里的 3 个文件拖进去：
   - `app.py`
   - `templates/index.html`
   - `requirements.txt`
5. 点 **Commit changes**，仓库就建好了

### 第二步：注册 Render.com 并部署（5分钟）

1. 打开 https://render.com
2. 点 **Get Started** → 用 **GitHub 账号登录**（推荐，点 GitHub 按钮就行）
3. 登录后点 **New → Blueprint**
4. 点 **Connect a GitHub Repository** → 在搜索框搜 `mukang-ai-vote` → 点连接
5. 点 **Apply** → 不需要改任何配置 → 等待部署
6. 看到绿色 **Live** 状态后，页面顶部会出现一个 URL，类似：
   `https://mukang-ai-vote.onrender.com`
   **把这个链接复制下来**

### 第三步：发群里

把上面的链接直接发到「AI改革社群」微信群里，
也可以用 https://cli.im 或百度翻译的二维码工具生成二维码一起发。

---

## 功能说明

- **每个人**凭浏览器 localStorage 身份，只能对每个场景投 1 票
- 新增场景后自动进入投票池
- 排行实时刷新
- 免费版 Render.com 有休眠机制（15分钟无访问会休眠），唤醒需30秒，再次访问会自动唤醒

## 预置场景（可删）

1. AI开发医疗表单
2. AI建立表结构知识库
3. AI自动写周报
4. AI分析CRM回款数据
5. AI生成项目建议书/投标文档
6. AI整理会议纪要
