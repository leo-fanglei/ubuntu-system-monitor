from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
import logging
from app.core.config import settings
from app.api.system import router as system_router

# 配置日志
logging.basicConfig(
    level=logging.INFO if not settings.debug else logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# 创建FastAPI应用
app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    description="Ubuntu系统监控统计软件API",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(
    system_router,
    prefix=f"{settings.api_v1_prefix}/system",
    tags=["系统监控"]
)


@app.get("/", response_class=HTMLResponse)
async def root():
    """根路径，返回简单的HTML页面"""
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Ubuntu System Monitor</title>
        <style>
            body { 
                font-family: Arial, sans-serif; 
                max-width: 800px; 
                margin: 50px auto; 
                padding: 20px;
                background-color: #f5f5f5;
            }
            .container {
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }
            .header {
                text-align: center;
                color: #333;
                margin-bottom: 30px;
            }
            .api-links {
                display: flex;
                justify-content: center;
                gap: 20px;
                margin-top: 30px;
            }
            .api-links a {
                padding: 10px 20px;
                background: #007bff;
                color: white;
                text-decoration: none;
                border-radius: 5px;
                transition: background-color 0.3s;
            }
            .api-links a:hover {
                background: #0056b3;
            }
            .status {
                background: #e8f5e8;
                padding: 15px;
                border-radius: 5px;
                border-left: 4px solid #28a745;
                margin: 20px 0;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🖥️ Ubuntu System Monitor</h1>
                <p>系统监控统计软件</p>
            </div>
            
            <div class="status">
                <h3>✅ 服务状态: 运行中</h3>
                <p>API服务已启动，可以开始监控系统状态</p>
            </div>
            
            <div class="api-links">
                <a href="/docs" target="_blank">📚 API文档</a>
                <a href="/redoc" target="_blank">📖 ReDoc文档</a>
                <a href="/api/v1/system/info" target="_blank">ℹ️ 系统信息</a>
                <a href="/api/v1/system/snapshot" target="_blank">📊 系统快照</a>
            </div>
        </div>
        
        <script>
            // 简单的状态检查
            setInterval(async () => {
                try {
                    const response = await fetch('/api/v1/system/monitoring/status');
                    const data = await response.json();
                    console.log('监控状态:', data);
                } catch (error) {
                    console.error('状态检查失败:', error);
                }
            }, 30000); // 30秒检查一次
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)


@app.get("/health")
async def health_check():
    """健康检查接口"""
    return {"status": "healthy", "service": settings.app_name}


# 应用生命周期事件
@app.on_event("startup")
async def startup_event():
    """应用启动时的初始化操作"""
    logger.info(f"{settings.app_name} v{settings.version} 启动完成")
    logger.info(f"调试模式: {'开启' if settings.debug else '关闭'}")


@app.on_event("shutdown")
async def shutdown_event():
    """应用关闭时的清理操作"""
    from app.services.monitor_service import monitor_service
    await monitor_service.stop_monitoring()
    logger.info("应用已关闭")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug
    )