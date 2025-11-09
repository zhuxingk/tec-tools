# 🛠️ 技术工具平台 (Tech Tools Platform)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> 一个集成HTML工具和原生工具的统一技术平台，提供FastAPI后端服务和Streamlit前端界面。

## 📋 目录

- [项目概述](#-项目概述)
- [功能特性](#-功能特性)
- [项目架构](#-项目架构)
- [快速开始](#-快速开始)
- [开发指南](#-开发指南)
- [项目结构](#-项目结构)
- [API文档](#-api文档)
- [部署指南](#-部署指南)
- [任务管理](#-任务管理)
- [贡献指南](#-贡献指南)

---

## 🎯 项目概述

技术工具平台是一个现代化的Web应用，旨在为开发者和技术人员提供一站式的工具集合。平台采用前后端分离架构，支持HTML工具集成和原生Python工具开发。

### 核心目标
- 🔧 **工具集成**: 统一管理各类技术工具
- 🚀 **高性能**: FastAPI + Streamlit 双引擎驱动
- 🎨 **用户友好**: 直观的Web界面和API接口
- 📈 **可扩展**: 模块化设计，支持插件式扩展

---

## ✨ 功能特性

### 🌐 Web工具集
- **网络工具**: IP计算器、端口扫描、DNS查询
- **数据处理**: JSON格式化、Base64编解码、Hash生成
- **文本工具**: 文本对比、正则测试、Markdown预览
- **开发工具**: 颜色选择器、二维码生成、UUID生成

### ⚡ 原生工具
- **系统监控**: 性能监控、日志分析
- **数据分析**: 图表生成、数据可视化
- **文件处理**: 批量处理、格式转换
- **自动化脚本**: 任务调度、批处理

### 🔌 API服务
- **RESTful API**: 完整的REST API接口
- **工具管理**: 动态加载和管理工具
- **用户系统**: 认证授权、权限管理
- **数据存储**: 数据库集成、文件管理

---

## 🏗️ 项目架构

```mermaid
graph TB
    A[用户界面] --> B[Streamlit Frontend]
    A --> C[API Client]
    
    B --> D[FastAPI Backend]
    C --> D
    
    D --> E[业务逻辑层]
    D --> F[数据访问层]
    
    E --> G[工具服务]
    E --> H[用户服务]
    E --> I[文件服务]
    
    F --> J[(SQLite/MySQL)]
    F --> K[文件系统]
    
    G --> L[HTML工具集]
    G --> M[Python工具]
```

### 技术栈
- **后端**: FastAPI, SQLAlchemy, Pydantic
- **前端**: Streamlit, HTML/CSS/JavaScript
- **数据库**: SQLite (开发) / MySQL (生产)
- **部署**: Docker, Uvicorn, Nginx

---

## 🚀 快速开始

### 环境要求
- Python 3.8+
- Node.js 16+ (可选，用于前端工具开发)
- Git

### 1. 克隆项目
```bash
git clone https://github.com/your-username/tech-tools-platform.git
cd tech-tools-platform
```

### 2. 创建虚拟环境
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

### 3. 安装依赖
```bash
pip install -r requirements.txt
```

### 4. 环境配置
```bash
# 复制环境变量模板
cp .env.example .env

# 编辑配置文件
nano .env
```

### 5. 初始化项目
```bash
# 检查和修复环境
python scripts/check_env.py

# 初始化数据库
python scripts/init_db.py
```

### 6. 启动服务
```bash
# 启动开发环境（同时启动FastAPI和Streamlit）
python scripts/dev_start.py

# 或者分别启动
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
python -m streamlit run streamlit_app/main.py --server.port 8501
```

### 7. 访问应用
- 🎨 **Streamlit界面**: http://localhost:8501
- 📡 **FastAPI服务**: http://localhost:8000
- 📚 **API文档**: http://localhost:8000/docs

---

## 💻 开发指南

### 开发环境设置

#### IDE配置
推荐使用 **VS Code** 并安装以下插件：
- Python
- FastAPI
- Streamlit
- SQLAlchemy
- GitLens

#### 代码规范
```bash
# 安装开发工具
pip install black flake8 mypy pytest

# 代码格式化
black .

# 代码检查
flake8 .

# 类型检查
mypy .

# 运行测试
pytest
```

### 添加新工具

#### 1. HTML工具
```bash
# 在tools目录下创建新工具
touch tools/category/new_tool.html
```

#### 2. Python工具
```python
# 在app/services/下创建新服务
# app/services/new_tool_service.py

class NewToolService:
    def process(self, data):
        # 工具逻辑实现
        return result
```

#### 3. Streamlit页面
```python
# 在streamlit_app/pages/下创建新页面
# streamlit_app/pages/06_🔧_新工具.py

import streamlit as st

def main():
    st.title("新工具")
    # 页面实现

if __name__ == "__main__":
    main()
```

### 数据库操作

#### 创建新模型
```python
# app/models/new_model.py
from sqlalchemy import Column, Integer, String
from config.database import Base

class NewModel(Base):
    __tablename__ = "new_table"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
```

#### 数据库迁移
```bash
# 创建迁移文件
python scripts/migrate_db.py create "Add new table"

# 执行迁移
python scripts/migrate_db.py upgrade
```

---

## 📁 项目结构

<details>
<summary>点击展开详细结构</summary>

```
tech-tools-platform/
├── 📁 app/                          # FastAPI后端应用
│   ├── __init__.py                  # 模块初始化
│   ├── main.py                      # FastAPI应用入口
│   ├── 📁 api/                      # API路由模块
│   │   ├── __init__.py
│   │   ├── routes.py                # 主要API路由
│   │   ├── auth.py                  # 认证相关路由
│   │   ├── tools.py                 # 工具相关API
│   │   └── admin.py                 # 管理员API
│   ├── 📁 models/                   # 数据库模型
│   │   ├── __init__.py
│   │   ├── base.py                  # 基础模型类
│   │   ├── user.py                  # 用户模型
│   │   ├── tool.py                  # 工具模型
│   │   └── log.py                   # 日志模型
│   ├── 📁 services/                 # 业务逻辑服务
│   │   ├── __init__.py
│   │   ├── auth_service.py          # 认证服务
│   │   ├── tool_service.py          # 工具管理服务
│   │   ├── file_service.py          # 文件处理服务
│   │   └── notification_service.py  # 通知服务
│   ├── 📁 utils/                    # 工具函数
│   │   ├── __init__.py
│   │   ├── security.py              # 安全相关工具
│   │   ├── validators.py            # 数据验证
│   │   ├── helpers.py               # 通用助手函数
│   │   └── exceptions.py            # 自定义异常
│   ├── 📁 middleware/               # 中间件
│   │   ├── __init__.py
│   │   ├── auth_middleware.py       # 认证中间件
│   │   ├── logging_middleware.py    # 日志中间件
│   │   └── cors_middleware.py       # CORS中间件
│   └── 📁 schemas/                  # Pydantic数据模式
│       ├── __init__.py
│       ├── user_schemas.py          # 用户数据模式
│       ├── tool_schemas.py          # 工具数据模式
│       └── response_schemas.py      # 响应数据模式
├── 📁 config/                       # 配置文件
│   ├── __init__.py                  # 配置模块初始化
│   ├── settings.py                  # 主配置文件
│   ├── database.py                  # 数据库配置
│   ├── logging.py                   # 日志配置
│   ├── security.py                  # 安全配置
│   └── 📁 environments/             # 环境配置
│       ├── development.py           # 开发环境
│       ├── production.py            # 生产环境
│       └── testing.py               # 测试环境
├── 📁 streamlit_app/                # Streamlit前端应用
│   ├── __init__.py                  # 应用模块初始化
│   ├── main.py                      # Streamlit主应用
│   ├── 📁 pages/                    # 多页面应用
│   │   ├── 01_🏠_首页.py            # 首页
│   │   ├── 02_🌐_HTML工具集.py      # HTML工具页面
│   │   ├── 03_⚡_原生工具.py        # 原生工具页面
│   │   ├── 04_📊_数据分析.py        # 数据分析页面
│   │   └── 05_⚙️_系统设置.py        # 设置页面
│   ├── 📁 components/               # 可复用组件
│   │   ├── __init__.py
│   │   ├── html_renderer.py         # HTML工具渲染器
│   │   ├── sidebar.py               # 侧边栏组件
│   │   ├── header.py                # 页头组件
│   │   ├── charts.py                # 图表组件
│   │   └── forms.py                 # 表单组件
│   ├── 📁 utils/                    # Streamlit工具函数
│   │   ├── __init__.py
│   │   ├── session_state.py         # 会话状态管理
│   │   ├── api_client.py            # API客户端
│   │   ├── data_processor.py        # 数据处理
│   │   └── ui_helpers.py            # UI辅助函数
│   └── 📁 styles/                   # 样式文件
│       ├── main.css                 # 主样式
│       ├── components.css           # 组件样式
│       └── themes.css               # 主题样式
├── 📁 scripts/                      # 脚本工具
│   ├── __init__.py                  # 脚本模块初始化
│   ├── dev_start.py                 # 开发环境启动脚本
│   ├── run_streamlit.py             # Streamlit启动脚本
│   ├── init_db.py                   # 数据库初始化脚本
│   ├── check_env.py                 # 环境检查脚本
│   ├── backup_db.py                 # 数据库备份脚本
│   ├── migrate_db.py                # 数据库迁移脚本
│   ├── deploy.py                    # 部署脚本
│   └── test_runner.py               # 测试运行脚本
├── 📁 static/                       # 静态资源
│   ├── 📁 css/                      # CSS样式文件
│   ├── 📁 js/                       # JavaScript文件
│   ├── 📁 images/                   # 图片资源
│   ├── 📁 fonts/                    # 字体文件
│   ├── 📁 templates/                # HTML模板
│   └── 📁 uploads/                  # 用户上传文件
├── 📁 tools/                        # HTML工具集
│   ├── 📁 network/                  # 网络工具
│   ├── 📁 data/                     # 数据处理工具
│   ├── 📁 text/                     # 文本处理工具
│   ├── 📁 development/              # 开发工具
│   ├── 📁 system/                   # 系统工具
│   └── 📁 custom/                   # 自定义工具
├── 📁 tests/                        # 测试文件
│   ├── 📁 unit/                     # 单元测试
│   ├── 📁 integration/              # 集成测试
│   ├── 📁 e2e/                      # 端到端测试
│   └── 📁 fixtures/                 # 测试数据
├── 📁 docs/                         # 文档
│   ├── 📁 api/                      # API文档
│   ├── 📁 deployment/               # 部署文档
│   ├── 📁 development/              # 开发文档
│   └── 📁 user_guide/               # 用户指南
├── 📁 logs/                         # 日志文件
├── .env                             # 环境变量
├── .env.example                     # 环境变量示例
├── requirements.txt                 # Python依赖
├── pyproject.toml                   # 项目配置
├── docker-compose.yml               # Docker编排
├── Dockerfile                       # Docker镜像
└── README.md                        # 项目说明
```

</details>

### 目录职责说明

| 目录 | 职责 | 主要文件类型 |
|------|------|-------------|
| `app/` | FastAPI后端应用 | Python模块、API路由、业务逻辑 |
| `config/` | 配置管理 | 环境配置、数据库配置、安全配置 |
| `streamlit_app/` | Streamlit前端 | 页面文件、组件、样式 |
| `scripts/` | 自动化脚本 | 启动脚本、数据库脚本、部署脚本 |
| `static/` | 静态资源 | CSS、JS、图片、模板、上传文件 |
| `tools/` | HTML工具集 | HTML工具文件，按类别组织 |
| `tests/` | 测试文件 | 单元测试、集成测试、测试数据 |
| `docs/` | 项目文档 | API文档、用户指南、开发文档 |
| `logs/` | 日志文件 | 应用日志、错误日志、访问日志 |

---

## 📡 API文档

### 认证端点
```http
POST /api/auth/login
POST /api/auth/logout
POST /api/auth/register
GET  /api/auth/profile
```

### 工具管理端点
```http
GET    /api/tools              # 获取工具列表
GET    /api/tools/{tool_id}    # 获取特定工具
POST   /api/tools              # 创建新工具
PUT    /api/tools/{tool_id}    # 更新工具
DELETE /api/tools/{tool_id}    # 删除工具
```

### 系统端点
```http
GET /health                    # 健康检查
GET /api/system/info          # 系统信息
GET /api/system/stats         # 系统统计
```

详细API文档请访问: http://localhost:8000/docs

---

## 🚀 部署指南

### Docker部署

#### 1. 构建镜像
```bash
# 构建应用镜像
docker build -t tech-tools-platform .

# 或使用docker-compose
docker-compose build
```

#### 2. 启动服务
```bash
# 使用docker-compose启动
docker-compose up -d

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f
```

#### 3. 环境配置
```yaml
# docker-compose.yml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8000:8000"
      - "8501:8501"
    environment:
      - DATABASE_URL=mysql://user:password@db:3306/techtools
    depends_on:
      - db
      - redis

  db:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: rootpassword
      MYSQL_DATABASE: techtools
    volumes:
      - mysql_data:/var/lib/mysql

  redis:
    image: redis:alpine
    ports:
      - "6379:6379"

volumes:
  mysql_data:
```

### 生产环境部署

#### 1. 服务器配置
```bash
# 安装依赖
sudo apt update
sudo apt install python3.8 python3-pip nginx supervisor

# 创建用户
sudo useradd -m -s /bin/bash techtools
sudo su - techtools
```

#### 2. 应用部署
```bash
# 克隆代码
git clone https://github.com/your-username/tech-tools-platform.git
cd tech-tools-platform

# 安装依赖
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 配置环境
cp .env.example .env.prod
# 编辑生产环境配置
```

#### 3. Nginx配置
```nginx
# /etc/nginx/sites-available/techtools
server {
    listen 80;
    server_name your-domain.com;

    # FastAPI
    location /api {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    # Streamlit
    location / {
        proxy_pass http://127.0.0.1:8501;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }

    # 静态文件
    location /static {
        alias /home/techtools/tech-tools-platform/static;
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
}
```

#### 4. Supervisor配置
```ini
# /etc/supervisor/conf.d/techtools.conf
[program:techtools-api]
command=/home/techtools/tech-tools-platform/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
directory=/home/techtools/tech-tools-platform
user=techtools
autostart=true
autorestart=true
stderr_logfile=/var/log/techtools/api.err.log
stdout_logfile=/var/log/techtools/api.out.log

[program:techtools-streamlit]
command=/home/techtools/tech-tools-platform/venv/bin/streamlit run streamlit_app/main.py --server.port 8501 --server.address 0.0.0.0
directory=/home/techtools/tech-tools-platform
user=techtools
autostart=true
autorestart=true
stderr_logfile=/var/log/techtools/streamlit.err.log
stdout_logfile=/var/log/techtools/streamlit.out.log
```

---

## 📋 任务管理

### ✅ 已完成任务

#### 🏗️ 基础架构
- [x] **项目结构设计** - 完成模块化目录结构设计
- [x] **FastAPI应用框架** - 完成基础FastAPI应用搭建
- [x] **配置管理系统** - 完成环境配置和数据库配置
- [x] **开发环境脚本** - 完成开发启动和环境检查脚本
- [x] **项目文档结构** - 完成README和项目文档框架

#### 🔧 核心功能
- [x] **API路由基础** - 完成基础API路由和健康检查
- [x] **工具管理API** - 完成工具列表和详情API
- [x] **静态文件服务** - 完成静态资源和工具文件服务
- [x] **错误处理机制** - 完成全局异常处理和错误响应

#### 📦 开发工具
- [x] **环境检查工具** - 完成项目环境自动检查和修复
- [x] **启动脚本** - 完成开发环境一键启动脚本
- [x] **数据库初始化** - 完成数据库表创建和初始化

### 🔄 进行中任务

#### 🎨 前端界面
- [ ] **Streamlit主应用** - 正在开发主界面和导航
  - [x] 基础框架搭建
  - [ ] 页面路由配置
  - [ ] 组件库开发
  - [ ] 样式主题设计

#### 🌐 HTML工具集
- [ ] **工具集成系统** - 正在开发HTML工具渲染和管理
  - [x] 工具文件结构设计
  - [ ] 工具动态加载
  - [ ] 工具分类管理
  - [ ] 工具搜索功能

### 📝 待完成任务

#### 🔐 用户系统
- [ ] **用户认证** 
  - [ ] JWT认证实现
  - [ ] 用户注册登录
  - [ ] 权限管理系统
  - [ ] 会话管理

#### 🗄️ 数据管理
- [ ] **数据库模型**
  - [ ] 用户模型设计
  - [ ] 工具模型设计
  - [ ] 日志模型设计
  - [ ] 数据迁移脚本

#### 🛠️ 工具开发
- [ ] **网络工具类**
  - [ ] IP计算器
  - [ ] 端口扫描器
  - [ ] DNS查询工具
  - [ ] 协议选择器

- [ ] **数据处理工具**
  - [ ] JSON格式化器
  - [ ] Base64编解码器
  - [ ] Hash生成器
  - [ ] 数据生成器

- [ ] **文本处理工具**
  - [ ] 文本对比工具
  - [ ] 正则表达式测试
  - [ ] Markdown预览器
  - [ ] 字数统计工具

- [ ] **开发工具**
  - [ ] 颜色选择器
  - [ ] 二维码生成器
  - [ ] UUID生成器
  - [ ] 时间戳转换器

#### 📊 系统功能
- [ ] **监控系统**
  - [ ] 性能监控
  - [ ] 日志分析
  - [ ] 系统信息展示
  - [ ] 健康检查面板

- [ ] **文件管理**
  - [ ] 文件上传下载
  - [ ] 文件格式转换
  - [ ] 批量文件处理
  - [ ] 文件安全检查

#### 🎯 高级功能
- [ ] **API扩展**
  - [ ] GraphQL接口
  - [ ] WebSocket支持
  - [ ] API限流
  - [ ] API版本管理

- [ ] **插件系统**
  - [ ] 插件框架设计
  - [ ] 插件动态加载
  - [ ] 插件商店
  - [ ] 插件开发SDK

### 🔧 待优化任务

#### ⚡ 性能优化
- [ ] **缓存系统**
  - [ ] Redis缓存集成
  - [ ] 数据库查询优化
  - [ ] 静态资源缓存
  - [ ] API响应缓存

- [ ] **并发处理**
  - [ ] 异步任务队列
  - [ ] 数据库连接池
  - [ ] 请求限流
  - [ ] 负载均衡

#### 🛡️ 安全加固
- [ ] **安全措施**
  - [ ] CSRF保护
  - [ ] XSS防护
  - [ ] SQL注入防护
  - [ ] 文件上传安全

- [ ] **数据保护**
  - [ ] 数据加密
  - [ ] 敏感信息脱敏
  - [ ] 审计日志
  - [ ] 备份恢复

#### 📱 用户体验
- [ ] **界面优化**
  - [ ] 响应式设计
  - [ ] 暗色主题
  - [ ] 国际化支持
  - [ ] 无障碍访问

- [ ] **交互改进**
  - [ ] 实时通知
  - [ ] 操作反馈
  - [ ] 快捷键支持
  - [ ] 拖拽功能

#### 🧪 测试完善
- [ ] **测试覆盖**
  - [ ] 单元测试完善
  - [ ] 集成测试添加
  - [ ] E2E测试实现
  - [ ] 性能测试

- [ ] **质量保证**
  - [ ] 代码审查流程
  - [ ] 自动化CI/CD
  - [ ] 代码质量检查
  - [ ] 安全扫描

#### 📚 文档完善
- [ ] **技术文档**
  - [ ] API文档完善
  - [ ] 架构设计文档
  - [ ] 部署运维文档
  - [ ] 故障排除指南

- [ ] **用户文档**
  - [ ] 用户使用手册
  - [ ] 工具使用教程
  - [ ] 常见问题解答
  - [ ] 视频教程制作

---

### 📊 任务进度统计

| 类别 | 已完成 | 进行中 | 待完成 | 待优化 | 总计 |
|------|--------|--------|--------|--------|------|
| 基础架构 | 7 | 0 | 0 | 0 | 7 |
| 前端界面 | 1 | 3 | 0 | 4 | 8 |
| 后端API | 4 | 0 | 8 | 4 | 16 |
| 工具开发 | 0 | 4 | 16 | 0 | 20 |
| 系统功能 | 0 | 0 | 8 | 8 | 16 |
| 测试文档 | 1 | 0 | 4 | 8 | 13 |
| **总计** | **13** | **7** | **36** | **24** | **80** |

**完成度**: 16.25% (13/80)

---

## 🤝 贡献指南

### 开发流程
1. **Fork** 项目到个人仓库
2. **创建** 功能分支 (`git checkout -b feature/AmazingFeature`)
3. **提交** 更改 (`git commit -m 'Add some AmazingFeature'`)
4. **推送** 到分支 (`git push origin feature/AmazingFeature`)
5. **创建** Pull Request

### 代码规范
- 遵循 **PEP 8** Python代码规范
- 使用 **Black** 进行代码格式化
- 添加必要的 **类型注解**
- 编写 **单元测试**
- 更新相关 **文档**

### 提交规范
```
类型(范围): 简短描述

详细描述（可选）

相关Issue: #123
```

**类型**:
- `feat`: 新功能
- `fix`: 修复bug
- `docs`: 文档更新
- `style`: 代码格式化
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建/工具相关

---

## 📞 联系方式

- **项目地址**: https://github.com/your-username/tech-tools-platform
- **问题反馈**: https://github.com/your-username/tech-tools-platform/issues
- **讨论区**: https://github.com/your-username/tech-tools-platform/discussions
- **邮箱**: your-email@example.com

---

## 📄 许可证

本项目采用 [MIT License](LICENSE) 许可证。

---

## 🙏 致谢

感谢所有贡献者和以下开源项目：

- [FastAPI](https://fastapi.tiangolo.com/) - 现代、快速的Web框架
- [Streamlit](https://streamlit.io/) - 快速构建数据应用
- [SQLAlchemy](https://www.sqlalchemy.org/) - Python SQL工具包
- [Pydantic](https://pydantic-docs.helpmanual.io/) - 数据验证库

---

**⭐ 如果这个项目对你有帮助，请给个Star支持一下！**