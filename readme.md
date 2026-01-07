# 🤖 AI 翻译助手（FastAPI + HTML）

这是一个**简单、清晰、可直接运行**的 AI 翻译助手示例项目，包含：

- ✅ 后端：`FastAPI` 提供翻译接口
- ✅ 前端：`HTML + JavaScript` 简单页面
- ✅ 翻译能力：调用大模型 API（需自行填写 `API Key`）

非常适合：
- 课程设计 / 实验项目
- AI 应用 Demo
- 前后端分离练习

---

## 📁 项目结构

```
.
├── main.py        # 后端服务（FastAPI）
├── index.html    # 前端页面
└── README.md     # 项目说明（本文件）
```

---

## ⚙️ 环境要求

- Python >= 3.9
- 已安装 pip

### 依赖库

```bash
pip install fastapi uvicorn pydantic langchain langchain-openai
```

> 如果你不使用 LangChain，也可以改为 OpenAI 官方 SDK，逻辑不变。

---

## 🔑 API Key 配置（非常重要）

请打开 `main.py`，找到如下代码位置：

```python
llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key="YOUR_API_KEY",  # ← 替换为你自己的 API Key
    temperature=0
)
```

⚠️ **请务必将 `YOUR_API_KEY` 替换为你自己的 Key**，否则无法正常调用大模型。

> 建议：实际项目中可使用环境变量方式存储 Key，避免明文写入代码。

---

## ▶️ 后端启动方式

在项目根目录下执行：

```bash
python main.py
```

启动成功后，后端地址为：

```
http://127.0.0.1:8000
```

API 文档（Swagger）：

```
http://127.0.0.1:8000/docs
```

---

## 🌐 前端使用方式

1. 直接用浏览器打开 `index.html`
2. 输入要翻译的文本
3. 选择目标语言
4. 点击【翻译】即可看到结果

前端会通过 HTTP 请求调用后端接口：

```http
POST /translate
```

---

## 🔁 接口说明

### 请求地址

```
POST /translate
```

### 请求示例（JSON）

```json
{
  "text": "Hello world",
  "target_lang": "zh"
}
```

### 返回示例

```json
{
  "translated_text": "你好，世界"
}
```

---

## 🚀 可扩展方向

- 🔹 接入其他大模型（通义千问 / 智谱 GLM / 本地模型）
- 🔹 增加语言自动识别
- 🔹 支持批量翻译
- 🔹 前端改为 Vue / React
- 🔹 使用 Docker 一键部署

---

## 📌 注意事项

- 本项目为示例项目，请勿直接将 API Key 上传至公共仓库
- 如果出现浏览器请求失败，请确认后端已启动且端口一致

---

## 📄 License

本项目仅用于学习与研究用途。

