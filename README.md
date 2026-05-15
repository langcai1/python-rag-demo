# Python RAG Demo：智慧路灯企业知识库问答系统

## 1. 项目简介

本项目是一个基于 Python + FastAPI 实现的 RAG 知识库问答 Demo，知识库内容来自“智慧路灯数字孪生管理平台”的项目文档，涵盖平台总览、使用说明、设备管理、告警处理、能耗分析、Cesium 地图排障、后端接口、部署运维和 FAQ 等内容。

**本项目用于模拟企业知识库问答系统的 RAG 底层流程，包含文档加载、文本切分、Embedding、向量检索、Prompt 组装和 LLM 生成。**

项目目标不是做一个完整的商业化知识库平台，而是通过代码方式展示 RAG 的核心实现流程，证明对 Dify、LangChain、企业知识库问答系统背后底层原理的理解。

---

## 2. 项目特点

- 使用 FastAPI 提供后端接口
- 使用 Markdown 作为企业知识库文档
- 支持读取 `data/` 目录下的多份 Markdown 文件
- 支持按段落和长度切分 Chunk
- 使用通义 Embedding 模型生成文本向量
- 使用 Chroma 作为本地向量数据库
- 支持 TopK 语义检索
- 支持将检索结果注入 Prompt
- 使用 DeepSeek 生成最终自然语言回答
- 返回 `answer` 和 `sources`，支持答案来源追踪

---

## 3. 技术栈

| 类型 | 技术 |
|---|---|
| Web 框架 | FastAPI |
| Python 版本 | Python 3.13 |
| 配置管理 | python-dotenv |
| LLM 调用 | OpenAI SDK 兼容接口 |
| 聊天模型 | DeepSeek |
| Embedding 模型 | 通义 `text-embedding-v4` |
| 向量数据库 | Chroma |
| 文档格式 | Markdown |
| 接口文档 | FastAPI Swagger UI |

---

## 4. 项目结构

```text
python-rag-demo/
│
├─ app/
│  ├─ main.py                         # FastAPI 入口
│  ├─ config.py                       # 环境变量配置
│  ├─ schemas.py                      # 请求和响应结构
│  └─ services/
│     ├─ document_service.py          # 文档读取和切分
│     ├─ embedding_service.py         # Embedding 调用
│     ├─ vector_store_service.py      # Chroma 向量库操作
│     ├─ llm_service.py               # LLM 调用
│     └─ rag_service.py               # RAG 查询流程
│
├─ data/
│  ├─ 01_平台总览与功能模块.md
│  ├─ 02_平台使用说明.md
│  ├─ 03_设备管理与运维排查.md
│  ├─ 04_告警中心与处理流程.md
│  ├─ 05_能耗分析说明.md
│  ├─ 06_Cesium地图与GeoServer排障.md
│  ├─ 07_后端接口与数据字段.md
│  ├─ 08_部署运维与常见问题.md
│  └─ 09_常见问题FAQ.md
│
├─ scripts/
│  ├─ test_day2.py                    # 测试文档切分
│  ├─ ingest.py                       # 文档入库脚本
│  ├─ test_search.py                  # 测试向量检索
│  └─ test_day4.py                    # 测试完整 RAG 查询
│
├─ storage/
│  └─ chroma/                         # Chroma 本地向量库
│
├─ assets/                            # README 截图目录
├─ .env.example
├─ .gitignore
├─ requirements.txt
└─ README.md
```

---

## 5. RAG 流程图

```mermaid
flowchart TD
    A[Markdown 企业知识库文档] --> B[读取 data 目录]
    B --> C[文本切分 Chunk]
    C --> D[调用 Embedding API]
    D --> E[存入 Chroma 向量库]

    F[用户问题] --> G[问题转 Embedding]
    G --> H[Chroma TopK 向量检索]
    H --> I[获取相关 Chunk]
    I --> J[组装 Prompt 上下文]
    J --> K[调用 LLM]
    K --> L[返回 answer + sources]
```

---

## 6. 环境变量配置

项目根目录创建 `.env`：

```env
APP_NAME=Python RAG Demo
APP_ENV=dev

LLM_API_KEY=your_deepseek_api_key
LLM_BASE_URL=https://api.deepseek.com
LLM_MODEL=deepseek-v4-pro

EMBEDDING_API_KEY=your_dashscope_api_key
EMBEDDING_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
EMBEDDING_MODEL=text-embedding-v4

CHROMA_PATH=storage/chroma
CHROMA_COLLECTION=street_lamp_docs
```

注意：

- `.env` 不要上传 GitHub。
- API Key、数据库密码、服务器密码等敏感信息不能放入知识库文档。
- `.env.example` 可以上传，用于说明需要哪些配置项。

---

## 7. 安装依赖

创建虚拟环境：

```bash
python -m venv .venv
```

Windows PowerShell 激活虚拟环境：

```bash
.\.venv\Scripts\Activate.ps1
```

安装依赖：

```bash
pip install -r requirements.txt
```

如果没有 `requirements.txt`，可以手动安装：

```bash
pip install fastapi uvicorn python-dotenv pydantic openai chromadb
```

---

## 8. 文档入库

将 Markdown 知识库文档放入：

```text
data/
```

执行入库脚本：

```bash
python -m scripts.ingest
```

成功输出示例：

```text
开始读取 Markdown 并切分 Chunk...
共生成 67 个 Chunk
开始调用通义 Embedding API...
正在生成 Embedding：1 - 10 / 67
正在生成 Embedding：11 - 20 / 67
...
共生成 67 条向量
开始写入 Chroma 向量库...
入库完成
向量库目录：storage/chroma
Collection：street_lamp_docs
```

效果截图：

![文档入库成功](assets/ingest-success.png)

---

## 9. 测试向量检索

执行：

```bash
python -m scripts.test_search
```

系统会将用户问题转成向量，并从 Chroma 中检索最相关的 TopK Chunk。

效果截图：

![向量检索结果](assets/vector-search.png)

---

## 10. 测试完整 RAG 查询

执行：

```bash
python -m scripts.test_day4
```

完整流程：

```text
用户问题
↓
问题 Embedding
↓
Chroma TopK 检索
↓
获取相关 Chunk
↓
Prompt 组装
↓
调用 DeepSeek
↓
返回答案和来源
```

效果截图：

![RAG 命令行测试](assets/rag-answer-cli.png)

---

## 11. 启动 FastAPI 服务

```bash
python -m uvicorn app.main:app --reload
```

启动后访问：

```text
http://127.0.0.1:8000/health
```

接口文档：

```text
http://127.0.0.1:8000/docs
```

---

## 12. 接口示例

### 12.1 健康检查接口

请求：

```http
GET /health
```

返回示例：

```json
{
  "status": "ok",
  "app": "Python RAG Demo",
  "env": "dev",
  "llm_model": "deepseek-v4-pro",
  "has_llm_api_key": true,
  "embedding_model": "text-embedding-v4",
  "has_embedding_api_key": true,
  "chroma_path": "storage/chroma",
  "chroma_collection": "street_lamp_docs"
}
```

---

### 12.2 RAG 问答接口

请求：

```http
POST /chat
```

请求体：

```json
{
  "message": "设备离线怎么排查？"
}
```

返回示例：

```json
{
  "answer": "设备离线时，应优先检查供电状态、通信网关、SIM 卡或网络信号、控制器运行状态和设备最近上报时间。如果同一路段多台设备同时离线，更可能是网关、配电箱、区域网络或供电侧问题。",
  "source": "rag",
  "sources": [
    {
      "chunk_id": "03_设备管理与运维排查-0004",
      "source": "03_设备管理与运维排查.md",
      "content": "设备离线时，优先排查以下项目...",
      "distance": 0.42,
      "score": 0.70
    }
  ]
}
```

接口效果截图：

![Chat API Demo](assets/chat-api-demo.png)

---

## 13. 核心概念说明

### 13.1 Chunk

Chunk 是从长文档中切分出来的小文本块。

RAG 不会直接把整篇文档全部交给模型，而是先把文档切分成多个 Chunk，再对每个 Chunk 做 Embedding。

Chunk 太大，会导致语义混杂，检索不精准。Chunk 太小，会导致上下文不完整，模型拿不到足够依据。

---

### 13.2 Embedding

Embedding 是把文本转换成向量。

例如：

```text
设备离线怎么排查？
```

会被转换成类似：

```text
[0.012, -0.034, 0.218, ...]
```

语义相近的文本，在向量空间中的距离更近。

---

### 13.3 向量检索

向量检索会把用户问题的向量和知识库 Chunk 的向量进行相似度比较，找出最相关的 TopK 文档片段。

例如用户问：

```text
GeoServer WFS 502 怎么处理？
```

系统应该优先命中 Cesium 地图与 GeoServer 排障相关文档。

---

### 13.4 TopK

TopK 表示取最相关的前 K 个 Chunk。

例如：

```text
top_k = 3
```

表示从向量库里返回最相关的 3 个文档片段。

TopK 太小可能漏资料，TopK 太大可能引入无关上下文。

---

### 13.5 Score 和 Distance

Chroma 返回的是 `distance`。

一般来说：

```text
distance 越小，语义越相似
```

项目中为了方便展示，将 distance 转换成了 score：

```python
score = 1 / (1 + distance)
```

因此：

```text
score 越大，语义越相似
```

---

### 13.6 Prompt 组装

Prompt 组装是 RAG 的关键步骤。

系统会把检索到的 Chunk 拼接进 Prompt：

```text
【知识库资料】
[资料 1]
来源：xxx.md
Chunk ID：xxx-0001
内容：xxx

【用户问题】
设备离线怎么排查？

【回答要求】
只能依据知识库资料回答，不要编造。
```

这样模型回答时就会优先依据知识库，而不是只依赖模型自身知识。

---

### 13.7 来源返回

`sources` 用于返回答案依据，包含：

- `chunk_id`
- `source`
- `content`
- `distance`
- `score`

这样可以判断回答是否有依据，也方便调试检索效果。

---

## 14. 与 Dify 项目的区别

本项目和 Dify 知识库助手的目标接近，都是为了实现企业知识库问答，但侧重点不同。

| 对比项 | Python RAG Demo | Dify 项目 |
|---|---|---|
| 实现方式 | 代码实现 | 可视化平台配置 |
| 文档加载 | 手写读取 Markdown | Dify 知识库上传 |
| 文本切分 | 手写 Chunk 切分逻辑 | Dify 自动切分 |
| Embedding | 手动调用 Embedding API | Dify 内置配置 |
| 向量库 | 本地 Chroma | Dify 托管或配置的向量库 |
| Prompt | 手写 Prompt 组装 | Dify Prompt / Chatflow 配置 |
| 接口 | FastAPI 自定义接口 | Dify 应用接口 |
| 可控性 | 高，能控制底层流程 | 中，高效率，适合快速搭建 |
| 适合展示 | RAG 底层理解和代码能力 | 企业 AI 助手落地能力 |

一句话总结：

```text
Dify 是产品化、可视化的 RAG 应用平台；本项目是用 Python 手写的 RAG 底层流程实现。
```

通过这两个项目可以说明：

```text
我不仅能使用 Dify 快速搭建企业知识库助手，也理解其背后的文档加载、文本切分、Embedding、向量检索、Prompt 组装和 LLM 生成流程，并能使用 Python 实现一个最小可运行的 RAG 后端服务。
```

---

## 15. 当前效果截图

### 15.1 知识库文档

![知识库文档](assets/knowledge-base-files.png)

### 15.2 文档入库

![文档入库成功](assets/ingest-success.png)

### 15.3 向量检索

![向量检索结果](assets/vector-search.png)

### 15.4 RAG 问答

![RAG 命令行测试](assets/rag-answer-cli.png)

### 15.5 FastAPI 接口测试

![Chat API Demo](assets/chat-api-demo.png)

---

## 16. 当前项目边界

当前项目已经实现：

- 文档加载
- 文本切分
- Embedding
- Chroma 入库
- TopK 检索
- Prompt 组装
- LLM 生成
- `answer + sources` 返回

暂未实现：

- 前端聊天页面
- 多轮对话记忆
- 流式输出
- Rerank 重排序
- 权限系统
- 文件上传界面
- 在线知识库管理
- Tool Calling
- Agent 工作流

---

## 17. 后续计划

后续可以继续扩展：

1. 增加 Tool Calling Demo，模拟设备状态查询、今日异常查询、告警汇总。
2. 增加前端聊天页面。
3. 增加流式输出。
4. 增加检索 score 阈值。
5. 增加 Rerank 重排序。
6. 增加文件上传和自动入库。
7. 接入真实智慧路灯后端接口。
8. 对比 Dify Chatflow 与 Python 手写 RAG 的实现差异。

---

## 18. 项目总结

本项目实现了一个最小可运行的企业知识库 RAG 问答系统。

它以智慧路灯数字孪生管理平台的项目文档作为知识库，通过 FastAPI 提供接口服务，通过通义 Embedding 模型完成文本向量化，通过 Chroma 完成向量存储和 TopK 检索，最终将检索到的上下文注入 Prompt，并调用 DeepSeek 生成基于知识库的回答。

该项目可以用于展示 Python RAG 开发能力、企业知识库问答理解能力，以及对 Dify 等可视化 AI 应用平台底层原理的理解。
