# Preloan Sentiment AI —— 贷前舆情智能分析平台

基于大语言模型的贷前舆情风险分析系统，帮助信贷机构快速识别企业负面舆情，生成风险评估报告。

## 项目简介

`preloan-sentiment-ai` 是一个面向金融信贷场景的 AI 辅助决策平台。系统通过本地部署的 LLM（Ollama / Xinference）结合 RAG 技术，对公开舆情文本进行多维度分析，包括：

- 风险等级判定（高/中/低/无）
- 关键风险因子提取（如财务造假、合同违约、环保处罚等）
- 历史相似案例检索（RAG）
- 综合贷前建议生成

平台采用 **Spring Boot** 提供后端 API，**Python Agent** 负责模型推理与检索增强，**Streamlit** 构建前端界面，支持容器化一键部署。

## 技术栈

| 模块 | 技术 | 版本/说明 |
|------|------|------------|
| 后端服务 | Spring Boot | 2.7.x / 3.x |
| 智能体 (Agent) | FastAPI + Python 3.10 | 模型推理、RAG 逻辑 |
| 前端界面 | Streamlit | 1.28+ |
| 大语言模型 | Ollama / Xinference | Qwen2, Llama3 等 |
| 嵌入模型 | BGE-large-zh-v1.5 | 通过 Xinference 部署 |
| 向量数据库 | ChromaDB | 本地持久化 |
| 部署 | Docker + Docker Compose | 容器编排 |
| 微调 | PEFT / QLoRA | LoRA 高效微调 |

## 团队与分工

| 角色 | 成员 | 主要职责 |
|------|------|----------|
| 后端开发 | @memberA | Spring Boot 框架、API 设计、调用 agent 接口 |
| Agent 开发 | @memberB | 模型服务封装、RAG 逻辑、FastAPI 服务 |
| 模型工程 | @memberC | Ollama/Xinference 部署、LoRA 微调、模型优化 |
| 前端开发 | @memberD | Streamlit 界面、报告可视化 |
| 数据与测试 | @memberE | 数据标注、评测集构建、自动化测试 |

## 分支管理策略

本项目采用 **轻量级 Git Flow**，主要分支：

- `main`：生产就绪代码，每个正式版本打 tag
- `develop`：主开发分支，所有 feature 合并目标
- `feature/*`：新功能开发（如 `feature/spring-boot-api`）
- `release/*`：发布准备分支
- `hotfix/*`：紧急修复分支

**开发流程**：
1. 从 `develop` 拉取 `feature/xxx` 分支
2. 开发完成后提交 PR 到 `develop`（至少一人 Review）
3. 里程碑完成时拉取 `release/vX.Y` 进行集成测试
4. 测试通过后合并到 `main` 并打标签，同时合并回 `develop`

详细规范见 `docs/branch_strategy.md`。

## 项目结构

```
preloan-sentiment-ai/
├── backend/                     # Spring Boot 后端
│   ├── src/main/java/com/preloansentimentai/
│   │   ├── controller/          # REST API 控制器
│   │   ├── service/             # 业务逻辑（调用 agent）
│   │   ├── dto/                 # 请求/响应对象
│   │   ├── config/              # 配置类（RestClient 等）
│   │   └── PreloanSentimentAiApplication.java
│   ├── src/main/resources/application.yml
│   ├── pom.xml
│   └── Dockerfile
├── agent/                       # Python 智能体
│   ├── src/
│   │   ├── main.py              # FastAPI 入口
│   │   ├── llm_client.py        # Ollama/Xinference 调用
│   │   ├── rag_service.py       # RAG 检索增强
│   │   ├── embedding_client.py
│   │   ├── vector_store.py      # ChromaDB 封装
│   │   └── prompt_templates.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── README.md
├── frontend/                    # Streamlit 前端
│   ├── app.py                   # 主页面
│   ├── pages/                   # 多页面（可选）
│   ├── requirements.txt
│   └── Dockerfile
├── docs/                        # 项目文档
│   ├── requirement_specification.md
│   ├── detailed_design.md
│   ├── branch_strategy.md
│   ├── api_contract.md          # 后端 ↔ Agent 接口定义
│   └── deployment_guide.md
├── scripts/                     # 辅助脚本
│   ├── start_all.sh
│   └── init_knowledge_base.py
├── docker-compose.yml
├── .gitignore
└── README.md
```

## 环境要求

- **JDK** 17+
- **Python** 3.10+
- **Maven** 3.8+（或使用 Maven Wrapper）
- **Docker** 20.10+（用于容器部署）
- **GPU（推荐）**：NVIDIA 显存 ≥ 8GB，支持 CUDA
- **CPU 最低**：4核 16GB RAM（推理速度会下降）

## 快速开始（本地开发）

### 1. 克隆仓库

```bash
git clone https://github.com/your-org/preloan-sentiment-ai.git
cd preloan-sentiment-ai
```

### 2. 启动模型服务（Ollama + Xinference）

参考 `docs/deployment_guide.md` 中的详细步骤：

```bash
# 启动 Ollama
ollama serve
ollama pull qwen2:7b

# 启动 Xinference（用于 Embedding）
xinference-local --host 0.0.0.0 --port 9997
# 通过 Web UI 加载 bge-large-zh-v1.5
```

### 3. 初始化知识库

```bash
cd agent
pip install -r requirements.txt
python scripts/init_knowledge_base.py --data ../data/historical_cases.json
```

### 4. 启动 Agent（FastAPI）

```bash
cd agent
uvicorn src.main:app --reload --port 8001
```

### 5. 启动后端（Spring Boot）

```bash
cd backend
./mvnw spring-boot:run   # Linux/macOS
# 或 mvnw.cmd spring-boot:run (Windows)
```

### 6. 启动前端（Streamlit）

```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py --server.port 8501
```

### 7. 访问

- 前端界面：http://localhost:8501
- 后端 API 文档：http://localhost:8080/swagger-ui.html
- Agent 健康检查：http://localhost:8001/health

## Docker 一键部署（推荐用于演示）

在项目根目录执行：

```bash
docker-compose up -d
```

所有服务（backend, agent, frontend, ollama, xinference, chromadb）将自动启动。  
访问 `http://localhost:8501` 即可使用。

## 核心功能演示

1. **单条舆情分析**：输入或粘贴一条新闻，获得风险等级、因子及研判依据。
2. **批量分析**：上传 CSV 文件，批量输出风险评估结果。
3. **RAG 增强**：开启检索历史相似案例，提升分析准确性。
4. **综合报告**：输入企业名称，自动采集关联舆情（模拟），生成 PDF 报告。

## API 接口说明

### 后端 → Agent 调用（内部）

| 端点 | 方法 | 描述 |
|------|------|------|
| `/analyze/text` | POST | 分析单条舆情文本 |
| `/analyze/batch` | POST | 批量分析 |
| `/health` | GET | 健康检查 |

详细契约见 `docs/api_contract.md`。

### 前端 → 后端 API

| 端点                | 方法   | 描述       |     |
| ----------------- | ---- | -------- | --- |
| `/api/v1/analyze` | POST | 贷前舆情分析入口 |     |
| `/api/v1/report`  | GET  | 获取综合报告   |     |

## 评测结果（示例）

| 模式            | 准确率   | F1 分数 | 平均延迟 |
| ------------- | ----- | ----- | ---- |
| 直接 LLM        | 72.3% | 0.70  | 2.1s |
| RAG（无微调）      | 78.6% | 0.76  | 3.2s |
| 微调 LoRA + RAG | 86.5% | 0.85  | 3.5s |

实际结果以 `docs/evaluation_report.md` 为准。

## 贡献指南

1. **Fork 本仓库** 并在本地克隆。
2. **创建功能分支**（例如 `feature/optimize-rag`）。
3. **开发并确保风格**：Java 使用 Google Java Format，Python 使用 Black。
4. **编写单元测试**（JUnit / pytest）。
5. **提交 PR** 到 `develop` 分支，至少一人 Review。