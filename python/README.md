# Baby-Agent Python 版本

这是对原 Go 教学仓库的 Python 化迁移版本（保留章节化教学结构），用于按 `ch01` ~ `ch09` 的顺序学习 Agent 核心能力。

## 安装

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
cp .env.example .env
```

## 运行

```bash
python -m ch01.main -q "hello"
python -m ch02.main -q "请读取 README.md"
python -m ch09.main -q "先加载 coding 技能再回答"
```

## 目录

- `python/baby_agent/`: 共享模块（配置、LLM 客户端、Agent 循环、上下文策略、记忆、RAG、技能）。
- `python/ch01` ~ `python/ch09`: 对应章节入口，逐章启用能力。
