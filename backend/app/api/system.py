from fastapi import APIRouter, HTTPException
from typing import Optional
from ..services.monitor_service import monitor_service
from ..models.system_info import SystemSnapshot, SystemInfo

router = APIRouter()


@router.get("/info", response_model=SystemInfo)
async def get_system_info():
    """获取系统基础信息"""
    try:
        info = await monitor_service.get_system_info()
        if info is None:
            raise HTTPException(status_code=500, detail="无法获取系统信息")
        return info
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取系统信息失败: {str(e)}")


@router.get("/snapshot", response_model=SystemSnapshot)
async def get_current_snapshot():
    """获取当前系统快照"""
    try:
        snapshot = await monitor_service.get_current_snapshot()
        if snapshot is None:
            raise HTTPException(status_code=500, detail="无法获取系统快照")
        return snapshot
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取系统快照失败: {str(e)}")


@router.post("/monitoring/start")
async def start_monitoring(interval: int = 5):
    """启动系统监控"""
    try:
        if interval < 1 or interval > 300:
            raise HTTPException(status_code=400, detail="监控间隔必须在1-300秒之间")
        
        await monitor_service.start_monitoring(interval)
        return {"message": f"监控已启动，采集间隔: {interval}秒"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"启动监控失败: {str(e)}")


@router.post("/monitoring/stop")
async def stop_monitoring():
    """停止系统监控"""
    try:
        await monitor_service.stop_monitoring()
        return {"message": "监控已停止"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"停止监控失败: {str(e)}")


@router.get("/monitoring/status")
async def get_monitoring_status():
    """获取监控状态"""
    try:
        is_active = monitor_service.is_monitoring_active()
        return {
            "active": is_active,
            "status": "运行中" if is_active else "已停止"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取监控状态失败: {str(e)}")