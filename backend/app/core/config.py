from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """应用配置类"""
    
    # 应用基础配置
    app_name: str = "Ubuntu System Monitor"
    version: str = "1.0.0"
    debug: bool = False
    
    # API配置
    api_v1_prefix: str = "/api/v1"
    
    # 数据库配置
    sqlite_url: str = "sqlite:///./system_monitor.db"
    influxdb_url: str = "http://localhost:8086"
    influxdb_token: Optional[str] = None
    influxdb_org: str = "system_monitor"
    influxdb_bucket: str = "system_metrics"
    
    # 数据收集配置
    collection_interval: int = 5  # 秒
    data_retention_days: int = 30
    
    # CORS配置
    allowed_origins: list[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]
    
    class Config:
        env_file = ".env"


settings = Settings()