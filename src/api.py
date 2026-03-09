#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI应用网站 - 后端API服务
"""

from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
import json
import random
import asyncio


app = FastAPI(title="AI应用网站API", version="1.0.0")

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==================== 数据模型 ====================

class AgentConfig(BaseModel):
    name: str
    model: str
    system_prompt: str
    tools: List[str] = []
    mcp_servers: List[str] = []


class ChatMessage(BaseModel):
    message: str
    agent_id: Optional[str] = None


class ImageRequest(BaseModel):
    prompt: str
    provider: str = "stable-diffusion"
    style: str = "realistic"


class MCPServer(BaseModel):
    name: str
    url: str
    description: str


# ==================== 模拟数据 ====================

# Agent模板
AGENT_TEMPLATES = [
    {
        'id': '1',
        'name': '代码助手',
        'model': 'gpt-4',
        'description': '专业的编程助手',
        'tools': ['file_read', 'code_execute', 'web_search'],
        'icon': '💻'
    },
    {
        'id': '2',
        'name': '文案写手',
        'model': 'claude-3',
        'description': '营销文案生成',
        'tools': ['write', 'translate'],
        'icon': '✍️'
    },
    {
        'id': '3',
        'name': '数据分析',
        'model': 'gpt-4',
        'description': '数据分析和可视化',
        'tools': ['analyze', 'chart', 'report'],
        'icon': '📊'
    },
]

# AI技能
SKILLS = [
    {'id': '1', 'name': '智能对话', 'description': '基于LLM的自然对话', 'icon': '💬', 'category': 'LLM'},
    {'id': '2', 'name': '图像生成', 'description': 'Text-to-Image生成', 'icon': '🎨', 'category': '图像'},
    {'id': '3', 'name': '视频生成', 'description': 'Text-to-Video生成', 'icon': '🎬', 'category': '视频'},
    {'id': '4', 'name': '语音合成', 'description': 'Text-to-Speech', 'icon': '🔊', 'category': '音频'},
    {'id': '5', 'name': '代码审查', 'description': '自动代码审查', 'icon': '🔍', 'category': '开发'},
    {'id': '6', 'name': 'MCP协议', 'description': 'Model Context Protocol', 'icon': '🔗', 'category': '协议'},
]

# MCP服务器
MCP_SERVERS = [
    {'id': '1', 'name': '文件系统', 'url': 'mcp://filesystem', 'description': '读写本地文件', 'status': 'online'},
    {'id': '2', 'name': '网络搜索', 'url': 'mcp://web-search', 'description': '搜索互联网', 'status': 'online'},
    {'id': '3', 'name': '代码执行', 'url': 'mcp://code-runner', 'description': '运行代码', 'status': 'online'},
    {'id': '4', 'name': '数据库', 'url': 'mcp://database', 'description': '数据库操作', 'status': 'offline'},
]

# 聊天历史
chat_history = {}


# ==================== API接口 ====================

@app.get("/")
async def root():
    return {"message": "AI应用网站API", "version": "1.0.0"}


# Agent管理
@app.get("/api/agents")
async def get_agents():
    """获取Agent列表"""
    return {"success": True, "data": AGENT_TEMPLATES}


@app.get("/api/agents/{agent_id}")
async def get_agent(agent_id: str):
    """获取单个Agent详情"""
    for agent in AGENT_TEMPLATES:
        if agent['id'] == agent_id:
            return {"success": True, "data": agent}
    raise HTTPException(status_code=404, detail="Agent不存在")


@app.post("/api/agents")
async def create_agent(config: AgentConfig):
    """创建新Agent"""
    new_agent = {
        'id': str(len(AGENT_TEMPLATES) + 1),
        'name': config.name,
        'model': config.model,
        'description': config.system_prompt[:50],
        'tools': config.tools,
        'mcp_servers': config.mcp_servers,
        'icon': '🤖'
    }
    AGENT_TEMPLATES.append(new_agent)
    return {"success": True, "data": new_agent}


@app.post("/api/agents/{agent_id}/chat")
async def chat_with_agent(agent_id: str, message: ChatMessage):
    """与Agent对话"""
    # 获取历史
    if agent_id not in chat_history:
        chat_history[agent_id] = []
    
    # 添加用户消息
    chat_history[agent_id].append({
        'role': 'user',
        'content': message.message
    })
    
    # 模拟AI回复
    responses = [
        "好的，我来帮你处理这个问题。",
        "根据你的描述，我建议如下方案...",
        "这是一个很好的想法！让我分析一下...",
        "我已经理解了你的需求，开始执行...",
    ]
    
    ai_response = random.choice(responses)
    
    chat_history[agent_id].append({
        'role': 'assistant',
        'content': ai_response
    })
    
    return {
        "success": True,
        "data": {
            "message": ai_response,
            "history": chat_history[agent_id][-6:]
        }
    }


# 图像生成
@app.post("/api/image/generate")
async def generate_image(request: ImageRequest):
    """生成图像"""
    # 模拟生成
    await asyncio.sleep(1)  # 模拟处理时间
    
    images = [
        "https://picsum.photos/512/512?random=1",
        "https://picsum.photos/512/512?random=2",
        "https://picsum.photos/512/512?random=3",
    ]
    
    return {
        "success": True,
        "data": {
            "prompt": request.prompt,
            "provider": request.provider,
            "images": images,
            "style": request.style
        }
    }


# 视频生成
@app.post("/api/video/generate")
async def generate_video(request: ImageRequest):
    """生成视频"""
    await asyncio.sleep(2)
    
    return {
        "success": True,
        "data": {
            "prompt": request.prompt,
            "provider": request.provider,
            "video_url": "https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_1mb.mp4",
            "status": "processing",
            "estimated_time": "30秒"
        }
    }


# MCP服务
@app.get("/api/mcp/servers")
async def get_mcp_servers():
    """获取MCP服务器列表"""
    return {"success": True, "data": MCP_SERVERS}


@app.post("/api/mcp/connect")
async def connect_mcp(server: MCPServer):
    """连接MCP服务器"""
    await asyncio.sleep(0.5)
    
    new_server = {
        'id': str(len(MCP_SERVERS) + 1),
        'name': server.name,
        'url': server.url,
        'description': server.description,
        'status': 'online'
    }
    MCP_SERVERS.append(new_server)
    
    return {"success": True, "data": new_server}


@app.get("/api/mcp/servers/{server_id}/tools")
async def get_mcp_tools(server_id: str):
    """获取MCP服务器工具列表"""
    tools = {
        '1': ['read_file', 'write_file', 'list_dir'],
        '2': ['search', 'fetch_page'],
        '3': ['run_python', 'run_javascript'],
    }
    
    return {
        "success": True,
        "data": tools.get(server_id, [])
    }


# Skills市场
@app.get("/api/skills")
async def get_skills():
    """获取AI技能列表"""
    return {"success": True, "data": SKILLS}


@app.get("/api/skills/category/{category}")
async def get_skills_by_category(category: str):
    """按分类获取技能"""
    filtered = [s for s in SKILLS if s['category'] == category]
    return {"success": True, "data": filtered}


# WebSocket实时通信
@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    """WebSocket聊天"""
    await websocket.accept()
    
    try:
        while True:
            data = await websocket.receive_text()
            message = json.loads(data)
            
            # 模拟AI回复
            await asyncio.sleep(0.5)
            
            response = {
                "type": "message",
                "content": f"收到: {message.get('content', '')} - 这是一个模拟回复",
                "timestamp": "2026-03-09 12:00:00"
            }
            
            await websocket.send_json(response)
            
    except WebSocketDisconnect:
        print("Client disconnected")


# 启动服务
if __name__ == "__main__":
    print("=" * 50)
    print("AI应用网站API服务启动")
    print("访问 http://localhost:8001/docs 查看API文档")
    print("=" * 50)
    uvicorn.run(app, host="0.0.0.0", port=8001)
