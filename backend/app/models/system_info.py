from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class CPUInfo(BaseModel):
    """CPU信息模型"""
    usage_percent: float
    cores: int
    frequency: float
    temperature: Optional[float] = None


class MemoryInfo(BaseModel):
    """内存信息模型"""
    total: int  # 总内存 (bytes)
    available: int  # 可用内存 (bytes)
    used: int  # 已用内存 (bytes)
    usage_percent: float
    swap_total: int
    swap_used: int
    swap_percent: float


class DiskInfo(BaseModel):
    """磁盘信息模型"""
    device: str
    mountpoint: str
    fstype: str
    total: int  # 总空间 (bytes)
    used: int  # 已用空间 (bytes)
    free: int  # 空闲空间 (bytes)
    usage_percent: float


class NetworkInterface(BaseModel):
    """网络接口信息模型"""
    interface: str
    bytes_sent: int
    bytes_recv: int
    packets_sent: int
    packets_recv: int
    errors_in: int
    errors_out: int
    speed: Optional[int] = None  # Mbps


class ProcessInfo(BaseModel):
    """进程信息模型"""
    pid: int
    name: str
    username: str
    cpu_percent: float
    memory_percent: float
    memory_info: int  # bytes
    status: str
    create_time: float


class SystemSnapshot(BaseModel):
    """系统快照模型"""
    timestamp: datetime
    cpu: CPUInfo
    memory: MemoryInfo
    disks: List[DiskInfo]
    network_interfaces: List[NetworkInterface]
    top_processes: List[ProcessInfo]
    uptime: float  # 系统运行时间（秒）
    boot_time: float  # 启动时间戳


class SystemInfo(BaseModel):
    """系统基础信息模型"""
    hostname: str
    platform: str
    platform_release: str
    platform_version: str
    architecture: str
    processor: str
    ram: str
    mac_address: str
    ip_address: str