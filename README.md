# AI应用网站开发

<p align="center">
  <img src="https://img.shields.io/badge/Vue-3-blue?style=for-the-badge">
  <img src="https://img.shields.io/badge/FastAPI-Python-green?style=for-the-badge">
  <img src="https://img.shields.io/badge/OpenAI-Claude-purple?style=for-the-badge">
</p>

> AI应用宣讲网站 - Agent配置、图像视频生成、MCP集成

## 项目简介

本项目实现了一个AI应用展示网站，用于向团队直观展示各类AI应用场景。包括AI Agent配置器、图像/视频生成、MCP协议集成、Skills技能市场等功能。

## 功能特性

| 功能 | 描述 |
|------|------|
| 🎯 Agent配置器 | 可视化配置AI Agent |
| 💬 智能对话 | OpenAI/Claude接入 |
| 🎨 图像生成 | Stable Diffusion/DALL-E |
| 🎬 视频生成 | AI视频生成 |
| 🔗 MCP集成 | Model Context Protocol |
| 🛠️ Skills市场 | AI技能即插即用 |

## 技术栈

- **前端**: Vue 3 + Element Plus
- **后端**: FastAPI (Python)
- **AI**: OpenAI, Claude, Stable Diffusion
- **实时通信**: WebSocket
- **部署**: Docker + Nginx

## 快速开始

### 后端启动

```bash
cd src
pip install -r requirements.txt
python api.py
```

### 前端启动

```bash
# 直接打开 index.html 或
npm install
npm run dev
```

## 目录结构

```
ai-website/
├── index.html          # Demo页面
├── src/
│   └── api.py          # FastAPI后端
├── config/
│   └── config.yaml     # 配置文件
├── docs/
│   └── 技术方案.md    # 技术文档
└── README.md
```

## API接口

| 接口 | 方法 | 说明 |
|------|------|------|
| /api/agents | GET | Agent列表 |
| /api/agents/:id/chat | POST | Agent对话 |
| /api/image/generate | POST | 图像生成 |
| /api/video/generate | POST | 视频生成 |
| /api/mcp/servers | GET | MCP服务器 |
| /api/skills | GET |

## 开发 | 技能列表计划

| 周次 | 任务 |
|------|------|
| Week 1 | 框架搭建、Agent配置器 |
| Week 2 | LLM接入、对话功能 |
| Week 3 | 图像/视频生成 |
| Week 4 | MCP集成、测试优化 |

## 许可证

MIT License
