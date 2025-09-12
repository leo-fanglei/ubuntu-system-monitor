# Ubuntu 系统监控统计软件

一个用于实时监控和统计Ubuntu系统状态的软件，提供系统资源使用情况的可视化展示和历史数据分析。

## 功能特性

- 🖥️ **实时系统监控**: CPU、内存、磁盘、网络使用情况
- 📊 **可视化仪表板**: 实时图表和统计数据展示
- 🔄 **自动数据采集**: 可配置的数据收集间隔
- 🌐 **Web界面**: 基于React的现代化前端界面
- 🚀 **高性能**: 基于FastAPI的异步后端
- 📱 **响应式设计**: 适配各种屏幕尺寸

## 技术栈

### 后端
- **Python 3.8+** - 编程语言
- **FastAPI** - 异步Web框架
- **psutil** - 系统信息收集
- **Pydantic** - 数据验证和序列化
- **APScheduler** - 任务调度

### 前端
- **React 18** - UI框架
- **TypeScript** - 类型安全
- **Ant Design** - UI组件库
- **ECharts** - 图表库
- **Axios** - HTTP客户端

## 快速开始

### 环境要求
- Python 3.8+
- Node.js 16+
- Ubuntu 18.04+ 或其他Linux发行版

### 后端启动

1. 进入后端目录：
```bash
cd backend
```

2. 安装Python依赖：
```bash
pip install -r requirements.txt
```

3. 启动后端服务：
```bash
python main.py
```

后端服务将在 http://localhost:8000 启动

### 前端启动

1. 进入前端目录：
```bash
cd frontend
```

2. 安装Node.js依赖：
```bash
npm install
```

3. 启动前端开发服务器：
```bash
npm start
```

前端应用将在 http://localhost:3000 启动

## API文档

启动后端服务后，可以访问以下链接查看API文档：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 主要API端点

- `GET /api/v1/system/info` - 获取系统基础信息
- `GET /api/v1/system/snapshot` - 获取当前系统快照
- `POST /api/v1/system/monitoring/start` - 启动系统监控
- `POST /api/v1/system/monitoring/stop` - 停止系统监控
- `GET /api/v1/system/monitoring/status` - 获取监控状态

## 使用说明

1. 启动后端和前端服务
2. 在浏览器中访问 http://localhost:3000
3. 点击"启动监控"按钮开始数据收集
4. 查看实时的系统状态数据和图表

## 项目结构

```
ubuntu-system-monitor/
├── backend/                 # 后端代码
│   ├── app/
│   │   ├── api/            # API路由
│   │   ├── collectors/     # 数据收集器
│   │   ├── core/          # 核心配置
│   │   ├── models/        # 数据模型
│   │   └── services/      # 业务逻辑
│   ├── requirements.txt   # Python依赖
│   └── main.py           # 应用入口
├── frontend/               # 前端代码
│   ├── src/
│   │   ├── components/    # React组件
│   │   ├── services/      # API服务
│   │   └── types/         # TypeScript类型
│   ├── package.json       # 前端依赖
│   └── public/           # 静态文件
└── README.md             # 项目说明
```

## 开发

### 后端开发
- 遵循FastAPI最佳实践
- 使用Pydantic进行数据验证
- 异步编程模式

### 前端开发
- 使用React Hooks
- TypeScript类型安全
- Ant Design组件库

## 许可证

MIT License