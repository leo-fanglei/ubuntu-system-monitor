from typing import Optional
from datetime import datetime, timedelta
import asyncio
import logging
from ..collectors.system_collector import SystemCollector
from ..models.system_info import SystemSnapshot, SystemInfo

logger = logging.getLogger(__name__)


class MonitorService:
    """系统监控服务"""
    
    def __init__(self):
        self.collector = SystemCollector()
        self._is_running = False
        self._collection_task: Optional[asyncio.Task] = None
        self._latest_snapshot: Optional[SystemSnapshot] = None
        self._system_info: Optional[SystemInfo] = None
        
    async def start_monitoring(self, interval: int = 5):
        """启动监控"""
        if self._is_running:
            return
            
        self._is_running = True
        self._collection_task = asyncio.create_task(self._collection_loop(interval))
        logger.info(f"监控服务已启动，采集间隔: {interval}秒")
    
    async def stop_monitoring(self):
        """停止监控"""
        if not self._is_running:
            return
            
        self._is_running = False
        if self._collection_task:
            self._collection_task.cancel()
            try:
                await self._collection_task
            except asyncio.CancelledError:
                pass
            
        logger.info("监控服务已停止")
    
    async def _collection_loop(self, interval: int):
        """数据收集循环"""
        while self._is_running:
            try:
                # 在线程池中执行数据收集（避免阻塞事件循环）
                loop = asyncio.get_event_loop()
                snapshot = await loop.run_in_executor(
                    None, self.collector.get_system_snapshot
                )
                self._latest_snapshot = snapshot
                
                # 记录日志
                logger.debug(f"采集完成 - CPU: {snapshot.cpu.usage_percent:.1f}%, "
                           f"内存: {snapshot.memory.usage_percent:.1f}%")
                
            except Exception as e:
                logger.error(f"数据采集失败: {e}")
            
            await asyncio.sleep(interval)
    
    async def get_current_snapshot(self) -> Optional[SystemSnapshot]:
        """获取当前系统快照"""
        if self._latest_snapshot is None:
            # 如果没有缓存的快照，立即采集一份
            try:
                loop = asyncio.get_event_loop()
                self._latest_snapshot = await loop.run_in_executor(
                    None, self.collector.get_system_snapshot
                )
            except Exception as e:
                logger.error(f"获取系统快照失败: {e}")
                return None
                
        return self._latest_snapshot
    
    async def get_system_info(self) -> Optional[SystemInfo]:
        """获取系统基础信息"""
        if self._system_info is None:
            try:
                loop = asyncio.get_event_loop()
                self._system_info = await loop.run_in_executor(
                    None, self.collector.get_system_info
                )
            except Exception as e:
                logger.error(f"获取系统信息失败: {e}")
                return None
                
        return self._system_info
    
    def is_monitoring_active(self) -> bool:
        """检查监控是否正在运行"""
        return self._is_running


# 全局监控服务实例
monitor_service = MonitorService()