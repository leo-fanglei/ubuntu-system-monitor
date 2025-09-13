# Ubuntu 系统监控统计软件 - 项目结构说明

## 整体项目结构

```
ubuntu-system-monitor/
├── backend/                    # 后端 Python FastAPI 项目
│   ├── app/                   # 应用核心代码
│   │   ├── __init__.py       # Python包初始化文件
│   │   ├── api/              # API路由层
│   │   │   ├── __init__.py   # API包初始化
│   │   │   └── system.py     # 系统监控相关API端点
│   │   ├── collectors/       # 数据收集器模块
│   │   │   ├── __init__.py   # 收集器包初始化
│   │   │   └── system_collector.py  # 系统信息收集器实现
│   │   ├── core/             # 核心配置模块
│   │   │   ├── __init__.py   # 核心包初始化
│   │   │   └── config.py     # 应用配置类和设置
│   │   ├── models/           # 数据模型层
│   │   │   ├── __init__.py   # 模型包初始化
│   │   │   └── system_info.py  # 系统信息数据模型定义
│   │   ├── services/         # 业务逻辑层
│   │   │   ├── __init__.py   # 服务包初始化
│   │   │   └── monitor_service.py  # 监控服务业务逻辑
│   │   └── database/         # 数据库连接层（预留）
│   ├── tests/                # 测试文件目录（预留）
│   ├── main.py              # FastAPI应用入口文件
│   └── requirements.txt     # Python依赖包清单
├── frontend/                 # 前端 React TypeScript 项目
│   ├── src/                 # 源代码目录
│   │   ├── components/      # React组件
│   │   │   └── Dashboard.tsx  # 主仪表板组件
│   │   ├── pages/           # 页面组件（预留）
│   │   ├── services/        # API服务层
│   │   │   └── api.ts       # HTTP请求封装和API调用
│   │   ├── types/           # TypeScript类型定义
│   │   │   └── index.ts     # 系统监控相关类型定义
│   │   ├── utils/           # 工具函数（预留）
│   │   ├── App.tsx          # React根组件
│   │   └── index.tsx        # React应用入口
│   ├── public/              # 静态文件目录
│   │   └── index.html       # HTML模板文件
│   ├── package.json         # Node.js依赖和脚本配置
│   └── tsconfig.json        # TypeScript配置文件
├── docker/                  # Docker容器配置（预留）
├── scripts/                 # 部署和运维脚本（预留）
├── docs/                    # 项目文档（预留）
├── config/                  # 配置文件（预留）
├── test.html               # 简单HTML测试页面
├── README.md               # 项目说明文档
└── PROJECT_STRUCTURE.md    # 本文件 - 项目结构说明
```

## 后端文件详细说明

### 🔧 核心入口文件

#### `backend/main.py`
- **作用**: FastAPI应用的主入口文件
- **功能**:
  - 创建和配置FastAPI应用实例
  - 设置CORS跨域中间件
  - 注册API路由
  - 配置应用生命周期事件
  - 提供根路径的HTML展示页面
  - 健康检查接口

### 📋 配置管理

#### `backend/app/core/config.py`
- **作用**: 应用配置管理
- **功能**:
  - 使用Pydantic Settings管理配置
  - 定义数据库连接配置
  - API版本和路径配置
  - 数据收集间隔配置
  - CORS允许域名配置

### 🗂️ 数据模型层

#### `backend/app/models/system_info.py`
- **作用**: 定义系统监控相关的数据模型
- **包含模型**:
  - `CPUInfo`: CPU使用率、核心数、频率、温度
  - `MemoryInfo`: 内存和交换分区使用情况
  - `DiskInfo`: 磁盘分区使用情况
  - `NetworkInterface`: 网络接口流量统计
  - `ProcessInfo`: 进程信息（PID、CPU、内存使用率）
  - `SystemSnapshot`: 完整的系统快照
  - `SystemInfo`: 系统基础信息（主机名、操作系统等）

### 🔍 数据收集器

#### `backend/app/collectors/system_collector.py`
- **作用**: 系统信息收集器的核心实现
- **主要方法**:
  - `get_cpu_info()`: 获取CPU使用率、核心数、频率、温度
  - `get_memory_info()`: 获取内存和交换分区使用情况
  - `get_disk_info()`: 获取所有磁盘分区的使用情况
  - `get_network_info()`: 获取网络接口流量统计
  - `get_top_processes()`: 获取CPU使用率最高的进程
  - `get_system_snapshot()`: 生成完整的系统快照
  - `get_system_info()`: 获取系统基础信息
- **技术实现**: 基于psutil库进行系统信息采集

### 🎯 业务逻辑层

#### `backend/app/services/monitor_service.py`
- **作用**: 监控服务的业务逻辑管理
- **主要功能**:
  - 异步监控服务的启动和停止
  - 定时数据采集循环
  - 系统快照缓存管理
  - 监控状态管理
- **设计模式**: 单例模式，全局监控服务实例

### 🌐 API接口层

#### `backend/app/api/system.py`
- **作用**: 系统监控相关的REST API端点
- **API端点**:
  - `GET /api/v1/system/info`: 获取系统基础信息
  - `GET /api/v1/system/snapshot`: 获取当前系统快照
  - `POST /api/v1/system/monitoring/start`: 启动系统监控
  - `POST /api/v1/system/monitoring/stop`: 停止系统监控
  - `GET /api/v1/system/monitoring/status`: 获取监控状态

### 📦 依赖管理

#### `backend/requirements.txt`
- **作用**: Python项目依赖包清单
- **核心依赖**:
  - `fastapi`: 高性能Web框架
  - `uvicorn`: ASGI服务器
  - `psutil`: 系统和进程监控库
  - `pydantic`: 数据验证和序列化

## 前端文件详细说明

### 🚀 应用入口

#### `frontend/src/index.tsx`
- **作用**: React应用的入口文件
- **功能**: 渲染根组件到DOM

#### `frontend/src/App.tsx`
- **作用**: React应用的根组件
- **功能**:
  - 配置Ant Design国际化
  - 导入全局样式
  - 渲染主仪表板组件

### 🎨 用户界面组件

#### `frontend/src/components/Dashboard.tsx`
- **作用**: 主要的系统监控仪表板组件
- **功能**:
  - 实时显示系统资源使用情况
  - CPU和内存使用率仪表盘图表
  - 磁盘使用情况进度条
  - 网络接口流量统计
  - 热门进程列表
  - 监控服务控制按钮
  - 自动数据刷新功能

### 🔗 服务层

#### `frontend/src/services/api.ts`
- **作用**: HTTP API请求封装
- **功能**:
  - 配置axios实例
  - 封装所有后端API调用
  - 请求和响应拦截器
  - 错误处理和日志记录
  - 环境配置适配（开发/生产）

### 📝 类型定义

#### `frontend/src/types/index.ts`
- **作用**: TypeScript类型定义
- **包含类型**:
  - 与后端数据模型对应的TypeScript接口
  - 确保前后端数据结构一致性
  - 提供类型安全保障

### ⚙️ 配置文件

#### `frontend/package.json`
- **作用**: Node.js项目配置和依赖管理
- **主要依赖**:
  - `react`: UI框架
  - `typescript`: 类型安全
  - `antd`: UI组件库
  - `echarts-for-react`: 图表组件
  - `axios`: HTTP客户端

#### `frontend/tsconfig.json`
- **作用**: TypeScript编译配置
- **功能**: 配置编译选项、模块解析、类型检查

#### `frontend/public/index.html`
- **作用**: HTML模板文件
- **功能**: 定义页面基础结构和元信息

## 🧪 测试文件

#### `test.html`
- **作用**: 简单的HTML测试页面
- **功能**:
  - 原生JavaScript实现的API测试界面
  - 独立于React框架的测试环境
  - 验证后端API功能完整性
  - 美观的CSS样式和交互效果

## 📋 文档文件

#### `README.md`
- **作用**: 项目说明文档
- **内容**: 项目介绍、安装部署、使用说明

#### `PROJECT_STRUCTURE.md`（本文件）
- **作用**: 项目结构详细说明
- **内容**: 目录结构、文件作用、技术实现说明

## 🏗️ 架构设计说明

### 后端架构特点
- **分层架构**: API层 → 服务层 → 数据收集层 → 模型层
- **异步处理**: 使用FastAPI的异步特性处理并发请求
- **模块化设计**: 清晰的模块划分，便于维护和扩展
- **配置管理**: 集中式配置管理，支持环境变量

### 前端架构特点
- **组件化**: React组件化开发，可复用性强
- **类型安全**: TypeScript提供编译时类型检查
- **状态管理**: 本地状态管理，实时数据更新
- **响应式设计**: 适配不同屏幕尺寸

### 通信机制
- **RESTful API**: 标准的HTTP REST接口
- **JSON数据格式**: 前后端数据交换格式
- **CORS支持**: 跨域资源共享配置
- **错误处理**: 完善的错误处理和用户反馈

这个项目结构遵循了现代Web应用的最佳实践，具有良好的可维护性和可扩展性。