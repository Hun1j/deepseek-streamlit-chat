# DeepSeek Streamlit Chat · AI 对话助手

基于 Streamlit + DeepSeek API 的网页版多会话 AI 聊天应用，支持流式输出与会话持久化。

## 功能

- **连续对话**：保留上下文，模型能记住前面聊过的内容
- **流式输出**：回复像打字一样逐字出现，不用干等
- **多会话管理**：新建、切换、删除会话，侧边栏一目了然
- **本地持久化**：会话存成 JSON，关掉程序重开还在
- **角色定制**：可设置 AI 名称与性格设定

## 技术栈

`Python 3.13` · `Streamlit` · `DeepSeek API`（OpenAI SDK）· `JSON` 文件持久化

## 快速开始

**1. 克隆仓库**

```bash
git clone https://github.com/Hun1j/deepseek-streamlit-chat.git
cd deepseek-streamlit-chat
```

**2. 安装依赖**

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

**3. 配置 API 密钥**

复制 `.env.example` 为 `.env`，填入你自己的 DeepSeek API Key：

```
DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxx
```

Key 可在 [DeepSeek 开放平台](https://platform.deepseek.com) 申请。

**4. 启动**

```bash
streamlit run app.py
```

浏览器访问 `http://localhost:8501`。

## 项目结构

```
.
├── app.py              # 主程序：页面、会话管理、模型调用
├── requirements.txt    # 依赖
├── .env.example        # 环境变量模板
├── .gitignore
├── README.md
└── session/            # 会话记录（自动生成，不提交）
```

## 注意事项

- `.env` 存放密钥，**已被 `.gitignore` 排除，请勿提交**
- 会话数据保存在 `session/` 目录，同样不纳入版本控制
- 若密钥不慎泄露，请立即在开放平台吊销并重新生成
